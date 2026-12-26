# LESKOV Android 3.4.8 — candidate (versionCode 16)

[Русский](ANDROID_3_4_8_RU.md) · English · [Eesti](ANDROID_3_4_8_ET.md)

Install the server patches for attachments and video pause separately. Verify SHA-256 of the source files before applying them. Android uses the site's original design with separate layout constraints; it does not change the app ID, signing keys or permissions.

## Smartphone acceptance

- Update over 3.4.7 without losing the session, with the same signing key.
- Long chat: scrolling within the conversation history with the keyboard open and closed; screen rotation, light and dark themes, winter mode.
- Long attachment names and the removal cross fit; select a file and 1/2/10 photos; remove the file independently of the photos and vice versa; select the same photo again. No false 0% progress bars during sending, and the error remains visible. Verify actual receipt by the other participant and retry after a network error.
- Photos open the system Photo Picker when available; a document-picker fallback is possible on older devices. Check URI permissions, cancellation and leaving the page.
- Notifications: ordinary, private, media and lock screen; the icon is monochrome according to Android system rules, the large logo is the original, and the sender avatar is shown when available.
- Winter and holiday buttons are lower on Home; the winter button is lower on other pages and does not overlap elements; the video pause icon is dark on the gradient button in the dark theme, while the light theme is unchanged.
- CI, signed candidate, APK/AAB SHA-256 and certificates, OSV, VirusTotal specifically for the new APK, Play Protect. Do not publish without confirmation.
