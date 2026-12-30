package com.example.ui.components

import android.annotation.SuppressLint
import android.app.DownloadManager
import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Environment
import android.os.Message
import android.view.View
import android.view.ViewGroup
import android.webkit.CookieManager
import android.webkit.DownloadListener
import android.webkit.PermissionRequest
import android.webkit.SslErrorHandler
import android.webkit.URLUtil
import android.util.Log
import androidx.webkit.WebViewCompat
import androidx.webkit.WebViewFeature
import org.json.JSONObject
import android.webkit.ValueCallback
import android.webkit.WebChromeClient
import android.webkit.WebResourceError
import android.webkit.WebResourceResponse
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.webkit.RenderProcessGoneDetail
import android.app.Activity
import android.os.Handler
import android.os.Looper
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.viewinterop.AndroidView
import com.example.BuildConfig
import com.example.media.LeskovMediaService
import com.example.web.WebNavigation
import com.example.push.FcmTokenManager
import com.example.model.LeskovConstants
import com.example.viewmodel.PageFailure
import com.example.viewmodel.LeskovViewModel
import com.example.web.WebRtcDocumentGeneration

// Audio state messages are received via androidx.webkit WebMessageListener below.
// Unlike addJavascriptInterface, it restricts the bridge to the trusted first-party origin
// and checks isMainFrame, so third-party frames cannot forge playback events.

@SuppressLint("SetJavaScriptEnabled")
@Composable
fun LeskovWebView(
    viewModel: LeskovViewModel,
    onFileChooserRequested: (ValueCallback<Array<Uri>>, WebChromeClient.FileChooserParams) -> Boolean,
    onPermissionRequested: (PermissionRequest, () -> Boolean) -> Unit,
    onPermissionCancelled: (PermissionRequest) -> Unit,
    onNativePushRequested: () -> Unit,
    modifier: Modifier = Modifier,
    onWebViewCreated: (WebView) -> Unit = {},
    fullscreenVideoHost: FullscreenVideoHost? = null,
    onPermissionDocumentChanged: () -> Unit = {}
) {
    val context = LocalContext.current
    val audioBridgeScript = remember { context.assets.open("leskov-player-bridge.js").bufferedReader().use { it.readText() } }
    val trackActionsScript = remember { context.assets.open("leskov-track-actions.js").bufferedReader().use { it.readText() } }
    val appShellScript = remember { context.assets.open("leskov-app-shell.js").bufferedReader().use { it.readText() } }
    val mobileStyle = remember { context.assets.open("leskov-mobile.css").bufferedReader().use { it.readText() } }
    val layoutScript = remember(mobileStyle) {
        """
        (function(){
          if(location.origin!=='https://lesv.online' || window.top!==window) return;
          function install(){
            if(!document.documentElement || !document.head) return false;
            document.documentElement.setAttribute('data-leskov-native','');
            if (location.pathname !== '/messages.php' && !document.body?.classList.contains('messages-page')) document.documentElement.setAttribute('data-leskov-app','');
            var viewport=document.querySelector('meta[name="viewport"]');
            if(!viewport){viewport=document.createElement('meta');viewport.name='viewport';document.head.appendChild(viewport);}
            viewport.content='width=device-width, initial-scale=1, viewport-fit=cover';
            if(!document.getElementById('leskov-app-design')){
              var style=document.createElement('style');style.id='leskov-app-design';
              style.textContent=${JSONObject.quote(mobileStyle)};document.head.appendChild(style);
            }
            return true;
          }
          if(!install()){var observer=new MutationObserver(function(){if(install()) observer.disconnect();});observer.observe(document,{childList:true,subtree:true});}
        })();
        """.trimIndent()
    }

    val mediaDocument = remember { WebRtcDocumentGeneration() }
    val shop = remember { if (BuildConfig.PLAY_DISTRIBUTION && context is Activity) PlayShop(context) else null }
    val webView = remember {
        WebView(context).apply {
            layoutParams = ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT,
                ViewGroup.LayoutParams.MATCH_PARENT
            )
            setBackgroundColor(0xFF090B17.toInt())
            overScrollMode = View.OVER_SCROLL_NEVER

            settings.apply {
                javaScriptEnabled = true
                domStorageEnabled = true
                mediaPlaybackRequiresUserGesture = false
                useWideViewPort = true
                loadWithOverviewMode = false
                textZoom = 100
                builtInZoomControls = true
                displayZoomControls = false
                setSupportZoom(true)
                javaScriptCanOpenWindowsAutomatically = false
                setSupportMultipleWindows(false)
                allowFileAccess = false
                allowFileAccessFromFileURLs = false
                allowUniversalAccessFromFileURLs = false
                safeBrowsingEnabled = true
                allowContentAccess = true
                mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
                cacheMode = if (BuildConfig.PLAY_DISTRIBUTION) WebSettings.LOAD_NO_CACHE else WebSettings.LOAD_DEFAULT
                userAgentString = userAgentString + LeskovConstants.USER_AGENT_SUFFIX + if (BuildConfig.PLAY_DISTRIBUTION) " LESKOV-Play/1" else ""
            }

            // Install before site scripts so an early Premium autoplay cannot be missed.
            if (WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
                WebViewCompat.addDocumentStartJavaScript(this, audioBridgeScript + "\n" + layoutScript + "\n" + appShellScript + "\n" + trackActionsScript,
                    setOf("https://${LeskovConstants.HOST}"))
            }

            val cookieManager = CookieManager.getInstance()
            cookieManager.setAcceptCookie(true)
            cookieManager.setAcceptThirdPartyCookies(this@apply, false)

            if (BuildConfig.DEBUG) {
                WebView.setWebContentsDebuggingEnabled(true)
            }

            // A secure, origin-scoped web message bridge; never expose a raw
            // @JavascriptInterface to third-party iframes on this social site.
            if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
                shop?.install(this)
                WebViewCompat.addWebMessageListener(
                    this, "LeskovAudioBridge", setOf("https://${LeskovConstants.HOST}")
                ) { _, message, origin, isMainFrame, _ ->
                    if (!isMainFrame || origin.scheme != "https" || origin.host != LeskovConstants.HOST) return@addWebMessageListener
                    try {
                        val payload = JSONObject(message.data ?: return@addWebMessageListener)
                        val playing = payload.optBoolean("playing", false)
                        val title = payload.optString("title", "LESKOV").take(160)
                        val artist = payload.optString("artist", "Igor Leskov").take(160)
                        val artwork = payload.optString("artwork", "").take(1500)
                        LeskovMediaService.updatePlayback(
                            context, playing, title, artist, artwork,
                            payload.optLong("positionMs", 0L),
                            payload.optLong("durationMs", 0L),
                            payload.optBoolean("hasPrevious", false),
                            payload.optBoolean("hasNext", false)
                        )
                    } catch (e: Exception) {
                        Log.w("LeskovWebView", "Invalid audio state message", e)
                    }
                }
            } else {
                Log.w("LeskovWebView", "WebView too old for secure audio bridge; native media notification disabled")
            }

            if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
                WebViewCompat.addWebMessageListener(
                    this, "LeskovFcmBridge", setOf("https://${LeskovConstants.HOST}")
                ) { _, message, origin, isMainFrame, _ ->
                    if (isMainFrame && origin.scheme == "https" && origin.host == LeskovConstants.HOST) {
                        message.data?.let { FcmTokenManager.handleResponse(it) }
                    }
                }
            }

            if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
                WebViewCompat.addWebMessageListener(
                    this, "LeskovNativePush", setOf("https://${LeskovConstants.HOST}")
                ) { _, message, origin, isMainFrame, _ ->
                    if (isMainFrame && origin.scheme == "https" && origin.host == LeskovConstants.HOST &&
                        message.data in setOf("request", "settings")) {
                        this@apply.post {
                            if (message.data == "settings") {
                                runCatching { context.startActivity(Intent(android.provider.Settings.ACTION_APP_NOTIFICATION_SETTINGS)
                                    .putExtra(android.provider.Settings.EXTRA_APP_PACKAGE, context.packageName)) }
                            } else onNativePushRequested()
                        }
                    }
                }
            }

            var clearHistoryAfterLogout = false
            if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) {
                WebViewCompat.addWebMessageListener(
                    this, "LeskovPageBridge", setOf("https://${LeskovConstants.HOST}")
                ) { _, message, origin, isMainFrame, _ ->
                    if (!isMainFrame || origin.scheme != "https" || origin.host != LeskovConstants.HOST) return@addWebMessageListener
                    runCatching {
                        val state = JSONObject(message.data.orEmpty())
                        if (state.optString("type") == "notice") {
                            viewModel.showMessage(state.optString("message").take(500))
                            return@runCatching
                        }
                        if (state.optString("type") == "logoutResult") {
                            val id = state.optString("id")
                            val confirmed = state.optBoolean("confirmed")
                            if (viewModel.finishLogout(id, confirmed) && confirmed) {
                                clearHistoryAfterLogout = true
                                CookieManager.getInstance().flush()
                                this@apply.loadUrl(LeskovConstants.buildUrl(LeskovConstants.AUTH_PATH,
                                    viewModel.uiState.value.language))
                            }
                            return@runCatching
                        }
                        val url = state.optString("url")
                        if (!WebNavigation.isTrustedUri(Uri.parse(url))) return@runCatching
                        if (clearHistoryAfterLogout) return@runCatching
                        viewModel.onUrlChanged(url)
                        viewModel.onLanguageDetected(state.optString("language"))
                        val userId = state.optInt("userId", -1)
                        val lightTheme = if (state.has("lightTheme")) state.optBoolean("lightTheme") else null
                        if (userId >= 0) {
                            viewModel.onUserSessionDetected(userId, lightTheme)
                            FcmTokenManager.publishCurrentState(context, this@apply, userId,
                                com.example.model.AppLanguage.fromCode(state.optString("language")))
                        }
                        viewModel.onCallVisibilityChanged(state.optBoolean("callActive"))
                        viewModel.onProgressChanged(100)
                        viewModel.setCanGoBack(this@apply.canGoBack())
                    }
                }
            }

            var documentGeneration = 0L
            webViewClient = object : WebViewClient() {
                override fun shouldInterceptRequest(view: WebView?, request: WebResourceRequest): android.webkit.WebResourceResponse? {
                    if (!BuildConfig.PLAY_DISTRIBUTION || !request.isForMainFrame) return null
                    val ready = isInternalUri(request.url) && request.url.lastPathSegment != "android-apk.php" && runCatching {
                        val check = java.net.URL("https://lesv.online/play-ready.php").openConnection() as javax.net.ssl.HttpsURLConnection
                        try {
                            check.connectTimeout = 4000
                            check.readTimeout = 4000
                            check.instanceFollowRedirects = false
                            check.useCaches = false
                            check.setRequestProperty("User-Agent", "LESKOV-Android LESKOV-Play/1")
                            check.responseCode == 200 && check.inputStream.bufferedReader().use { it.readLine() == "LESKOV-Play/1" }
                        } finally { check.disconnect() }
                    }.getOrDefault(false)
                    if (ready) return null
                    return android.webkit.WebResourceResponse("text/plain", "UTF-8", 503, "Unavailable", emptyMap(),
                        "LESKOV Play is temporarily unavailable.".byteInputStream())
                }

                override fun onPageStarted(view: WebView?, url: String?, favicon: android.graphics.Bitmap?) {
                    super.onPageStarted(view, url, favicon)
                    shop?.detachPage()
                    documentGeneration++
                    if (mediaDocument.update(url, newDocument = true)) onPermissionDocumentChanged()
                    url?.let { viewModel.onPageStarted(it) }
                }

                override fun shouldOverrideUrlLoading(view: WebView?, request: WebResourceRequest?): Boolean {
                    val uri = request?.url ?: return false
                    if (isInternalUri(uri)) {
                        if (request.isForMainFrame && viewModel.uiState.value.isCallActive) {
                            viewModel.showMessage(com.example.model.LeskovStrings.finishCallFirst(viewModel.uiState.value.language))
                            return true
                        }
                        return false
                    }

                    // External URLs open safely via system intent
                    if (request.isForMainFrame && request.hasGesture()) {
                        openExternalUri(context, uri, viewModel::showMessage)
                    }
                    return true
                }

                override fun onPageCommitVisible(view: WebView?, url: String?) {
                    super.onPageCommitVisible(view, url)
                    if (view != null && isInternalUri(Uri.parse(url.orEmpty()))) {
                        view.evaluateJavascript(layoutScript, null)
                        view.evaluateJavascript(audioBridgeScript, null)
                        view.evaluateJavascript(appShellScript, null)
                        view.evaluateJavascript(trackActionsScript, null)
                    }
                }

                override fun doUpdateVisitedHistory(view: WebView?, url: String?, isReload: Boolean) {
                    super.doUpdateVisitedHistory(view, url, isReload)
                    // Also invalidate on same-document history navigation, including A → B → A.
                    if (mediaDocument.update(url)) onPermissionDocumentChanged()
                    if (url != null && WebNavigation.isTrustedUri(Uri.parse(url))) {
                        viewModel.onUrlChanged(url)
                        view?.let { viewModel.setCanGoBack(it.canGoBack()) }
                    }
                }

                override fun onPageFinished(view: WebView?, url: String?) {
                    super.onPageFinished(view, url)
                    CookieManager.getInstance().flush()
                    if (clearHistoryAfterLogout && url != null && isInternalUri(Uri.parse(url)) &&
                        Uri.parse(url).path == "/auth.php") {
                        view?.clearHistory()
                        clearHistoryAfterLogout = false
                    }

                    url?.let {
                        Log.d("LeskovNavigation", "Loaded PHP route: ${Uri.parse(it).path}")
                        viewModel.onUrlChanged(it)
                    }
                    view?.takeIf { isInternalUri(Uri.parse(url.orEmpty())) && !viewModel.uiState.value.isOffline }?.let {
                        viewModel.setCanGoBack(it.canGoBack())
                        applyMobileAppAdaptations(it, viewModel)
                    }
                }

                override fun onReceivedError(view: WebView?, request: WebResourceRequest?, error: WebResourceError?) {
                    super.onReceivedError(view, request, error)
                    if (request?.isForMainFrame == true) {
                        viewModel.onPageFailed(PageFailure.CONNECTION)
                    }
                }

                override fun onReceivedHttpError(view: WebView?, request: WebResourceRequest?, response: WebResourceResponse?) {
                    if (request?.isForMainFrame == true && (response?.statusCode ?: 0) >= 400) {
                        viewModel.onPageFailed(PageFailure.SERVER)
                    }
                }

                override fun onRenderProcessGone(view: WebView?, detail: RenderProcessGoneDetail?): Boolean {
                    Log.e("LeskovWebView", "Chromium renderer lost; crashed=${detail?.didCrash()}; restarting WebView host")
                    // Android requires handling this explicitly. Otherwise a renderer death
                    // terminates the entire application and Samsung recommends clearing cache.
                    val activity = context as? Activity
                    // Revoke an old renderer's permission request before removing it.
                    if (mediaDocument.update(null, newDocument = true)) onPermissionDocumentChanged()
                    // Remove the dead renderer from the hierarchy as Android requires.
                    runCatching { (view?.parent as? ViewGroup)?.removeView(view) }
                    runCatching { view?.destroy() }
                    Handler(Looper.getMainLooper()).post {
                        if (activity != null && !activity.isFinishing && !activity.isDestroyed) {
                            activity.recreate()
                        }
                    }
                    return true
                }

                override fun onReceivedSslError(view: WebView?, handler: SslErrorHandler?, error: android.net.http.SslError?) {
                    // Strictly cancel untrusted SSL certificates to safeguard credentials
                    handler?.cancel()
                    viewModel.onPageFailed(PageFailure.SECURITY)
                }
            }

            webChromeClient = object : WebChromeClient() {
                override fun onShowCustomView(view: View?, callback: CustomViewCallback?) {
                    if (view != null && callback != null && fullscreenVideoHost != null) {
                        fullscreenVideoHost.show(view, callback)
                    } else callback?.onCustomViewHidden()
                }

                override fun onHideCustomView() {
                    fullscreenVideoHost?.hide()
                }

                override fun onProgressChanged(view: WebView?, newProgress: Int) {
                    super.onProgressChanged(view, newProgress)
                    viewModel.onProgressChanged(newProgress)
                    view?.let {
                        viewModel.setCanGoBack(it.canGoBack())
                    }
                }

                override fun onShowFileChooser(
                    webView: WebView?,
                    filePathCallback: ValueCallback<Array<Uri>>?,
                    fileChooserParams: FileChooserParams?
                ): Boolean {
                    if (filePathCallback == null || fileChooserParams == null) return false
                    if (!isInternalUri(Uri.parse(webView?.url.orEmpty()))) {
                        filePathCallback.onReceiveValue(null)
                        return true
                    }
                    val generation = documentGeneration
                    val pageUrl = webView?.url
                    val guarded = ValueCallback<Array<Uri>> { selected ->
                        filePathCallback.onReceiveValue(selected?.takeIf {
                            generation == documentGeneration && pageUrl == webView?.url &&
                                isInternalUri(Uri.parse(webView?.url.orEmpty()))
                        })
                    }
                    return onFileChooserRequested(guarded, fileChooserParams)
                }

                override fun onPermissionRequest(request: PermissionRequest?) {
                    if (request == null) return
                    val origin = request.origin
                    val originalPageUrl = this@apply.url
                    if (!isInternalUri(origin) || !isInternalUri(Uri.parse(originalPageUrl.orEmpty()))) {
                        runCatching { request.deny() }
                        return
                    }
                    val originalGeneration = mediaDocument.generation
                    onPermissionRequested(request) {
                        val currentPageUrl = this@apply.url
                        mediaDocument.isCurrent(originalGeneration, originalPageUrl, currentPageUrl) &&
                            request.origin == origin && isInternalUri(request.origin) &&
                            isInternalUri(Uri.parse(currentPageUrl.orEmpty()))
                    }
                }

                override fun onPermissionRequestCanceled(request: PermissionRequest?) {
                    request?.let(onPermissionCancelled)
                }


            }

            setDownloadListener(DownloadListener { url, userAgent, contentDisposition, mimetype, _ ->
                handleDownload(context, url, userAgent, contentDisposition, mimetype, viewModel::showMessage)
            })

            onWebViewCreated(this)
        }
    }

    DisposableEffect(webView) {
        // Forward media controls (play/pause from notification) to web player
        LeskovMediaService.onMediaActionRequested = { action ->
            webView.post {
                if (isInternalUri(Uri.parse(webView.url.orEmpty()))) {
                    webView.evaluateJavascript(
                        "window.__leskovAndroidAudio && window.__leskovAndroidAudio.command(${JSONObject.quote(action)});", null
                    )
                }
            }
        }

        onDispose {
            shop?.close()
            if (mediaDocument.update(null, newDocument = true)) onPermissionDocumentChanged()
            fullscreenVideoHost?.hide()
            LeskovMediaService.onMediaActionRequested = null
            CookieManager.getInstance().flush()
            LeskovMediaService.stopSilently(context)
            runCatching { webView.stopLoading() }
            runCatching { webView.destroy() }
        }
    }

    AndroidView(
        factory = { webView },
        modifier = modifier.fillMaxSize()
    )
}

/**
 * Injects scoped CSS/JS to detect language, session status, handle audio bridge, fix profile, and adapt calls UI
 */
private fun applyMobileAppAdaptations(webView: WebView, viewModel: LeskovViewModel) {
    // 1. Language Detection from HTML attributes and cookies
    val jsLangCheck = """
        (function() {
            try {
                var lang = document.documentElement.getAttribute('lang') || (document.body ? document.body.getAttribute('data-lang') : null);
                if (!lang) {
                    var m = document.cookie.match(/(?:^|;\s*)leskov_lang=([a-z]{2})/);
                    if (m) lang = m[1];
                }
                return lang || 'ru';
            } catch(e) { return 'ru'; }
        })();
    """.trimIndent()

    webView.evaluateJavascript(jsLangCheck) { result ->
        val lang = result?.replace("\"", "")?.trim()?.lowercase()
        if (!lang.isNullOrBlank()) {
            viewModel.onLanguageDetected(lang)
        }
    }

    // 2. Session Detection from data-current-user-id
    val jsSessionCheck = """
        (function() {
            try {
                var uidAttr = document.body ? document.body.getAttribute('data-current-user-id') : null;
                if (uidAttr !== null && uidAttr !== undefined) {
                    var parsed = parseInt(uidAttr, 10);
                    if (!isNaN(parsed)) return parsed;
                }
            } catch(e) {}
            return -1;
        })();
    """.trimIndent()

    webView.evaluateJavascript(jsSessionCheck) { result ->
        val userId = result?.replace("\"", "")?.toIntOrNull() ?: -1
        if (userId >= 0) {
            viewModel.onUserSessionDetected(userId)
        }
    }

    // One bridge for the site's Premium manager, DOM audio and detached audio instances.
    val jsAudioBridgeHook = webView.context.assets.open("leskov-player-bridge.js").bufferedReader().use { it.readText() }
    webView.evaluateJavascript(jsAudioBridgeHook, null)

    val jsAppShell = webView.context.assets.open("leskov-app-shell.js").bufferedReader().use { it.readText() }
    webView.evaluateJavascript(jsAppShell, null)
    val jsTrackActions = webView.context.assets.open("leskov-track-actions.js").bufferedReader().use { it.readText() }
    webView.evaluateJavascript(jsTrackActions, null)
    webView.evaluateJavascript("window.__leskovAppShell && window.__leskovAppShell.refresh();", null)
}


private fun isInternalUri(uri: Uri?): Boolean {
    if (uri == null) return false
    val scheme = uri.scheme ?: return false
    val host = uri.host ?: return false
    return "https".equals(scheme, ignoreCase = true) &&
            host.equals(LeskovConstants.HOST, ignoreCase = true) &&
            uri.userInfo == null && (uri.port == -1 || uri.port == 443)
}

private fun openExternalUri(context: Context, uri: Uri, onMessage: (String) -> Unit) {
    if (BuildConfig.PLAY_DISTRIBUTION && uri.scheme != "mailto") return
    val scheme = uri.scheme?.lowercase() ?: return
    if (scheme !in setOf("http", "https", "mailto", "tel", "sms", "geo", "market")) return

    try {
        val intent = Intent(Intent.ACTION_VIEW, uri).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        context.startActivity(intent)
    } catch (_: ActivityNotFoundException) {
        onMessage("Не удалось открыть внешнюю ссылку")
    }
}

private fun handleDownload(
    context: Context,
    url: String,
    userAgent: String,
    contentDisposition: String,
    mimetype: String,
    onMessage: (String) -> Unit
) {
    val uri = try {
        Uri.parse(url)
    } catch (_: Exception) {
        null
    } ?: return

    if (!isInternalUri(uri)) {
        openExternalUri(context, uri, onMessage)
        return
    }

    try {
        val filename = URLUtil.guessFileName(url, contentDisposition, mimetype)
        val cookie = CookieManager.getInstance().getCookie(url)
        val request = DownloadManager.Request(uri).apply {
            setMimeType(mimetype)
            cookie?.let { addRequestHeader("Cookie", it) }
            addRequestHeader("User-Agent", userAgent)
            setTitle(filename)
            setDescription("LESKOV: Загрузка файла")
            setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
            setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS,
                filename.substringAfterLast('/').substringAfterLast('\\').take(120))
        }

        val downloadManager = context.getSystemService(Context.DOWNLOAD_SERVICE) as? DownloadManager
        downloadManager?.enqueue(request)
        onMessage("Загрузка началась: $filename")
    } catch (_: Exception) {
        onMessage("Не удалось загрузить файл")
    }
}
