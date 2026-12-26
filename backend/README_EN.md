# LESKOV Android 3.3.1 server integration

Historical documentation · English · [Русский](README_RU.md) · [Eesti](README_ET.md)

> [!NOTE]
> Historical deployment record from 4 November 2026. The following day, [the server-side FCM configuration was checked](../docs/FIREBASE_3_4_1_STATUS_RU.md). The state as of the original date is preserved below. Current contract and required checks for 3.5.0: [BACKEND_FCM_CONTRACT.md](../docs/BACKEND_FCM_CONTRACT.md).

The changes were applied on 4 November 2026 to the Linux server at `/var/www/lesv.online`.
Copies of the original files are stored outside the web root: `/home/lesvonline/leskov-backups/`.

For another server, first run `patch --dry-run -p1 < site-integration.patch`
in the site's root directory. Then apply the patch and copy `mobile_push.php` and
`includes/mobile_push.php` into the corresponding site directories. Do not replace the entire
site with this directory. PHP curl, openssl, and MySQL are required; the device table
is created on the first request. Unauthorized requests receive 401;
registration changes require a valid session CSRF token.

Configured:
- registering/reassigning a token to the current user and removing it on logout;
- refreshing the Android registration once a day;
- FCM HTTP v1 for messages and social events, with push notification settings checked;
- notifications and notification cancellation for both calling mechanisms;
- short TTL for calls, with expired and cancelled calls ignored in Android;
- call windows for both calling mechanisms (messages and profile) in feed, discover, search, gifts, notifications, saved, user, secret;
- closing the profile call window when the other party cancels;
- absence of the profile sidebar in the main Android feed.

The project `leskov-b3863` is missing the server key required for actual delivery.
Place the service account JSON **outside the site directory**:
`/etc/leskov/firebase-service-account.json`, with read access limited to the administrator
and PHP-FPM (for example, root:www-data, 0640; directory 0750).
Alternatively, set the PHP-FPM variable `GOOGLE_APPLICATION_CREDENTIALS`.
The account needs the `cloudmessaging.messages.create` permission, for example through the role
`roles/firebasecloudmessaging.admin`; Firebase Cloud Messaging API (v1) must
be enabled in Google Cloud. Do not include the key in GitHub, the APK, or correspondence.

The remaining checks require access to Firebase Console and a phone:
account permissions, API status, sending to a real FCM token,
receipt in the background/on the lock screen, and acceptance of a WebRTC call.
Overview screenshots and a successful build do not, on their own, confirm delivery.
