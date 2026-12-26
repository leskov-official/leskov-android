# LESKOV 3.3.1 — verification on 4 November 2026

Historical documentation · English · [Русский](FIREBASE_3_3_1_STATUS_RU.md) · [Eesti](FIREBASE_3_3_1_STATUS_ET.md)

Android code: c4a005d. GitHub Actions: https://github.com/leskov-official/leskov-android/actions/runs/41824617607

Confirmed by the CI log: the FIREBASE_ANDROID_CONFIG_BASE64 secret is present,
the leskov-b3863 project configuration with package com.aistudio.leskov.musix
passes validation; assembleDebug, testDebugUnitTest, and lintDebug completed successfully.
The APK is in the LESKOV-Android-debug-APK artifact of the indicated build.

On the server, PHP syntax checks passed; the mobile_push_devices table was created
and is accessible to PHP-FPM. Public mobile_push.php without a session returns 401 JSON.
The server file patch was checked using git apply --check on copies of the original files.

Chromium/Playwright, viewport 412×915, test signaling responses without real
accounts/calls: feed.php, discover.php, search.php — displaying the call window and sending
a rejection for a call from messages; displaying the window and closing it following remote cancellation
for a call from profile. No JavaScript errors were detected. This is not a test of
real WebRTC between devices or FCM delivery.

Remaining work: the Firebase service account is missing; there is no authorized access
to Firebase Console. Cloud Messaging API v1 and IAM status have not been checked.
The FCM test on a phone (in the background, on the lock screen, after logout) has not been performed.
Connection details: backend/README_RU.md.
