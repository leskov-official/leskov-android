# LESKOV Android 3.2 — fixes following Samsung testing

**English** · [Russian](LESKOV_3_2_CHANGES_RU.md) · [Estonian](LESKOV_3_2_CHANGES_ET.md)

## Source code changes

1. WebView: on small screens, the site interface is scaled down using responsive CSS and correct viewport/scaling settings. textZoom=90%; all pages, forms and pop-ups require on-device testing. The user can manually adjust the zoom with a gesture.
2. Removed the duplicate native **mini-panel** above the bottom navigation. The main visible player is the site's original player. Media3 remains the service for transferring supported HTTPS tracks to background playback and controlling them from the locked screen. Complete synchronization of the site player's indicators with Media3 when changing PHP documents requires a coordinated server API: do not claim this scenario is fully resolved without testing.
3. Track data transfer: the title, artist and first suitable cover image are read from the site's Media Session or DOM. Only HTTPS cover images from the lesv.online domain are transferred to native services. The legacy WebView notification uses Android MediaSession/MediaStyle for the lock screen and downloads cover images safely with size and time limits. On Android 13+, notification appearance is determined by the OS itself.
4. Bottom navigation: more compact labels; “Profile” should not be truncated at the normal system font scale.
5. Installation and splash icons: the original LESKOV emblem is reduced in size on a white background without altering the artwork itself.
6. Web Push settings pages: the “Enable Push” button is routed to a secure native bridge; wording of the notification about unavailable browser Push has been clarified. **Real FCM is not yet possible without Firebase configuration and server-side delivery**.
7. Robolectric test: corrected the erroneous expectation that the already-open Home page would reload. Tests must run on JDK 21 for API 36.
8. GitHub Actions: SDK action v4; JDK21; lint runs even if tests fail.

## Required actions on the PHP site

The LESKOV_SERVER_CALLS_PATCH.py archive is separate. Analysis of the old archived code showed that `feed.php`, `search.php`, `discover.php`, `notifications.php` do not include the existing `app_calls_global_html()`/`cms_calls_assets()`. The script adds the existing server component only for authenticated users. It does NOT run on its own and is NOT a substitute for testing the current server code. Run first in staging, with a backup, then verify real incoming calls from another account.

## Build testing

For GitHub: extract the PATCH over the contents of the current `~/Projects/leskov-android`, run `git add -A && git commit && git push`. In `Actions`, check `assembleDebug`, `testDebugUnitTest`, `lintDebug` and download the new `LESKOV-Android-debug-APK`.

**Important:** the APK from the new CI build may have a different debug signature. If Android refuses to update the old test installation, uninstall the old version before installing the new one (local APK data will be removed; server-side account data is retained).

None of these changes has been verified here by running on Android: static checks are not a substitute for building and real-world testing. The version is ready **for rebuilding and testing**, not for publication on Google Play.
