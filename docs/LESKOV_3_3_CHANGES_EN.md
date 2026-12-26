# LESKOV Android 3.3 — fixes following Samsung testing

**English** · [Russian](LESKOV_3_3_CHANGES_RU.md) · [Estonian](LESKOV_3_3_CHANGES_ET.md)

This is a patch for the GitHub repository `leskov-official/leskov-android` on top of successful build #5 (commit `4c9bd31`).

## Changes made in the Android code

1. Embedded site: removed the global CSS `html { zoom: .82 }`, which broke window coordinates, fixed layers and responsive width. Standard textZoom=100% is retained. Large H1/H2/H3 headings have been reduced and media/form widths limited; notification settings dialogs are height-limited and have their own scrolling. This cannot be considered verified without new screenshots on the phone.
2. Native guest screens (Feed, Chats, Profile): reduced spacing, logo size, button height and maximum card width.
3. Adaptive icon: replaced the dark background with white, so it does not appear as black bars to the left and right of the original square image. The original LESKOV graphics have not been replaced. The installer and home screen still use Samsung's masking rules; SplashScreen is a separate resource.
4. Embedded WebView: added `onRenderProcessGone` with Activity recreation. This handles *one class* of Chromium failures. If the application process crashes for another reason, a `FATAL EXCEPTION` from the phone is needed; see `tools/CAPTURE_ANDROID_CRASH_RU.sh`.
5. Audio from the web player: Android MediaSession receives position, duration and indicators of whether “Next/Previous” buttons exist. Android may render progress/seeking; arrows are provided **only when working controls are detected on the website**. Cover images are decoded within memory limits. Android 13+ determines the card appearance in the notification panel/on the lock screen itself.
6. After navigating to the next PHP page, Android sends the event `leskov:native-playback` and, if an existing web player is found, adds a compact control for the current native playback inside it, without a second player above the bottom navigation. The server-side UI must listen to this event to fully synchronize its own playlist/progress; contract below.
7. The bottom navigation URL state is recorded after the page actually loads, not when it is tapped. A test has been added confirming direct navigation of an authenticated user to `feed.php`, but if the PHP server responds with a redirect to `profile.php`, this cannot be fixed solely in Android. The problematic redirect is logged by `LeskovNavigation`.
8. The APK version has been raised to `3.3.0` / versionCode 6.

## Limitations and unconfirmed items

- **The actual cause of the Samsung crash has not yet been identified.** Potential causes have been handled (renderer death, large bitmaps, foreground service start refusal), but Logcat is required for a complete fix.
- **Feed → Profile navigation**: the Android code selects `feed.php`. If the server itself returns `302 Location: profile.php` or redirects using JavaScript, a server-side fix is needed. Check the `LeskovNavigation` log.
- **Complete synchronization of the site with Media3**: Android emits an event, but the site's web player must support it (and reverse commands) on the server side. Do not mark the issue resolved until an end-to-end test has been performed.
- **Prev/Next within Media3**: when only one selected stream is available, the native queue has no next tracks. A complete queue would require passing the authorized server playlist without bypassing Premium.
- **Native FCM push**: Firebase and the server endpoint still need to be configured separately. The media player in the system notification does not replace FCM.
- These changes passed static validation only, **not Gradle or Samsung testing**. After pushing, check `assembleDebug`, `testDebugUnitTest`, `lintDebug` and download the new APK.

## Site-side media event

The site can subscribe to this event:

```javascript
window.addEventListener('leskov:native-playback', function (event) {
  const {active, playing, title, artist} = event.detail;
  // Показать в оригинальном UI, что поток сейчас управляется Android Media3;
  // обновлять Play/Pause и текущий трек без повторного запуска HTML <audio>.
});
```

This handler is an example of the contract; **it has not yet been installed on `lesv.online`**. Do not play the same stream simultaneously in WebView and Media3.
