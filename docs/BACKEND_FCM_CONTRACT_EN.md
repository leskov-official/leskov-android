# LESKOV Native Push — Android and server contract

**Client version: 3.5.0** · English · [Русский](BACKEND_FCM_CONTRACT.md) · [Eesti](BACKEND_FCM_CONTRACT_ET.md) · [Release review](ANDROID_3_5_0_EN.md) · [Test plan](RELEASE_CHECKLIST_EN.md)

This document describes the implementation in the repository sources and the requirements for a live deployment. On 26 December 2026, the owner reported that a physical Android device running 3.5.0 registered for notifications, and actual notifications and video calls worked. This establishes the basic user flow as reported by the owner; the exact deployed PHP version, full server audit, background delivery matrix and recipient isolation have not been independently confirmed.

## Current repository implementation

- Client: [FcmTokenManager.kt](../app/src/main/java/com/example/push/FcmTokenManager.kt), [LeskovFirebaseMessagingService.kt](../app/src/main/java/com/example/push/LeskovFirebaseMessagingService.kt).
- Server: [mobile_push.php](../backend/mobile_push.php), [includes/mobile_push.php](../backend/includes/mobile_push.php). The server integration archive provides the HTTPS endpoint `https://lesv.online/mobile_push.php`. The state of the live website must be checked separately.
- Firebase project: `leskov-b3863`; Android package: `com.aistudio.leskov.musix`. Genuine Android configuration is supplied to the signed build through the existing GitHub Secret. The server-side service-account key is not part of client configuration and must never be placed in the APK, repository or web-root.

### Identifying the authenticated account

`GET /mobile_push.php?action=csrf` is called from a trusted WebView with a valid server session. The implementation returns JSON:

```json
{
  "ok": true,
  "csrf": "<session-CSRF-token>",
  "user_id": 123,
  "delivery_ready": true
}
```

The example values are illustrative. For an unauthenticated, blocked or disabled account, the endpoint returns 401. `user_id` must be a number and match the current server user. The 3.5.0 client compares it with the expected account before registration or unregistration. On a mismatch, the operation stops.

### Registration / unregistration

`POST /mobile_push.php` uses a valid same-origin session, CSRF and the fields `action` (`register` or `unregister`), `token`, `language`. The client does not send a claimed `user_id` as proof of identity. The server obtains the ID from the authenticated session and applies CSRF checks, rate limiting and token validation.

The `mobile_push_devices` table stores a token hash for lookup, the token itself for sending, owner user ID, language and update time. Re-registration binds the token to the current user; unregistration removes only the current user's record. The database and backups require restricted access and token protection; storing a hash in a separate field does not itself imply encryption of the token.

`delivery_ready: true` in the current server implementation means that server-only credentials are available and basically valid. It does not confirm IAM permissions, token validity or delivery of a particular notification. Successful registration likewise does not establish actual delivery.

## Sending and calls

The implementation sends FCM HTTP v1 data messages to registered devices, removes tokens marked `UNREGISTERED` and uses a limited TTL for calls. The service-account private key and OAuth tokens remain server-side. User settings, recipient authorization and lock-screen text privacy must be checked separately.

The client checks `recipient_id` when this identifier is present in the data payload. The actual format of each notification type on the live server and account-switch behavior must be checked; the field must not be assumed present for all events. Calls require a valid `call_id`, current state and a cancellation event. Tapping a notification may open LESKOV but is not equivalent to accepting the call on the server or establishing a WebRTC connection.

## Acceptance on the live website and phone

1. Compare the live Firebase configuration and server API version without publishing keys or tokens.
2. Obtain the current CSRF response in an authenticated test session; check numeric `user_id`, registration and unregistration without the client sending a claimed ID.
3. Confirm actual delivery to a phone: app open, background, normal Activity closure, locked screen; check category settings and denial of notification permission.
4. Sign in, sign out and rapidly switch between test accounts. Stale responses must not change the new session's readiness; notifications for the previous account must not appear for the new account.
5. Check an incoming call, its cancellation and actual acceptance/declining on the server between two devices.
6. In the event of Firebase Installations HTTP 400, check configuration, APIs and key restrictions according to the [diagnostic plan](ANDROID_3_4_4_RU.md#firebase-installations--http-400), without changing the package ID, signing identity or protection settings to bypass problems.

## Historical records

- [Server integration, 4 November 2026](../backend/README_RU.md).
- [Registration check, 4 November 2026](FIREBASE_3_3_1_STATUS_RU.md).
- [Server configuration check, 5 November 2026](FIREBASE_3_4_1_STATUS_RU.md): OAuth and FCM validate_only succeeded; a previously saved token was UNREGISTERED. This is historical evidence of configuration, not actual delivery today.

The original project export included fake Firebase configuration and unverified endpoints. These historical defects should not be confused with the current source contract. The signed 3.5.0 build passed configuration verification; the owner separately reported successful basic delivery. HTTP 400 in the R2DBox report remains a sandbox observation of undetermined cause. The full live server and phone scenario is a separate check.
