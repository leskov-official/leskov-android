package com.example

import android.Manifest
import android.webkit.PermissionRequest
import com.example.web.WebRtcDocumentGeneration
import com.example.web.WebRtcPermissionGate
import org.junit.Assert.*
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class WebRtcPermissionGateTest {
    private val video = PermissionRequest.RESOURCE_VIDEO_CAPTURE
    private val audio = PermissionRequest.RESOURCE_AUDIO_CAPTURE
    private val camera = Manifest.permission.CAMERA
    private val mic = Manifest.permission.RECORD_AUDIO

    private class Request(val name: String)
    private class Fixture {
        val androidGrants = mutableSetOf<String>()
        val launches = mutableListOf<List<String>>()
        val grants = mutableListOf<Pair<Request, List<String>>>()
        val denials = mutableListOf<Request>()
        val gate = WebRtcPermissionGate<Request>(
            isAndroidPermissionGranted = { it in androidGrants },
            grant = { request, resources -> grants.add(request to resources.toList()) },
            deny = { denials.add(it) }
        )
        fun request(request: Request, resources: Array<String>, current: () -> Boolean = { true }) {
            gate.request(request, resources, current) { launches.add(it.toList()) }
        }
    }

    @Test
    fun `competing camera and microphone requests cannot replace in-flight request`() {
        val f = Fixture()
        val a = Request("camera")
        val b = Request("mic")
        f.request(a, arrayOf(video))
        f.request(a, arrayOf(video)) // duplicate callback is not a second Android prompt
        f.request(b, arrayOf(audio))
        assertEquals(listOf(listOf(camera)), f.launches)
        assertEquals(listOf(b), f.denials)
        assertTrue(f.gate.runtimePromptInFlight)

        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true))
        assertEquals(listOf(a to listOf(video)), f.grants)
        assertFalse(f.gate.runtimePromptInFlight)

        // B can retry after the first prompt resolves, but must request its own permission.
        f.request(b, arrayOf(audio))
        assertEquals(listOf(listOf(camera), listOf(mic)), f.launches)
        f.androidGrants.add(mic)
        f.gate.complete(mapOf(mic to true))
        assertEquals(listOf(a to listOf(video), b to listOf(audio)), f.grants)
    }

    @Test
    fun `cancel retains prompt reservation until stale result arrives`() {
        val f = Fixture()
        val a = Request("canceled")
        val b = Request("competing")
        f.request(a, arrayOf(video))
        f.gate.cancel(b) // different canceled request cannot remove A
        assertTrue(f.gate.runtimePromptInFlight)
        f.gate.cancel(a) // Chromium already canceled A; never grant it again
        f.request(b, arrayOf(audio))
        assertEquals(listOf(b), f.denials)
        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true))
        assertTrue(f.grants.isEmpty())
        f.request(b, arrayOf(audio))
        assertEquals(listOf(listOf(camera), listOf(mic)), f.launches)
        f.androidGrants.add(mic)
        f.gate.complete(mapOf(mic to true))
        assertEquals(listOf(b to listOf(audio)), f.grants)
    }

    @Test
    fun `same-origin history navigation away and back invalidates original request`() {
        val f = Fixture()
        val doc = WebRtcDocumentGeneration()
        val a = Request("old document")
        val b = Request("new document")
        val originalUrl = "https://lesv.online/messages.php"
        var currentUrl = originalUrl
        doc.update(originalUrl, newDocument = true)
        val generation = doc.generation
        f.request(a, arrayOf(video)) { doc.isCurrent(generation, originalUrl, currentUrl) }
        currentUrl = "https://lesv.online/feed.php"
        assertTrue(doc.update(currentUrl))
        f.gate.invalidateStaleDocument()
        assertEquals(listOf(a), f.denials)
        currentUrl = originalUrl
        assertTrue(doc.update(currentUrl))
        assertFalse(doc.isCurrent(generation, originalUrl, currentUrl))
        f.request(b, arrayOf(audio))
        assertEquals(listOf(a, b), f.denials)
        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true))
        assertTrue(f.grants.isEmpty())
        assertFalse(f.gate.runtimePromptInFlight)
    }

    @Test
    fun `same URL reload and changed trusted document fail closed on result`() {
        val f = Fixture()
        val doc = WebRtcDocumentGeneration()
        val url = "https://lesv.online/messages.php"
        doc.update(url, newDocument = true)
        val a = Request("reload")
        val original = doc.generation
        f.request(a, arrayOf(video)) { doc.isCurrent(original, url, url) }
        assertFalse(doc.update(url)) // duplicate history callback alone is not navigation
        assertTrue(doc.update(url, newDocument = true))
        // Even if no proactive invalidation callback occurred, result must recheck generation.
        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true))
        assertEquals(listOf(a), f.denials)
        assertTrue(f.grants.isEmpty())

        val b = Request("untrusted")
        var trusted = true
        f.request(b, arrayOf(audio)) { trusted }
        trusted = false
        f.androidGrants.add(mic)
        f.gate.complete(mapOf(mic to true))
        assertEquals(listOf(a, b), f.denials)
        assertTrue(f.grants.isEmpty())
    }

    @Test
    fun `every originally requested Android permission is required and rechecked`() {
        val f = Fixture()
        val a = Request("camera revoked during prompt")
        f.androidGrants.add(camera)
        f.request(a, arrayOf(video, audio))
        assertEquals(listOf(listOf(mic)), f.launches)
        f.androidGrants.remove(camera)
        f.androidGrants.add(mic)
        f.gate.complete(mapOf(mic to true))
        assertEquals(listOf(a), f.denials)
        assertTrue(f.grants.isEmpty())

        val b = Request("actual permission missing")
        f.androidGrants.clear()
        f.request(b, arrayOf(video, audio))
        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true, mic to true))
        assertEquals(listOf(a, b), f.denials)
        assertTrue(f.grants.isEmpty())

        val c = Request("incomplete callback")
        f.androidGrants.clear()
        f.request(c, arrayOf(video, audio))
        f.androidGrants.addAll(listOf(camera, mic))
        f.gate.complete(mapOf(camera to true))
        assertEquals(listOf(a, b, c), f.denials)
        assertTrue(f.grants.isEmpty())

        val d = Request("both granted")
        f.androidGrants.clear()
        f.request(d, arrayOf(video, audio))
        f.androidGrants.addAll(listOf(camera, mic))
        f.gate.complete(mapOf(camera to true, mic to true))
        assertEquals(listOf(d to listOf(video, audio)), f.grants)
        assertFalse(f.gate.runtimePromptInFlight)
    }

    @Test
    fun `already granted resource uses original immutable list and no prompt`() {
        val f = Fixture()
        val a = Request("already granted")
        f.androidGrants.addAll(listOf(camera, mic))
        f.request(a, arrayOf(audio))
        assertEquals(listOf(a to listOf(audio)), f.grants)
        assertTrue(f.launches.isEmpty())

        val b = Request("mutable source")
        f.androidGrants.remove(camera)
        val resources = arrayOf(video)
        f.request(b, resources)
        resources[0] = audio
        f.androidGrants.add(camera)
        f.gate.complete(mapOf(camera to true))
        assertEquals(listOf(a to listOf(audio), b to listOf(video)), f.grants)
    }

    @Test
    fun `unknown empty and untrusted requests never launch permission prompt`() {
        val f = Fixture()
        val unknown = Request("unsupported resource")
        val empty = Request("empty")
        val untrusted = Request("wrong origin")
        f.request(unknown, arrayOf(video, PermissionRequest.RESOURCE_PROTECTED_MEDIA_ID))
        f.request(empty, emptyArray())
        f.request(untrusted, arrayOf(video)) { false }
        assertEquals(listOf(unknown, empty, untrusted), f.denials)
        assertTrue(f.launches.isEmpty())
        assertTrue(f.grants.isEmpty())
    }

    @Test
    fun `launcher failure and activity recreation do not leak stale permission result`() {
        val f = Fixture()
        val failed = Request("launcher failure")
        f.gate.request(failed, arrayOf(video), { true }) { throw IllegalStateException("fixture") }
        assertEquals(listOf(failed), f.denials)
        assertFalse(f.gate.runtimePromptInFlight)

        val old = Request("destroyed activity")
        f.request(old, arrayOf(video))
        val wasInFlight = f.gate.runtimePromptInFlight
        f.gate.close()
        assertEquals(listOf(failed, old), f.denials)

        val restored = Fixture()
        restored.gate.restoreOutstandingPrompt(wasInFlight)
        val b = Request("recreated")
        restored.request(b, arrayOf(audio))
        assertEquals(listOf(b), restored.denials)
        restored.androidGrants.add(camera)
        restored.gate.complete(mapOf(camera to true))
        assertTrue(restored.grants.isEmpty())
        restored.request(b, arrayOf(audio))
        assertEquals(listOf(listOf(mic)), restored.launches)
        restored.androidGrants.add(mic)
        restored.gate.complete(mapOf(mic to true))
        assertEquals(listOf(b to listOf(audio)), restored.grants)
    }
}
