# LESKOV Android release archive

Historical records and retained fixes, preserved separately from the active [LESKOV Android 3.5.0 guide](../README.md). Earlier source history and historical verification records remain preserved. [GitHub Releases](https://github.com/leskov-official/leskov-android/releases) lists the current public release. Do not use an older binary's checksum or verification report for the current APK.

## Unpublished 3.4.10 candidate

> [!NOTE]
> The previously tested, unpublished 3.4.10 candidate used a different binary and had a separate unresolved sandbox IDS finding. Its results are not transferred to 3.5.0. The separate 3.5.0 report records no IDS match for the 3.5.0 APK; it does not establish the cause of the earlier alert.

Historical records: [signed build #10](https://github.com/leskov-official/leskov-android/actions/runs/51991846942) · [VirusTotal report for its exact APK](https://www.virustotal.com/gui/file/e75c32718707e6a9e2fc23d17c24a02efbfc27aa470e1660528067eec684a029) · network diagnostic run #7 (ID `52005501974`, unsuccessful/incomplete). The diagnostic observations did not resolve the earlier IDS finding and are not an antivirus verdict. The diagnostic workflow was pinned to that historical candidate; it is not evidence for the current release. The maintainer privately archived metadata and available logs for unsuccessful and cancelled Actions runs before removing those records from the public Actions list. Their absence from that list does not mean all past runs succeeded.

## What's new in 3.4.9

- One native-only winter control position for all pages, guest and signed-in modes; the holiday control gets a separate non-overlapping slot when visible.
- Shared dark Pause ink for the site's regular video players, video circles and Search/Discover catalog player; also covers system theme when it is dark. Requires the matching 3.4.9 server CSS patch for browsers.
- Density-independent LESKOV monogram for media, push and Firebase default notification icons. SystemUI chooses tint and size. The original owner-supplied festive logo is retained byte-for-byte as the app and round icon.
- Existing attachment, messaging, logout, signing and security rules are retained.

See the [3.4.9 acceptance notes](ANDROID_3_4_9_RU.md). Its native support menu may still display the former address; use [info@lesv.online](mailto:info@lesv.online) directly for support. Security results are specific to the exact binary; see the archived verification section below. Android and OEM launchers may mask the app icon or use cached icons temporarily; the status bar is monochrome by design.

<details>
<summary>Earlier releases and retained fixes</summary>

### 3.4.8

- Independent thread scrolling, attachment width constraints, Android photo picker and attachment reset. See [3.4.8 acceptance](ANDROID_3_4_8_RU.md).

### 3.4.7

- Website-native messenger layout, direct message routing, sender previews, registered-device notification center, and multi-photo handling. Requires the matching backend patch. See [3.4.7 acceptance](ANDROID_3_4_7_RU.md).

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

## Historical release verification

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
> Compare the historical 3.4.9 APK against its own SHA-256: `6733f8ecb668755467b7f2918f32cadff765e351ec8328a45863836ff67483f8`. These results apply to the exact binary, not to subsequent rebuilds. They do not prove the absence of all vulnerabilities or malicious behavior. Certificate verification and device acceptance remain mandatory release gates.

[Historical source commit for 3.4.9](https://github.com/leskov-official/leskov-android/commit/100b41888bff32cbce3b3c5f0aa1eabd58123bd8)

The maintainer privately archived the original annotated tag, repository refs, signed APK/AAB, all uploaded release assets, checksums and release metadata before removing the public release listing, uploaded files and old public tag. The historical signed files and tag are no longer public downloads or references. The immutable source commit remains recorded above. The retained hash and report identify the original binary, not an APK rebuilt from that source today.

## Historical documentation

- [3.4.9: acceptance notes and changes (RU)](ANDROID_3_4_9_RU.md)
- [3.4.8: acceptance notes and changes (RU)](ANDROID_3_4_8_RU.md)
- [3.4.7: acceptance notes (RU)](ANDROID_3_4_7_RU.md)
- [3.4.4: security, Firebase and release notes (RU)](ANDROID_3_4_4_RU.md)
- [3.4.3: fixes (RU)](ANDROID_3_4_3_RU.md)

---

[Current release 3.5.0](../README.md) · [Security policy](../SECURITY.md)
