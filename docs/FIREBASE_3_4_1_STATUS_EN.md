# Firebase: connecting server-side delivery, 05.11.2026

Historical documentation · English · [Русский](FIREBASE_3_4_1_STATUS_RU.md) · [Eesti](FIREBASE_3_4_1_STATUS_ET.md)

The key for the user-provided service account was checked: project `leskov-b3863`, valid private key. It was installed outside the web root: `/etc/leskov/firebase-service-account.json`, owner root, group www-data, mode 0640. The PHP user was granted only traversal access through `/etc/leskov` using ACL. The contents of the key were not included in the repository, APK, or logs.

Checks were performed as www-data with the site's actual functions:

- `app_mobile_push_delivery_ready()` → true.
- Retrieving an OAuth access token → successful; the token was not printed.
- FCM HTTP v1, `validate_only: true`, test topic → HTTP 200. API access and sender permissions were checked without delivering a message.
- Checking the only saved device registration → HTTP 404, `UNREGISTERED`. The most recent registration in the table at the time of the check was 05.11.2026 18:03:48. This token is no longer valid.

The server-side configuration has been connected. To complete testing on a phone, open app 3.4.1, sign in, and tap More → Notifications, then recheck the fresh registration. Actual notification delivery to the phone was not confirmed at this stage; test notifications were not sent.

The validation-only mode without delivery is described in the [FCM HTTP v1 API](https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages/send).
