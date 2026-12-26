package com.example.push

import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.media.AudioAttributes
import android.media.RingtoneManager
import android.os.Build
import android.net.Uri
import android.webkit.WebView
import org.json.JSONObject
import org.json.JSONTokener
import java.util.UUID
import java.util.concurrent.ConcurrentHashMap
import android.util.Log
import com.example.model.AppLanguage
import com.example.model.LeskovConstants
import com.google.firebase.FirebaseApp
import com.google.firebase.messaging.FirebaseMessaging

/** Generation tickets prevent delayed FCM operations from changing another session's readiness. */
internal class FcmSessionGuard {
    data class Ticket(val userId: Int?, val generation: Long)

    private var userId: Int? = null
    private var generation = 0L
    private var loggingOut = false

    @Synchronized
    fun observe(account: Int, onChanged: () -> Unit) {
        if (account < 0 || loggingOut || userId == account) return
        userId = account
        generation++
        onChanged()
    }

    @Synchronized
    fun beginSync(account: Int): Ticket? {
        if (loggingOut || account <= 0 || userId != account) return null
        generation++
        return Ticket(userId, generation)
    }

    @Synchronized
    fun beginLogout(account: Int, onInvalidate: () -> Unit) {
        userId = account
        loggingOut = true
        generation++
        onInvalidate()
    }

    @Synchronized
    fun finishLogout(account: Int, onInvalidate: () -> Unit) {
        userId = account
        loggingOut = false
        generation++
        onInvalidate()
    }

    @Synchronized
    fun logoutTicket(): Ticket? = if (loggingOut) Ticket(userId, generation) else null

    @Synchronized
    fun snapshot(): Ticket? = if (!loggingOut) Ticket(userId, generation) else null

    @Synchronized
    fun isCurrent(ticket: Ticket): Boolean =
        ticket.userId == userId && ticket.generation == generation

    @Synchronized
    fun runIfCurrent(ticket: Ticket, action: () -> Unit): Boolean {
        if (!isCurrent(ticket)) return false
        action()
        return true
    }
}

object FcmTokenManager {

    private const val TAG = "LeskovFCM"
    private const val PREFS_NAME = "leskov_fcm_prefs"
    private const val KEY_FCM_TOKEN = "fcm_token"
    private const val KEY_LAST_SYNCED_USER = "last_synced_user_id"
    private const val KEY_LAST_SYNCED_AT = "last_synced_at"
    private const val KEY_TOKEN_FAILURE = "last_token_failure"
    private val callbacks = ConcurrentHashMap<String, (String) -> Unit>()
    private val session = FcmSessionGuard()

    /** WebView evaluateJavascript does NOT await JavaScript Promises. This bridge does. */
    fun handleResponse(json: String) {
        try {
            val payload = JSONObject(json)
            val id = payload.optString("id")
            callbacks.remove(id)?.invoke(payload.optString("status", "invalid_response"))
        } catch (e: Exception) {
            Log.w(TAG, "Bad FCM server response", e)
        }
    }

    // Channel IDs
    const val CHANNEL_MESSAGES = "leskov_messages_channel"
    const val CHANNEL_SOCIAL = "leskov_social_channel"
    const val CHANNEL_POSTS = "leskov_posts_channel"
    const val CHANNEL_CALLS = "leskov_calls_channel"
    const val CHANNEL_SYSTEM = "leskov_system_channel"


    fun savedLanguage(context: Context): AppLanguage = AppLanguage.fromCode(
        context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).getString("notification_language", "ru"))

    fun createNotificationChannels(context: Context, language: AppLanguage = AppLanguage.RU) {
        context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .putString("notification_language", language.code).apply()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return

            // 1. Direct Messages (High importance, sound, vibration)
            val messagesChannel = NotificationChannel(
                CHANNEL_MESSAGES,
                when (language) {
                    AppLanguage.ET -> "Sõnumid ja vestlused"
                    AppLanguage.EN -> "Messages & Chats"
                    AppLanguage.RU -> "Личные сообщения"
                },
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Уведомления о новых личных сообщениях"
                enableVibration(true)
                setShowBadge(true)
            }

            // 2. Incoming Calls (High importance, ringtone sound, vibration)
            val callsChannel = NotificationChannel(
                CHANNEL_CALLS,
                when (language) {
                    AppLanguage.ET -> "Sissetulevad kõned"
                    AppLanguage.EN -> "Incoming Calls"
                    AppLanguage.RU -> "Входящие звонки"
                },
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Уведомления о входящих аудио- и видеозвонках"
                enableVibration(true)
                val defaultRingtone = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_RINGTONE)
                setSound(
                    defaultRingtone,
                    AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_NOTIFICATION_RINGTONE)
                        .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
                        .build()
                )
            }

            // 3. Social & Reactions (Default importance)
            val socialChannel = NotificationChannel(
                CHANNEL_SOCIAL,
                when (language) {
                    AppLanguage.ET -> "Reaktsioonid ja taotlused"
                    AppLanguage.EN -> "Reactions & Requests"
                    AppLanguage.RU -> "Реакции и заявки"
                },
                NotificationManager.IMPORTANCE_DEFAULT
            ).apply {
                description = "Отметки «Нравится», комментарии и заявки в друзья"
            }

            // 4. Posts & Music Releases
            val postsChannel = NotificationChannel(
                CHANNEL_POSTS,
                when (language) {
                    AppLanguage.ET -> "Postitused ja uued lood"
                    AppLanguage.EN -> "Posts & New Releases"
                    AppLanguage.RU -> "Публикации и музыка"
                },
                NotificationManager.IMPORTANCE_DEFAULT
            ).apply {
                description = "Новые треки, релизы и новости артиста"
            }

            // 5. System Notifications
            val systemChannel = NotificationChannel(
                CHANNEL_SYSTEM,
                when (language) {
                    AppLanguage.ET -> "Süsteemiteated"
                    AppLanguage.EN -> "System Notices"
                    AppLanguage.RU -> "Служебные уведомления"
                },
                NotificationManager.IMPORTANCE_LOW
            ).apply {
                description = "Обновления платформы и безопасность"
            }

            nm.createNotificationChannels(listOf(messagesChannel, callsChannel, socialChannel, postsChannel, systemChannel))
        }
    }

    private fun clearRegistration(context: Context) {
        context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .remove(KEY_LAST_SYNCED_USER).remove(KEY_LAST_SYNCED_AT)
            .putBoolean("delivery_verified", false).apply()
    }

    /** Called only for a session actually observed on the trusted website. */
    fun observeSession(context: Context, userId: Int) {
        session.observe(userId) {
            val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
            val token = prefs.getString(KEY_FCM_TOKEN, null)
            // Preserve a matching persisted registration when the same account is restored.
            if (userId <= 0 || token == null ||
                prefs.getString(KEY_LAST_SYNCED_USER, null) != "$userId:${token.hashCode()}") {
                clearRegistration(context)
            }
        }
    }

    fun beginSessionLogout(context: Context, userId: Int) =
        session.beginLogout(userId) { clearRegistration(context) }

    fun finishSessionLogout(context: Context, userId: Int) =
        session.finishLogout(userId) { clearRegistration(context) }

    fun saveToken(context: Context, token: String) {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        prefs.edit().remove(KEY_TOKEN_FAILURE).apply()
        if (prefs.getString(KEY_FCM_TOKEN, null) != token) {
            prefs.edit().putString(KEY_FCM_TOKEN, token).remove(KEY_LAST_SYNCED_USER)
                .remove(KEY_LAST_SYNCED_AT).putBoolean("delivery_verified", false).apply()
        }
    }

    fun getSavedToken(context: Context): String? {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        return prefs.getString(KEY_FCM_TOKEN, null)
    }

    private fun recordTokenFailure(context: Context, error: Exception) {
        context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .remove(KEY_LAST_SYNCED_USER).remove(KEY_LAST_SYNCED_AT)
            .putBoolean("delivery_verified", false)
            .putBoolean(KEY_TOKEN_FAILURE, true).apply()
        // Log only a failure category, never credentials, registration tokens or response bodies.
        Log.w(TAG, "FCM token request failed: ${error.javaClass.simpleName}")
    }

    /** True only after a REAL google-services.json has initialized Firebase. */
    fun isFirebaseConfigured(context: Context): Boolean = FirebaseApp.getApps(context).isNotEmpty()

    /**
     * Fetches and stores the FCM registration token. It does not claim that the LESKOV
     * server can send messages; that requires a secure, authenticated backend integration.
     */
    fun refreshDeviceToken(context: Context) {
        if (!isFirebaseConfigured(context)) {
            Log.w(TAG, "FCM disabled: real Firebase configuration has not been supplied")
            return
        }
        val ticket = session.snapshot() ?: return
        FirebaseMessaging.getInstance().token
            .addOnSuccessListener { token -> session.runIfCurrent(ticket) { saveToken(context, token) } }
            .addOnFailureListener { error -> session.runIfCurrent(ticket) { recordTokenFailure(context, error) } }
    }

    /** Syncs the device token with the COMPANION server endpoint via an authenticated first-party WebView. */
    fun syncTokenWithServer(context: Context, webView: WebView?, userId: Int, language: AppLanguage,
                            force: Boolean = false, onResult: (String) -> Unit = {}) {
        if (userId <= 0) {
            session.snapshot()?.takeIf { it.userId == null || it.userId == 0 }?.let { ticket ->
                publishState(context, webView, userId, language, "login_required", ticket)
                onResult("login_required")
            }
            return
        }
        val ticket = session.beginSync(userId) ?: return
        fun report(status: String) {
            session.runIfCurrent(ticket) {
                publishState(context, webView, userId, language, status, ticket)
                onResult(status)
            }
        }
        if (!isFirebaseConfigured(context)) { report("firebase_missing"); return }
        if (webView == null) { report("page_unavailable"); return }
        if (!androidx.webkit.WebViewFeature.isFeatureSupported(androidx.webkit.WebViewFeature.WEB_MESSAGE_LISTENER)) {
            report("webview_unsupported"); return
        }
        if (force) report("connecting")
        FirebaseMessaging.getInstance().token.addOnSuccessListener { token ->
            session.runIfCurrent(ticket) {
                saveToken(context, token)
                val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
                val marker = "$userId:${token.hashCode()}"
                if (!force && prefs.getBoolean("delivery_verified", false) &&
                    marker == prefs.getString(KEY_LAST_SYNCED_USER, null) &&
                    System.currentTimeMillis() - prefs.getLong(KEY_LAST_SYNCED_AT, 0L) < 86_400_000L) {
                    report("ready")
                } else {
                    firstPartyRequest(webView, "register", token, language, userId, ticket) { status ->
                        session.runIfCurrent(ticket) {
                            if (status == "status:200") {
                                prefs.edit().putString(KEY_LAST_SYNCED_USER, marker).putBoolean("delivery_verified", true)
                                    .putLong(KEY_LAST_SYNCED_AT, System.currentTimeMillis()).apply()
                                report("ready")
                            } else {
                                prefs.edit().putBoolean("delivery_verified", false).apply()
                                Log.w(TAG, "FCM registration: $status")
                                report(when (status) {
                                    "server_unconfigured" -> "server_unconfigured"
                                    "csrf:401", "status:401", "account_changed" -> "login_required"
                                    else -> "registration_failed"
                                })
                            }
                        }
                    }
                }
            }
        }.addOnFailureListener { error ->
            session.runIfCurrent(ticket) {
                recordTokenFailure(context, error)
                report("token_failed")
            }
        }
    }

    fun isRegisteredForUser(context: Context, userId: Int): Boolean {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val token = getSavedToken(context) ?: return false
        return userId > 0 && isFirebaseConfigured(context) &&
            androidx.core.app.NotificationManagerCompat.from(context).areNotificationsEnabled() &&
            prefs.getBoolean("delivery_verified", false) && !prefs.getBoolean(KEY_TOKEN_FAILURE, false) &&
            prefs.getString(KEY_LAST_SYNCED_USER, "") == "$userId:${token.hashCode()}"
    }

    fun matchesRegisteredRecipient(context: Context, userId: Int): Boolean = isRegisteredForUser(context, userId)

    fun publishCurrentState(context: Context, webView: WebView, userId: Int, language: AppLanguage) {
        val ticket = session.snapshot()?.takeIf { it.userId == userId } ?: return
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val marker = prefs.getString(KEY_LAST_SYNCED_USER, "").orEmpty()
        val token = getSavedToken(context)
        val status = when {
            userId <= 0 -> "login_required"
            !isFirebaseConfigured(context) -> "firebase_missing"
            !androidx.core.app.NotificationManagerCompat.from(context).areNotificationsEnabled() -> "permission_denied"
            prefs.getBoolean(KEY_TOKEN_FAILURE, false) -> "token_failed"
            token != null && marker == "$userId:${token.hashCode()}" && prefs.getBoolean("delivery_verified", false) -> "ready"
            else -> "unknown"
        }
        publishState(context, webView, userId, language, status, ticket)
    }

    private fun publishState(context: Context, webView: WebView?, userId: Int, language: AppLanguage,
                             status: String, ticket: FcmSessionGuard.Ticket) {
        val allowed = androidx.core.app.NotificationManagerCompat.from(context).areNotificationsEnabled()
        val effective = if (status == "ready" && !allowed) "permission_denied" else status
        val payload = JSONObject().put("status", effective).put("userId", userId)
            .put("enabled", effective == "ready")
            .put("message", if (effective == "unknown") "" else com.example.model.LeskovStrings.notificationStatus(language, effective))
        webView?.post {
            if (!session.isCurrent(ticket)) return@post
            if (!com.example.web.WebNavigation.isTrustedUri(Uri.parse(webView.url.orEmpty()))) return@post
            webView.evaluateJavascript("window.__leskovAppShell && window.__leskovAppShell.setPushStatus($payload);", null)
        }
    }

    private fun firstPartyRequest(webView: WebView, action: String, token: String,
                                  language: AppLanguage, expectedUserId: Int,
                                  ticket: FcmSessionGuard.Ticket, onResult: (String) -> Unit) {
        webView.post {
            if (!session.isCurrent(ticket)) return@post
            val uri = try { Uri.parse(webView.url ?: "") } catch (_: Exception) { null }
            if (!com.example.web.WebNavigation.isTrustedUri(uri)) {
                onResult("wrong_origin"); return@post
            }
            // WebView.evaluateJavascript returns a Promise object, NOT its resolved value.
            // Send the asynchronous result back via an origin-scoped WebMessageListener.
            val requestId = UUID.randomUUID().toString()
            callbacks[requestId] = { status -> session.runIfCurrent(ticket) { onResult(status) } }
            val script = """
                (async function(){
                  const id=${JSONObject.quote(requestId)};
                  let status='unknown';
                  const endpoint='https://lesv.online/mobile_push.php';
                  const abort=new AbortController();
                  const timeout=setTimeout(function(){abort.abort();},3500);
                  try {
                    const csrfReply=await fetch(endpoint+'?action=csrf',{
                      credentials:'same-origin',cache:'no-store',signal:abort.signal});
                    if (!csrfReply.ok) status='csrf:'+csrfReply.status;
                    else {
                      const csrf=await csrfReply.json();
                      if (!csrf.ok || typeof csrf.csrf !== 'string' || !csrf.csrf) status='csrf_missing';
                      // Compare the authenticated server identity; never send a claimed user_id.
                      else if (csrf.user_id !== ${expectedUserId}) status='account_changed';
                      else {
                        const body=new URLSearchParams();
                        body.set('csrf_token',csrf.csrf);
                        body.set('action',${JSONObject.quote(action)});
                        body.set('token',${JSONObject.quote(token)});
                        body.set('language',${JSONObject.quote(language.code)});
                        const resp=await fetch(endpoint,{
                          method:'POST',credentials:'same-origin',
                          headers:{'Content-Type':'application/x-www-form-urlencoded;charset=UTF-8'},
                          signal:abort.signal,body:body});
                        const result=await resp.json();
                        const needsDelivery=${action == "register"};
                        status=resp.ok && result.ok ?
                          (!needsDelivery || result.delivery_ready===true ? 'status:200' : 'server_unconfigured') : 'status:'+resp.status;
                      }
                    }
                  }catch(e){status='network_error';}
                  finally {
                    clearTimeout(timeout);
                    try { window.LeskovFcmBridge.postMessage(JSON.stringify({id:id,status:status})); }
                    catch(e) { /* the WebView has navigated and will retry next session */ }
                  }
                })();
            """.trimIndent()
            webView.evaluateJavascript(script) { result ->
                // Rejected injection or destroyed page: do not keep callbacks indefinitely.
                if (result == null) {
                    callbacks.remove(requestId)?.invoke("page_unavailable")
                }
            }
            webView.postDelayed({
                callbacks.remove(requestId)?.invoke("bridge_timeout")
            }, 5500)
        }
    }

    /** Unregister before invalidating the local token and ending the PHP session. */
    fun unregisterTokenOnServer(context: Context, webView: WebView?, onComplete: () -> Unit) {
        // A late unregister completion must not delete a token belonging to a later login.
        val ticket = session.logoutTicket() ?: return
        val expectedUserId = ticket.userId ?: return
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val token = prefs.getString(KEY_FCM_TOKEN, null)
        prefs.edit().remove(KEY_LAST_SYNCED_USER).remove(KEY_LAST_SYNCED_AT).remove(KEY_TOKEN_FAILURE)
            .remove(KEY_FCM_TOKEN).remove("delivery_verified").apply()
        fun done() {
            session.runIfCurrent(ticket) {
                if (isFirebaseConfigured(context)) {
                    FirebaseMessaging.getInstance().deleteToken().addOnFailureListener {
                        Log.w(TAG, "Unable to invalidate local FCM token")
                    }
                }
                onComplete()
            }
        }
        if (webView == null || token.isNullOrBlank() || expectedUserId <= 0) done()
        else firstPartyRequest(webView, "unregister", token, AppLanguage.RU, expectedUserId, ticket) {
            if (it != "status:200") Log.w(TAG, "FCM unregister failed: $it")
            done()
        }
    }
}
