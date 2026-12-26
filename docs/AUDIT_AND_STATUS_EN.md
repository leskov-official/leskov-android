# LESKOV Android — audit of the exported project

[English](AUDIT_AND_STATUS_EN.md) · [Russian](AUDIT_AND_STATUS.md) · [Estonian](AUDIT_AND_STATUS_ET.md)

> [!NOTE]
> Historical audit record. The findings, fixes and unverified items describe the exported project and the environment available during that audit, not the current release.

Source: the uploaded archive `leskov.zip` (it contained the complete Android/Kotlin project and the results of an interrupted Google AI Studio generation). AndroidManifest, Gradle, ViewModel, MainActivity, MediaService, WebView, Firebase classes and the original server-side JS/PHP from the previously supplied website archive were examined.

| Priority | Finding | Fix / status at the time |
|---|---|---|
| P0 | `google-services.json` contained a known fake project_number/API key. | Removed; Gradle applies Google Services only with a real file. The owner's Firebase service configuration was still required. |
| P0 | `LeskovMediaService.kt` used an undeclared variable, `audioManager`. | Fixed in the source code by removing the unused line. A Kotlin/Gradle build still needed to be performed in Android Studio. |
| P0 | The client sent a token to unverified `profile.php?ajax=register_fcm_token` URLs without proof of server-side authorization. | Unsafe sending was disabled. A server contract and FCM HTTP v1 were required. |
| P0 | Outgoing call: JS monkey-patched all `getUserMedia` calls and stopped all tracks every 500 ms, even if the UI had not yet entered the active state. | The harmful interception was removed. Call state was once again owned by the server-side `scripts/calls.js`. |
| P0 | The Accept notification merely opened `profile.php?section=calls`; the server did not accept the call. | The misleading button was removed pending implementation of a real call action API. |
| P1 | JS reported music as paused during loading and did not account for `playing`/`loadeddata`/`error`. | State detection and correct synchronization in the native notification were improved. |
| P1 | Native notification Play/Pause controlled whichever audio elements it found first and could affect two players at once. | The active `window.__leskovPlayerManager.active` was used, with a fallback to only one HTML audio element. |
| P1 | `addJavascriptInterface` was accessible to scripts in subframes. | Replaced with a WebMessageListener restricted to the HTTPS origin and main frame. AndroidX WebKit was added. |
| P1 | Logout deleted cookies before requesting server-side logout, without destroying the server session. | The verified `auth.php?logout=1` route was used; ViewModel recognizes this route. |
| P1 | Activity and Compose both called `WebView.destroy()` during `onDestroy`. | Removed the duplicate destruction in Activity. |
| P1 | Initial loading/a guest page could start empty pause services. | The native service does not start when there was no prior playback. |
| P1 | The native FCM default small icon was not defined at the Manifest level. | A white vector icon and a system channel were defined. |
| P1 | WebChromeClient could grant all WebView `resources` without checking unknown types. | Unknown permissions are rejected and capture is restricted to the main domain. |
| P1 | In `build.gradle.kts`, the debug build was tied to the missing `${rootDir}/debug.keystore`, preventing local Gradle builds. | Switched to the standard automatic AGP debug signing. |
| P2 | Google AI Studio content included generated TXT/PNG files and Gemini API examples that were unnecessary in Android Studio. | Unnecessary AI artifacts and unused libraries were removed. |

## Items not confirmed because build environment/server resources were unavailable

- **APK:** Android SDK/Gradle were absent from the container at the time; `assembleDebug`, instrumentation, UIAutomator and physical-device tests were not performed.
- **Push:** A real Firebase project, registration backend and FCM server sender were unavailable; no test remote push notification was sent.
- **Background music:** HTML5 audio does not survive a full PHP page load without a dedicated Media3 stream owner; at that point the service only observed playback and provided notifications.
- **Calls:** Actual answering/rejection and Bluetooth/camera verification required at least two accounts, two devices and server-side call integration.
- **Google Play:** A signed AAB, Data Safety, account deletion, the UGC moderation report and the digital purchases policy had not been verified separately.

## Static checks performed in that session

- XML in AndroidManifest and the resources was successfully parsed by an XML parser.
- JS injected into WebView from Kotlin was checked with `node --check`.
- The fake Firebase file and the explicitly fabricated FCM token submission were no longer present in the project.

This was **corrected source code for further building**, not evidence of a finished Play Store product.
