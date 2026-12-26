# Android 3.4.2

Historical documentation · English · [Русский](ANDROID_3_4_2_RU.md) · [Eesti](ANDROID_3_4_2_ET.md)

Changes based on screenshots IMG_6343–IMG_6353:

1. Push: expandable text, categories, and a branded logo with safe padding; tapping opens the internal page, including when launched from the closed app.
2. Profile, feed, and search: container width limits, metadata wrapping, and compact search that stays within the screen.
3. Compact branded app messages. The notification center receives the confirmed Firebase registration and Android permission state; the enabled button opens system settings. Returning from settings refreshes the state.
4. The sticker scrollbar is hidden while scrolling is retained.
5. The three Premium player modes are in one compact row.
6. In conversations, the history or list scrolls; the header and send form remain visible.
7–8. The guest card and More menu items are smaller, and their font growth is limited.
9–11. The notification icon, notification logo size, and proportions of the site header logo were corrected. Track artwork remains in the media metadata for the lock screen.
12. Liking and adding a track use the protected JSON endpoint mobile_tracks.php. The interface changes after server confirmation, and the Premium queue is updated without switching the current audio. Premium verification, CSRF, track availability checking, and rate limiting are retained.

The server files backend/mobile_tracks.php, mobile_push.php, includes/mobile_push.php, and notification-target-url.patch were applied to lesv.online. The Firebase key was not changed and is absent from the repository. Backups of the server files were saved outside the site.

Checks: tools/test_app_shell.js; tools/test_player_bridge.js; tools/validate_source.py; PHP lint; tools/test_mobile_backend.py (authorization, CSRF, Premium, track availability, successful operations); browser fixtures tools/check_3_4_2.cjs (320/360/412 px, including conversations and scroll retention). Native tests NotificationPresentationTest and CompactChromeTest run in CI along with the build and Android lint.

The OS controls the Android system permission prompt and the appearance of the system panel. Branding applies to app messages and notification content. Testing on a real phone after APK installation is required; browser fixtures do not replace it.
