# LESKOV Android 3.5.0 — release review and acceptance

**26 December 2026** · [GitHub Release v3.5.0](https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0) · English · [Русский](ANDROID_3_5_0_RU.md) · [Eesti](ANDROID_3_5_0_ET.md) · [Overview](../README.md) · [Full test plan](RELEASE_CHECKLIST_EN.md)

> [!IMPORTANT]
> Signed-file verification, dependency analysis and sandbox results apply only to the APK identified below. On their own they do not establish actual push delivery, calling on physical devices or the state of the current production server deployment. The owner's separate phone result is recorded below.

## Changes

- More → Support shows `info@lesv.online`. This address is used in the mail app and when copying. The subtitle, email subject and copy feedback are localized in RU / ET / EN.
- FCM registration and unregistration check the authenticated user's ID in the CSRF response and are bound to the session generation so stale asynchronous responses do not alter the new session's state.
- System camera and microphone permission results belong to a particular request and trusted WebView document. Competing and canceled requests must not receive another request's result. Physical-device checks are listed below.
- Package ID, previous certificate, minimum Android version and permissions remain unchanged.

## Build identity

| Parameter | Value |
|---|---|
| Version | 3.5.0 / versionCode 19 |
| Package ID | `com.aistudio.leskov.musix` |
| Android | 8.0+ (API 26), compile/target SDK 36 |
| Source commit | [71754dd00449d46eaff4e1cf95773268e5b24855](https://github.com/leskov-official/leskov-android/commit/71754dd00449d46eaff4e1cf95773268e5b24855) |
| Signed build | [GitHub Actions #11](https://github.com/leskov-official/leskov-android/actions/runs/52011002097), successful |
| Certificate | APK and AAB signed with the previous trusted app-signing key |

**File SHA-256**

```text
LESKOV-3.5.0.apk
2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c

LESKOV-3.5.0.aab
ce2cb29cabb18f566b11b1c5e5a71ebdef077d81d3ac608cfe6b8d2493c217db
```

**Signing certificate SHA-256**

```text
529ec8e62e4711e31492c320c664b1ea4ad1a77de33bdd9ad69542e7cc4e7938
```

## Recorded results

| Check | Result |
|---|---|
| Signed workflow | Successful run #11: static checks, regressions, Android unit tests, lint, APK/AAB, signature, package, version and checksums |
| OSV | 151 resolved runtime Maven modules; no known advisory matches at build time |
| VirusTotal Detection | [0/64](https://www.virustotal.com/gui/file/2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c) for the identified APK |
| VirusTotal Behavior | R2DBox + Zenbox; Detections, IDS, Sigma: Not Found; 9 informational MITRE signatures |
| Full Zenbox report | 26.12.2026 21:33:18; 9/100, Non Malicious; one dropped file classified as non-malicious |
| R2DBox Firebase Installations | POST → HTTP 400 in the sandbox; cause not established. This does not invalidate the owner's separate successful result on a real device. |

The 3.5.0 report applies only to this APK. Results for other builds are preserved separately in the [release archive](RELEASE_ARCHIVE.md) and do not transfer to the current version. A signature, OSV or sandbox analysis cannot be treated as proof of the absence of all vulnerabilities.

## Acceptance on a physical device and live server

### Owner confirmation · 26 December 2026

On a physical Android device running LESKOV 3.5.0, the owner reported:

- [x] Device successfully registered for notifications (owner report).
- [x] Actual notifications arrive and work correctly (owner report).
- [x] Video calls work (owner report).

This establishes basic FCM registration, notification delivery and video calling on the live project as reported by the owner. Device model/Android version, detailed logs and the individual scenarios below were not additionally recorded. This result is not equivalent to a full live-server audit, proof of recipient isolation or the entire test matrix.

### Separate scenarios to confirm

Record actual results, date, device model and Android version for the separate checks listed below. They are not considered complete based on CI, the VirusTotal report or the owner's overall positive assessment.

- [ ] Install the APK with the stated SHA-256; verify a clean installation and an update from the previous stable release without uninstalling the app; Google Play Protect is enabled.
- [ ] Check More → Support in RU / ET / EN, with and without a mail app, without sending an email.
- [ ] Check sign-in/sign-out, account switching, stale push registration/unregistration responses and whether the actual CSRF response matches the current contract.
- [ ] Separately verify FCM token receipt and notification delivery in each mode: screen open, background, normal Activity closure, locked screen; no notifications from the previous account after a session change.
- [ ] Separately check an audio call and the full calling matrix between two test accounts: permission, denial, cancellation, retry, navigating to another page during a system request, Activity change and ending a call.
- [x] Verified on 27 December 2026 (EET): the APK downloaded from the official installation page has the same SHA-256 as the GitHub release listed above.

See the [current FCM contract](BACKEND_FCM_CONTRACT_EN.md), [Firebase Installations HTTP 400 diagnostics](ANDROID_3_4_4_RU.md#firebase-installations--http-400) and [general acceptance test plan](RELEASE_CHECKLIST_EN.md). Historical results from the initial releases are preserved separately.

---

[Security policy](../SECURITY.md) · [info@lesv.online](mailto:info@lesv.online) · [LESKOV](https://lesv.online/)
