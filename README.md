<p align="center">
  <a href="https://lesv.online/"><img src="app/src/main/res/drawable-nodpi/leskov_application_icon.png" width="104" alt="LESKOV"></a>
</p>

<h1 align="center">LESKOV for Android</h1>
<p align="center"><strong>Discover tracks, follow artists and keep conversations going on Android.</strong></p>

<p align="center">
  <a href="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml"><img src="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml/badge.svg?branch=main" alt="Android CI"></a>
  <a href="https://developer.android.com/about/versions/oreo"><img src="https://img.shields.io/badge/Android-8.0%2B-3DDC84?logo=android&logoColor=white" alt="Android 8+"></a>
  <a href="https://kotlinlang.org/"><img src="https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?logo=kotlin&logoColor=white" alt="Kotlin and Jetpack Compose"></a>
  <a href="https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0"><img src="https://img.shields.io/badge/release-3.5.0-2863d9" alt="Stable release 3.5.0"></a>
</p>

<p align="center">
  <strong><a href="https://github.com/leskov-official/leskov-android/releases/download/v3.5.0/LESKOV-3.5.0.apk">Download APK · 3.5.0</a></strong> &nbsp;·&nbsp;
  <a href="https://lesv.online/install.php">Installation guide</a> &nbsp;·&nbsp;
  <a href="https://lesv.online/">Open LESKOV</a>
</p>
<p align="center">
  <a href="https://github.com/leskov-official">LESKOV profile</a> &nbsp;·&nbsp;
  <a href="https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0">Release details</a> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Support</a>
</p>

<p align="center"><strong>Documentation language</strong><br>
  English &nbsp;·&nbsp; <a href="docs/README_ET.md">Estonian</a> &nbsp;·&nbsp; <a href="docs/README_RU.md">Russian</a>
</p>

---

**Explore this guide**

[Install](#download-and-install) · [Experience](#experience) · [What's new](#whats-new-in-350) · [Verification results](#release-verification)

[Platform](#platform) · [Developer setup](#developer-setup) · [Security](#security-and-privacy) · [Documentation](#documentation)

## Download and install

### Stable release · 3.5.0

Requires Android 8.0 or later. Download the [signed APK](https://github.com/leskov-official/leskov-android/releases/download/v3.5.0/LESKOV-3.5.0.apk) or visit the [official installation page](https://lesv.online/install.php). The [3.5.0 release](https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0) is the authoritative source for the APK, AAB and release evidence. If installing from the website, compare the downloaded file with the same digest.

1. Download the signed release APK from the official release.
2. Compare its SHA-256 checksum with the release notes and verify the signing certificate.
3. Keep Google Play Protect enabled when installing.

> [!IMPORTANT]
> Use only a verified signed release APK. Debug builds are for testing only. If installation is blocked as harmful, stop and contact the developer. The web app is available as an alternative.

> [!NOTE]
> **Updating an existing installation?** Android normally blocks downgrades. Before uninstalling, check your account access and local data. You can use the [web app](https://lesv.online/) in the meantime.

### APK SHA-256

```text
2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c
```

## Experience

- **Music & media:** website-owned playback with Android MediaSession, track artwork and background controls.
- **Community:** feed, search, profiles and artist content.
- **Conversations:** messages, photos, attachments, voice messages and video calls where available.
- **Notifications:** FCM integration, deep links to conversations, sender avatars when available; OS privacy settings apply.
- **Personalization:** light, dark and seasonal website themes; native guest navigation.

**Available languages:** [English](https://lesv.online/index.php?home_lang_select=en) · [Estonian](https://lesv.online/index.php?home_lang_select=et) · [Russian](https://lesv.online/index.php?home_lang_select=ru) (links open LESKOV in the selected language).

## What's new in 3.5.0

- The native More → Support menu uses the official `info@lesv.online` contact for both the mail composer and clipboard fallback.
- The support subtitle, email subject and clipboard feedback follow the selected Russian, Estonian or English language.
- Native push-token registration is bound to the current account and session generation. Registration and unregistration check the authenticated account returned by the site's CSRF endpoint.
- Camera and microphone permission results are bound to their original trusted WebView document and request. Competing or canceled requests cannot receive another request's result.
- Source regression tests cover account-generation and permission-request handling. Those tests are not physical-device acceptance or proof of the current production server integration.

Detailed release review and device acceptance: [English](docs/ANDROID_3_5_0_EN.md) · [Russian](docs/ANDROID_3_5_0_RU.md) · [Estonian](docs/ANDROID_3_5_0_ET.md). Device acceptance checklist: [English](docs/RELEASE_CHECKLIST_EN.md) · [Russian](docs/RELEASE_CHECKLIST_RU.md) · [Estonian](docs/RELEASE_CHECKLIST_ET.md).

## Release verification

### 3.5.0

Recorded on 26 December 2026 for the exact APK and AAB from [signed build #11](https://github.com/leskov-official/leskov-android/actions/runs/52011002097).

| Check | Recorded result |
|---|---|
| Source | [`71754dd`](https://github.com/leskov-official/leskov-android/commit/71754dd00449d46eaff4e1cf95773268e5b24855) |
| Signed build and tests | Successful; package, version, non-debuggable APK and APK/AAB signing identity verified |
| Runtime dependency audit | OSV: 151 resolved Maven modules; no known advisory matches at build time |
| VirusTotal detection | [0/64 detections for the exact APK](https://www.virustotal.com/gui/file/2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c) |
| VirusTotal Behavior | R2DBox and Zenbox; detections, IDS and Sigma: not found; 9 informational MITRE signatures |
| Full Zenbox report | 9/100, Non Malicious classification; generated 26 Dec 2026, 21:33:18; one dropped file classified non-malicious |
| R2DBox observation | Firebase Installations POST returned HTTP 400; the sandbox observation does not establish its cause or invalidate the maintainer's separate physical-device result |
| Physical Android (maintainer report, 26 Dec 2026) | Device registration for notifications, actual notification delivery and video calls worked in 3.5.0; full scenario matrix, recipient isolation and current live-server audit remain separate checks. See the 3.5.0 review: [English](docs/ANDROID_3_5_0_EN.md) · [Russian](docs/ANDROID_3_5_0_RU.md) · [Estonian](docs/ANDROID_3_5_0_ET.md) |

**Artifact SHA-256**

```text
APK  2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c
AAB  ce2cb29cabb18f566b11b1c5e5a71ebdef077d81d3ac608cfe6b8d2493c217db
```

**App-signing certificate SHA-256 (matches the existing trusted key)**

```text
529ec8e62e4711e31492c320c664b1ea4ad1a77de33bdd9ad69542e7cc4e7938
```

> [!IMPORTANT]
> Security reports are observations tied to the exact binary and analysis conditions, not a guarantee of security. Keep Play Protect enabled. Successful signing, dependency checks and sandbox results are not physical-device acceptance. The maintainer's separate device report confirms the basic notification and video-call flows; it does not establish every device, permission, account or live-server scenario.

## Platform

| Requirement | Details |
|---|---|
| Android | 8.0+ (API 26) |
| Compile / target SDK | 36 |
| Application ID | `com.aistudio.leskov.musix` |
| Version | 3.5.0 / versionCode 19 |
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

Debug builds can run without Firebase configuration; push delivery will be unavailable. Full FCM requires a real `app/google-services.json` registered for this package and the existing server integration. Backend FCM contract: [English](docs/BACKEND_FCM_CONTRACT_EN.md) · [Russian](docs/BACKEND_FCM_CONTRACT.md) · [Estonian](docs/BACKEND_FCM_CONTRACT_ET.md). Do not commit credentials.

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

Every new candidate must have its own checksum, signing verification, OSV and security test evidence; do not reuse verification results from any earlier APK.

Do not distribute until the release acceptance checklist ([English](docs/RELEASE_CHECKLIST_EN.md) · [Russian](docs/RELEASE_CHECKLIST_RU.md) · [Estonian](docs/RELEASE_CHECKLIST_ET.md)) passes. If Play Protect blocks a legitimate APK after review, use the [official appeal procedure](https://support.google.com/googleplay/android-developer/contact/protectappeals). Do not instruct users to disable protection. Publish the reviewed APK and its checksum/report to GitHub Releases and the LESKOV admin installation page only after approval of the release by the maintainer.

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

For a Firebase HTTP 400, follow the backend and Firebase diagnostics guidance ([English](docs/BACKEND_FCM_CONTRACT_EN.md) · [Russian](docs/BACKEND_FCM_CONTRACT.md) · [Estonian](docs/BACKEND_FCM_CONTRACT_ET.md)) rather than changing the package or signing key. VirusTotal reports must match the exact SHA-256 of the APK being distributed. A signature proves integrity and signing identity, not that the software is malware-free.

### Report an issue privately

Email [info@lesv.online](mailto:info@lesv.online) without including account credentials or private messages. See the [security reporting policy](SECURITY.md) for what to include and what to redact.

[Privacy policy](https://lesv.online/privacy_policy.php) · [Terms](https://lesv.online/terms.php).

## Documentation

### Current release

- **3.5.0 release review and device acceptance:** [English](docs/ANDROID_3_5_0_EN.md) · [Russian](docs/ANDROID_3_5_0_RU.md) · [Estonian](docs/ANDROID_3_5_0_ET.md)

### Maintainer references

- **Release acceptance test plan:** [English](docs/RELEASE_CHECKLIST_EN.md) · [Russian](docs/RELEASE_CHECKLIST_RU.md) · [Estonian](docs/RELEASE_CHECKLIST_ET.md)
- **Backend FCM contract:** [English](docs/BACKEND_FCM_CONTRACT_EN.md) · [Russian](docs/BACKEND_FCM_CONTRACT.md) · [Estonian](docs/BACKEND_FCM_CONTRACT_ET.md)

- **Security reporting policy:** [English](SECURITY.md) · [Russian](docs/SECURITY_RU.md) · [Estonian](docs/SECURITY_ET.md)
- **Release archive and historical technical documentation:** [English](docs/RELEASE_ARCHIVE.md) · [Russian](docs/RELEASE_ARCHIVE_RU.md) · [Estonian](docs/RELEASE_ARCHIVE_ET.md)

---

<p align="center">
  <strong><a href="https://lesv.online/">L E S K O V</a></strong> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Support</a> &nbsp;·&nbsp;
  <a href="#leskov-for-android">Back to top ↑</a>
</p>
