<p align="center">
  <a href="https://lesv.online/"><img src="app/src/main/res/drawable-nodpi/leskov_application_icon.png" width="104" alt="LESKOV"></a>
</p>

<h1 align="center">LESKOV for Android</h1>
<p align="center"><strong>Discover tracks, follow artists and keep conversations going on Android.</strong></p>

<p align="center">
  <a href="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml"><img src="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml/badge.svg?branch=main" alt="Android CI"></a>
  <a href="https://developer.android.com/about/versions/oreo"><img src="https://img.shields.io/badge/Android-8.0%2B-3DDC84?logo=android&logoColor=white" alt="Android 8+"></a>
  <a href="https://kotlinlang.org/"><img src="https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?logo=kotlin&logoColor=white" alt="Kotlin and Jetpack Compose"></a>
  <a href="https://github.com/leskov-official/leskov-android/releases/tag/v3.4.9"><img src="https://img.shields.io/badge/release-3.4.9-2863d9" alt="Stable release 3.4.9"></a>
</p>

<p align="center">
  <strong><a href="https://github.com/leskov-official/leskov-android/releases/download/v3.4.9/LESKOV-3.4.9.apk">Download APK · 3.4.9</a></strong> &nbsp;·&nbsp;
  <a href="https://lesv.online/install.php">Installation guide</a> &nbsp;·&nbsp;
  <a href="https://lesv.online/">Open LESKOV</a>
</p>
<p align="center">
  <a href="https://github.com/leskov-official">LESKOV profile</a> &nbsp;·&nbsp;
  <a href="https://github.com/leskov-official/leskov-android/releases">All releases</a> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Support</a>
</p>

---

**Explore this guide**

[Install](#download-and-install) · [Experience](#experience) · [Candidate changes](#whats-new-in-350-candidate) · [Stable changes](#whats-new-in-349) · [Verification results](#release-verification)

[Platform](#platform) · [Developer setup](#developer-setup) · [Security](#security-and-privacy) · [Documentation](#documentation)

## Download and install

> [!NOTE]
> **Source candidate: 3.5.0 (versionCode 19).** The native support contact and session/permission lifecycle fixes require candidate verification. The published stable APK and verification results below remain 3.4.9 until a new signed candidate passes review and device acceptance and is published separately.

### Stable release · 3.4.9

Requires Android 8.0 or later. Get the signed APK above or visit the [official installation page](https://lesv.online/install.php).

1. Download the signed release APK from the official release.
2. Compare its SHA-256 checksum with the release notes and verify the signing certificate.
3. Keep Google Play Protect enabled when installing.

> [!IMPORTANT]
> Use only a verified signed release APK. Debug builds are for testing only. If installation is blocked as harmful, stop and contact the developer. The web app is available as an alternative.

> [!NOTE]
> **Updating an existing installation?** Android normally blocks downgrades. Before uninstalling, check your account access and local data. You can use the [web app](https://lesv.online/) in the meantime.

The existing 3.4.9 native support menu may show the former address. For current support, use [info@lesv.online](mailto:info@lesv.online) directly.

### APK SHA-256

```text
6733f8ecb668755467b7f2918f32cadff765e351ec8328a45863836ff67483f8
```

## Experience

- **Music & media:** website-owned playback with Android MediaSession, track artwork and background controls.
- **Community:** feed, search, profiles and artist content.
- **Conversations:** messages, photos, attachments, voice messages and video calls where available.
- **Notifications:** FCM integration, deep links to conversations, sender avatars when available; OS privacy settings apply.
- **Personalization:** light, dark and seasonal website themes; native guest navigation.

**Available languages:** [English](https://lesv.online/index.php?home_lang_select=en) · [Eesti](https://lesv.online/index.php?home_lang_select=et) · [Русский](https://lesv.online/index.php?home_lang_select=ru) (links open LESKOV in the selected language).

## What's new in 3.5.0 (candidate)

- The native More → Support menu uses the official `info@lesv.online` contact for both the mail composer and clipboard fallback.
- The support subtitle, email subject and clipboard feedback follow the selected Russian, Estonian or English language.
- Native push-token registration is bound to the current account and session generation. Registration and unregistration check the authenticated account returned by the site's CSRF endpoint.
- Camera and microphone permission results are bound to their original trusted WebView document and request. Competing or canceled requests cannot receive another request's result.
- Before release: verify support in all three languages, login/logout/account switching and real push delivery, and ordinary audio/video calls (including denied and canceled permission prompts) on physical devices. Follow the [release acceptance checklist](docs/RELEASE_CHECKLIST_RU.md). The site's authenticated CSRF response and push contract must be checked against the live deployment; no server changes are implied by this candidate.

## What's new in 3.4.9

- One native-only winter control position for all pages, guest and signed-in modes; the holiday control gets a separate non-overlapping slot when visible.
- Shared dark Pause ink for the site's regular video players, video circles and Search/Discover catalog player; also covers system theme when it is dark. Requires the matching 3.4.9 server CSS patch for browsers.
- Density-independent LESKOV monogram for media, push and Firebase default notification icons. SystemUI chooses tint and size. The original owner-supplied festive logo is retained byte-for-byte as the app and round icon.
- Existing attachment, messaging, logout, signing and security rules are retained.

See the [3.4.9 acceptance notes](docs/ANDROID_3_4_9_RU.md). Security results are specific to the exact binary; see the verification section below. Android and OEM launchers may mask the app icon or use cached icons temporarily; the status bar is monochrome by design.

<details>
<summary>Earlier releases and retained fixes</summary>

### 3.4.8

- Independent thread scrolling, attachment width constraints, Android photo picker and attachment reset. See [3.4.8 acceptance](docs/ANDROID_3_4_8_RU.md).

### 3.4.7

- Website-native messenger layout, direct message routing, sender previews, registered-device notification center, and multi-photo handling. Requires the matching backend patch. See [3.4.7 acceptance](docs/ANDROID_3_4_7_RU.md).

### Inherited 3.4.4 improvements

- Attachment selections now require a resolvable external content provider and an explicit temporary read grant. App-owned and same-UID providers, non-content URIs and invalid multi-file selections are rejected. A result from a navigated-away document is discarded.
- Cloud backup and Android device-to-device transfer exclude app-private storage, preferences, databases and WebView session state.
- Firebase configuration preflight validates the matching Android client, project number, app ID and key format without printing credentials. Token failures clear cached readiness; successful device registration is not proof of actual push delivery.
- The signed workflow checks resolved Maven runtime modules against OSV before signing, verifies both APK and AAB signing identities, and uses updated Node 24 Actions. The OSV audit is a known-advisory check, not an antivirus scan.
- Dialog layout improvements from 3.4.3 are retained and regression-tested at narrow and IME-reduced viewports.

### Retained 3.4.3 improvements

- The messenger follows the site’s responsive layout; native constraints limit horizontal overflow and allow the message thread to scroll independently.
- The native bottom bar hides for the keyboard; the WebView accounts for IME and system insets.
- The app keeps its existing package, scoped first-party web bridges, TLS checks, session and notification integrations. The site owns music playback; Android MediaSession reflects playback status.
- WebView Safe Browsing remains enabled; file URL access is disabled. File selection is restricted to content URIs on the trusted page. External intent launches from page navigation require a user gesture.
- Signed release candidate workflow verifies the package, version, signing certificate, non-debuggable flag and SHA-256. Manual workflow runs produce a candidate for review.

</details>

## Release verification

### 3.4.9

Recorded on 27 November 2026 for the exact candidate from [signed build #7](https://github.com/leskov-official/leskov-android/actions/runs/45983888176).

| Check | Recorded result |
|---|---|
| Source | `100b418` (merge of PR #8) |
| CI and signed build | Successful |
| APK and AAB checksum validation | Passed |
| OSV runtime dependency audit | 151 modules; no known findings |
| VirusTotal | [0/66 detections](https://www.virustotal.com/gui/file/6733f8ecb668755467b7f2918f32cadff765e351ec8328a45863836ff67483f8) |
| Sandbox behavior | No detections, IDS or Sigma matches reported; 9 informational MITRE signatures |

> [!IMPORTANT]
> Compare the 3.4.9 APK against the [digest above](#download-and-install). These results apply to the exact binary, not to subsequent rebuilds. They do not prove the absence of all vulnerabilities or malicious behavior. Certificate verification and device acceptance remain mandatory release gates.

## Platform

| Requirement | Details |
|---|---|
| Android | 8.0+ (API 26) |
| Compile / target SDK | 36 |
| Application ID | `com.aistudio.leskov.musix` |
| Source candidate | 3.5.0 / versionCode 19 |
| Published stable | 3.4.9 / versionCode 17 |
| Architecture | Kotlin · Jetpack Compose · WebView · MediaSession · FCM |

```mermaid
flowchart LR
    A[Android / Compose] --> B[Trusted WebView]
    B --> C[LESKOV website]
    B --> D[Native media bridge]
    D --> E[Android MediaSession]
    C --> F[Firebase Cloud Messaging]
    F --> G[Android notifications]
    G --> A
```

## Developer setup

### Prerequisites

- JDK 21
- Android SDK platform 36 and build tools 36.0.0
- Gradle 9.3.1
- Python 3, Node.js and PHP CLI

The wrapper JAR is not present in this source distribution; use installed Gradle or generate the wrapper with a trusted Gradle installation.

### Validation and debug build

```bash
python3 -m pip install PyYAML playwright
python3 -m playwright install chromium
python3 tools/validate_source.py
node tools/test_player_bridge.js
node tools/test_app_shell.js
node tools/test_logout.js
python3 tools/test_mobile_backend.py
python3 tools/test_verify_release.py
python3 tools/test_security_release.py
python3 tools/test_dialog_layout.py
python3 tools/test_final_ui.py
gradle --no-daemon :app:assembleDebug :app:testDebugUnitTest :app:lintDebug
```

Debug builds can run without Firebase configuration; push delivery will be unavailable. Full FCM requires a real `app/google-services.json` registered for this package and the existing server integration. See [backend contract](docs/BACKEND_FCM_CONTRACT.md). Do not commit credentials.

## Maintainer release workflow

<details>
<summary>Signing configuration, candidate build and release gates</summary>

Use the existing app-signing key for direct APK distribution. Changing the key can prevent existing users from updating. Do not generate a new key merely to get around Play Protect. For Google Play, follow the Play App Signing / upload key requirements separately.

In GitHub repository **Settings → Secrets and variables → Actions**, configure these **Secrets**:

- `FIREBASE_ANDROID_CONFIG_BASE64`: real Firebase Android configuration (base64).
- `SIGNING_KEYSTORE_BASE64`: existing release keystore (base64).
- `STORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`: existing signing credentials.

Configure the **Variable** `RELEASE_CERT_SHA256` with the independently known SHA-256 fingerprint of the existing app-signing certificate. Obtain it from a trusted original release or key, not from the candidate you are trying to verify. No secret values belong in the README, commits, logs or chat.

Protect `main`, review workflow changes, require passing CI before merges and restrict write access before running signing jobs. Run signing only from trusted, reviewed source; never expose signing secrets to untrusted pull requests. Keep an encrypted offline backup of the existing key.

The signed workflow is manual and does not publish automatically. To build a candidate, run **Actions → LESKOV Android — signed release candidate → Run workflow → main**. Download `LESKOV-3.5.0-signed-candidate` after all steps succeed. It contains a signed APK, AAB, APK and AAB signature reports, package metadata, OSV audit evidence, SHA256SUMS and source commit. Verify locally:

```bash
sha256sum -c SHA256SUMS.txt
apksigner verify --verbose --print-certs LESKOV-3.5.0.apk
```

The candidate must have its own checksum, signing verification, OSV and security test evidence; do not reuse the published 3.4.9 APK's verification results.

Do not distribute until [the release acceptance checklist](docs/RELEASE_CHECKLIST_RU.md) passes. If Play Protect blocks a legitimate APK after review, use the [official appeal procedure](https://support.google.com/googleplay/android-developer/contact/protectappeals). Do not instruct users to disable protection. Publish the reviewed APK and its checksum/report to GitHub Releases and the LESKOV admin installation page only after approval of the release by the maintainer.

### Release gates

| Gate | Evidence |
|---|---|
| Source / CI | Review, unit tests, lint, browser regressions |
| Dependencies | OSV report for resolved runtime Maven modules |
| Identity | APK and AAB signing certificates, known trusted fingerprint |
| Integrity | SHA-256 of final artifacts, source commit |
| Device acceptance | Upgrade without data loss, messaging, media and notifications |
| Distribution | Exact APK VirusTotal report, Play Protect enabled, maintainer approval |

</details>

## Security and privacy

### Data and permissions

The Android client uses HTTPS and first-party web messaging. Camera and microphone support calls and recording; notifications support messages and calls; media service supports playback controls.

### Release review

The backend and third-party dependencies are also part of the security review. On release builds, the OSV check sends only public Maven coordinates and versions; it stops signing on known matches or an incomplete check. The separate audit artifact records its result. It does not cover every library, build plugin, native binary or website script.

For a Firebase HTTP 400, follow [the diagnostics guide](docs/ANDROID_3_4_4_RU.md) rather than changing the package or signing key. VirusTotal reports must match the exact SHA-256 of the APK being distributed. A signature proves integrity and signing identity, not that the software is malware-free.

### Report an issue privately

Email [info@lesv.online](mailto:info@lesv.online) without including account credentials or private messages. See the [security reporting policy](SECURITY.md) for what to include and what to redact.

[Privacy policy](https://lesv.online/privacy_policy.php) · [Terms](https://lesv.online/terms.php).

## Documentation

### Release notes

- [3.4.9: acceptance notes and changes (RU)](docs/ANDROID_3_4_9_RU.md)
- [3.4.8: acceptance notes and changes (RU)](docs/ANDROID_3_4_8_RU.md)
- [3.4.7: acceptance notes (RU)](docs/ANDROID_3_4_7_RU.md)
- [3.4.4: security, Firebase and release notes (RU)](docs/ANDROID_3_4_4_RU.md)
- [3.4.3: fixes (RU)](docs/ANDROID_3_4_3_RU.md)

### Maintainer references

- [Release acceptance test plan (RU)](docs/RELEASE_CHECKLIST_RU.md)
- [Backend FCM contract](docs/BACKEND_FCM_CONTRACT.md)

---

<p align="center">
  <strong><a href="https://lesv.online/">L E S K O V</a></strong> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Support</a> &nbsp;·&nbsp;
  <a href="#leskov-for-android">Back to top ↑</a>
</p>
