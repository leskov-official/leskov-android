# 3.4.1 fixes based on phone screenshots

Historical documentation · English · [Русский](ANDROID_3_4_1_RU.md) · [Eesti](ANDROID_3_4_1_ET.md)

Screenshots IMG_6330–6339 showed enlarged web text, clipped tabs, an extra playback button, and incorrect video call dimensions. The previous check of guest pages only did not cover these scenarios.

## Changes

- WebView textZoom is back to 100%. The system fontScale no longer multiplies site dimensions. Manual pinch-to-zoom is retained; root CSS zoom/transform is not applied.
- Six equally sized tabs fit without horizontal scrolling: the tab is 50 dp high, the icon is 20 dp, and its label is compact. Navigation label scaling is limited to 115%; the full name is available to TalkBack. The rest of the native interface retains the system font.
- Removed duplicate IME padding and previous generic injections that changed profiles and constrained full-screen role=dialog elements to card dimensions.
- CSS separately adapts headings, forms, settings tables, the main Premium player, incoming calls, and active calls for both engines. The full-screen backdrop occupies the entire WebView; only the card scrolls. Call controls wrap within two columns.
- Navigating through Android navigation invokes the site's actual `__leskovNavigateWithPlayer`. The same web audio element, position, queue, and the site's own controls remain in the same document. The site's own navigation history is supported.
- Removed LeskovNativeAudioService/Media3, audio handoff on Home/file selection, and the extra button inside the player. Android MediaSession controls the original web player and shows a system notification without playing a second stream.
- When a call is displayed, the bottom bar is hidden; navigation and Back protect the active call from accidental destruction of the document.
- A cancelled WebRTC PermissionRequest is no longer used after the system dialog returns. The media service's BroadcastReceiver is registered with an explicit flag; its state is cleared after the service finishes, and stopping does not start a new service.

## Firebase

The `leskov-b3863` project and Android package `com.aistudio.leskov.musix` match the supplied console screenshots and local google-services.json. The APK configuration remains private, and GitHub Actions now refuses to build an APK without it.

On the server, during the check on 05.11.2026, one registered device was present, with the most recent registration at 18:03:48. The service account key for server-side delivery was missing. Having the project in Firebase Console and google-services.json in the APK does not replace server-side authorization for FCM HTTP v1.

- The `[data-notifications-push-enable]` button in WebView is re-enabled and invokes the native FCM permission/registration request. Browser Web Push is not started.
- The registration response is parsed as JSON. The interface distinguishes a registered device, missing APK configuration, Android permission denial, token error, sign-in requirement, and missing server key.
- The server endpoint saves the device even before key setup and returns `delivery_ready`. The change was applied to the local server; PHP syntax was checked, and an unauthorized request still receives 401.
- Delivery requires the project's service account JSON in `/etc/leskov/firebase-service-account.json` or GOOGLE_APPLICATION_CREDENTIALS. The key is not included in the app or on GitHub. Once it is supplied, OAuth/FCM v1 and delivery on a real device must be tested.

## Checks

- Offline audio bridge and app shell tests: sources, pause, metadata, seeking, commands for both players, navigation, call protection, and enabling the native Push button.
- Real `player.min.js` and `site.min.js` in Chromium with local WAV files: play/pause/resume/seek/next; navigation from the app and Back preserve **the same document and the same audio that continues playing**. The extra button is absent.
- Real call markup from messages.php and includes/calls.php without personal data: 32 combinations of both engines, light/dark theme, and portrait/landscape orientation. Buttons do not extend outside the screen or clip text.
- Real notification center and settings markup with synthetic data: widths of 320/360/412 px, page and modal boundaries, and enabling the Android Push button even after it is disabled by a browser script.
- Android tests check that all six tabs are displayed at 320 dp with a 200% system font, in Russian and Estonian.
- CI: assembleDebug, Robolectric, lintDebug. The complete log and APK are available in GitHub Actions for the corresponding commit.

Repeat the browser tests: Playwright is installed outside the project; NODE_PATH points to its node_modules.

```bash
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_premium_player.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_call_layout.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_notifications_layout.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_mobile_layout.cjs
```

Passing the build and browser test environment does not prove that there are no Samsung crashes. Android logcat is needed to confirm the exact cause of the earlier crash. Real WebRTC testing between devices, playback while the device is locked, and FCM delivery after the server key is connected remain separate on-phone acceptance tests.
