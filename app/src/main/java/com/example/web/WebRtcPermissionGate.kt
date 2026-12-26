package com.example.web

import android.Manifest
import android.webkit.PermissionRequest
import androidx.annotation.MainThread

/** A full load or visited-history URL change invalidates an outstanding media request. */
internal class WebRtcDocumentGeneration {
    var generation: Long = 0L
        private set
    private var lastUrl: String? = null

    fun update(url: String?, newDocument: Boolean = false): Boolean {
        if (!newDocument && lastUrl == url) return false
        lastUrl = url
        generation++
        return true
    }

    fun isCurrent(originalGeneration: Long, originalUrl: String?, currentUrl: String?): Boolean =
        originalGeneration == generation && originalUrl != null && originalUrl == currentUrl
}

/**
 * WebChromeClient and ActivityResult callbacks run on the UI thread.
 * A canceled/stale request releases its WebView handle, not the outstanding OS prompt;
 * an older prompt result can therefore never be applied to a competing request.
 */
@MainThread
internal class WebRtcPermissionGate<Request : Any>(
    private val isAndroidPermissionGranted: (String) -> Boolean,
    private val grant: (Request, Array<String>) -> Unit,
    private val deny: (Request) -> Unit
) {
    private data class Pending<Request : Any>(
        val request: Request,
        val resources: List<String>,
        val permissions: List<String>,
        val stillCurrent: () -> Boolean,
        val requestedPermissions: List<String>
    )

    private var pending: Pending<Request>? = null
    var runtimePromptInFlight: Boolean = false
        private set

    private fun hasPermission(permission: String): Boolean =
        runCatching { isAndroidPermissionGranted(permission) }.getOrDefault(false)

    private fun isCurrent(check: () -> Boolean): Boolean = runCatching(check).getOrDefault(false)

    private fun denySafely(request: Request) {
        runCatching { deny(request) }
    }

    private fun grantIfCurrent(item: Pending<Request>) {
        if (isCurrent(item.stillCurrent) && item.permissions.all(::hasPermission)) {
            if (runCatching { grant(item.request, item.resources.toTypedArray()) }.isSuccess) return
        }
        denySafely(item.request)
    }

    fun request(request: Request, resources: Array<String>, stillCurrent: () -> Boolean,
                launch: (Array<String>) -> Unit) {
        if (runtimePromptInFlight) {
            // A repeated callback for the same object is already being handled.
            if (pending?.request !== request) denySafely(request)
            return
        }
        if (resources.isEmpty() || resources.any { it !in ANDROID_PERMISSIONS } || !isCurrent(stillCurrent)) {
            denySafely(request)
            return
        }

        val immutableResources = resources.toList()
        val permissions = immutableResources.map { ANDROID_PERMISSIONS.getValue(it) }.distinct()
        val missing = permissions.filterNot(::hasPermission)
        val item = Pending(request, immutableResources, permissions, stillCurrent, missing)
        if (missing.isEmpty()) {
            grantIfCurrent(item)
            return
        }
        pending = item
        runtimePromptInFlight = true
        try {
            launch(missing.toTypedArray())
        } catch (_: Exception) {
            pending = null
            runtimePromptInFlight = false
            denySafely(request)
        }
    }

    fun complete(grants: Map<String, Boolean>) {
        val item = pending
        pending = null
        runtimePromptInFlight = false
        if (item == null) return
        // Every newly requested permission must be reported as granted. Recheck all
        // permissions actually needed by the original WebView request, including ones
        // that did not require a prompt but may have been revoked in the meantime.
        if (item.requestedPermissions.all { grants[it] == true }) grantIfCurrent(item)
        else denySafely(item.request)
    }

    fun cancel(request: Request) {
        if (pending?.request === request) {
            // Chromium has canceled this handle. Keep the OS prompt reserved until it returns.
            pending = null
        }
    }

    fun invalidateStaleDocument() {
        val item = pending ?: return
        if (isCurrent(item.stillCurrent)) return
        pending = null
        denySafely(item.request)
    }

    /** ActivityResultRegistry may restore the old OS prompt after Activity recreation. */
    fun restoreOutstandingPrompt(wasInFlight: Boolean) {
        if (wasInFlight) runtimePromptInFlight = true
    }

    fun close() {
        val item = pending
        pending = null
        runtimePromptInFlight = false
        item?.let { denySafely(it.request) }
    }

    private companion object {
        val ANDROID_PERMISSIONS = mapOf(
            PermissionRequest.RESOURCE_VIDEO_CAPTURE to Manifest.permission.CAMERA,
            PermissionRequest.RESOURCE_AUDIO_CAPTURE to Manifest.permission.RECORD_AUDIO
        )
    }
}
