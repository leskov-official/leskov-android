# LESKOV Android 3.4.6 — further interface refinement

**English** · [Russian](ANDROID_3_4_6_RU.md) · [Estonian](ANDROID_3_4_6_ET.md)

Base: 3.4.5 with CI hotfix. versionCode 14, unchanged applicationId, minSdk 26, targetSdk 36, certificate and permissions. Release candidate, not a finished signed APK.

- Regular conversations: shortened description (one line, full description on the profile), compact avatar, badges, actions and input field. Almost the entire WebView width belongs to the conversation. The list and conversation have their own scrolling areas. The garland is placed above the content, and its height is accounted for when the keyboard reduces the available window space. No changes to server-side chat logic.
- Photos/files: system ACTION_OPEN_DOCUMENT with MIME filtering and multiple selection only for the corresponding field. Intent.data and ClipData are processed; the checks for HTTPS origin, document generation, URI ownership and explicit read grant remain in place. No additional permissions. Added a selected photo counter and selection cancellation; actual sending remains in the site's standard form. Cancellation of selection is not considered sending. An unsafe or empty selection result is reported explicitly.
- Logout: a single AlertDialog retains the original text and dimensions; an indicator replaces the confirm button until the server returns a result. The server POST and 401 check are unchanged.
- Guest: Home, Search, More. More contains no account or notification settings. After sign-in, all six tabs and both items return. Tab indices are unchanged.
- Premium: the backdrop covers the WebView, the dialog is limited by the screen height but short content is not artificially stretched; there is a single scrolling area. The audio element is not recreated.

## Acceptance

1. CI must complete without errors; then run the signed release candidate separately from main. Check the SHA-256 of the APK/AAB, package, versionCode 14 and OSV report; compare the certificate with 3.4.5. Check the new APK with VirusTotal and Play Protect. Do not reuse reports from previous APKs.
2. Install the signed 3.4.6 over 3.4.5 without uninstalling the app. Test sign-in and logout (confirm, cancel, loss of network), absence of a second window, restoration of the three-tab guest panel, and restoration of all six tabs after sign-in. Test RU/ET/EN and both themes.
3. Test the conversation list and messages with a long name, bio, badges, 50+ messages, a new message and keyboard. Test winter mode enabled/disabled, scrolling, buttons and absence of overlapping elements.
4. Select one photo, four photos, cancel, remove selected items, send and verify delivery on a second account. Separately select PDF and permitted audio/video files. If a URI is denied or a network error occurs, the user must see the reason; selection must not be considered successful sending. Test secret chats, voice messages, circular video messages, calls and FCM.
5. Premium: 0/1/4/20 tracks, scrolling to the end, closing, switching tabs and background playback. Test on a real Samsung device and another Android device.

Local tests use Chromium and a synthetic DOM, including CSS from the supplied site archive. They do not confirm actual attachment delivery or the operation of the Android Documents UI. Kotlin/Compose tests must be run in GitHub Actions (the patch preparation environment does not have the Android SDK).
