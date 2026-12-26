# LESKOV Android 3.4.7 / versionCode 15 — release candidate

[Русский](ANDROID_3_4_7_RU.md) · English · [Eesti](ANDROID_3_4_7_ET.md)

- Chats use the site's original responsive layout, without Android-only fixed panels, forced hiding of the list, garland resizing or relocation of the floating player button. Other pages retain the existing app styles.
- New ordinary push messages: direct address of the other participant, name, text and actual avatar when available. Secret conversations are not disclosed. OS privacy settings apply on the lock screen.
- The system media player receives the original colour logo in metadata and a monochrome mark in smallIcon; Android/One UI determine exactly how it is displayed.
- For a registered current account, the “More” menu opens the Notification Centre; otherwise, it retains notification setup. Guest mode is unchanged.
- Android retains all unique URIs from the system picker; restrictions on content URIs, ownership and read grants are not relaxed. A separate site PHP/JS patch is required to generate push notifications and check every photo.

- Upon confirmed logout or session expiry, the bottom bar, menu and system bars revert to the native dark theme; guest messages about the light theme are ignored. If logout fails, the account theme is retained. After login, the current user's theme is applied. Site settings are not overwritten.

- The installer, regular and round application icons use the original 512×512 PNG from the site's `images/icon-512x512.png` without changes to the image. Legacy adaptive layers are no longer assigned in the manifest. Android/One UI may scale, mask or frame the icon and may display the icon of the already installed version during an update. Check a clean installation and an update without deleting a working profile for testing.

## Acceptance

First run CI on the branch, then merge, signed candidate, SHA-256, the previous release certificate, OSV, VirusTotal and Play Protect. On a test account, check both themes, winter mode, chat list and scrolling, keyboard, 1/2/5/10 photos, a large batch/error and retry, a PDF file, secret chats, push with the app open/closed, profiles with and without avatars, guest mode, granting/revoking permission and music in the background. Do not publish before acceptance. The 3.4.6 APK and its verification results do not replace the verification of 3.4.7.
