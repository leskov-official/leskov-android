# LESKOV Android 3.4.9 — historical acceptance plan

[Русский](ANDROID_3_4_9_RU.md) · English · [Eesti](ANDROID_3_4_9_ET.md)

> [!NOTE]
> The pre-release candidate verification plan is preserved below. LESKOV Android 3.4.9 was previously published as a stable release; before removing the public release listing, uploaded files and old public tag, the owner preserved the original annotated tag, repository Git refs, signed APK/AAB, remaining release files and release metadata in a private archive. The [historical 3.4.9 source code commit](https://github.com/leskov-official/leskov-android/commit/100b41888bff32cbce3b3c5f0aa1eabd58123bd8) is recorded; the public download of the old signed APK and the link to the former tag are no longer available. The list of acceptance scenarios defines the necessary checks but does not itself confirm that they were performed on physical devices.

Base: 3.4.8, versionCode 16. New versionCode 17 (make sure it has not been used in a published APK). Package ID, certificate, Firebase, permissions and server APIs are unchanged.

## Changes

- WebView CSS is tied to the common `data-leskov-native`, not to a particular page or authentication state. The winter button is offset 12 CSS px from the bottom edge of the WebView; when the holiday mode button is visible, the offset is 76 px to prevent overlap. The holiday button has a 12 px offset. The standard rules for hiding these buttons in fullscreen modes and when modal windows are open are retained. The Compose bottom bar is outside the WebView.
- The server patch `LESV_VIDEO_PAUSE_3_4_9` changes only the common CSS and its minified version. The pause icon of regular, embedded, circular and catalogue video players receives a dark stroke in dark and system dark themes. The light theme, Play, sound and fullscreen button are unaffected. WebView includes the same CSS as protection against old cached styles.
- `leskov_application_icon.png` is the original `leskov-icon.png`, without re-encoding. `android:icon` and `android:roundIcon` continue to reference it. A single 24dp vector mark is used for FCM, push and the system player; the colour image remains separate from the small icon. Android determines the mask, system colour and placement. Sender avatars and track artwork are retained.
- README: updated header, architecture, features, links, version, release process and security. No claim is made about a licence that is absent from the repository.

## On-device acceptance

1. Apply the server patch after taking a fresh backup, verify SHA-256 and open the site with the updated styles.
2. CI: `assembleDebug`, `testDebugUnitTest`, `lintDebug`, browser checks. After merging into main: signed release candidate, APK/AAB, SHA-256, the previous release certificate, OSV, VirusTotal and Play Protect. Do not publish before acceptance.
3. Check an update from 3.4.8 without uninstalling the app and a separate clean installation. Check the original icon in the installer after the update and in the launcher; system masks and caches may differ.
4. Guest and user: Home, Feed, Search, Chats, Profile, Notification Centre, settings and public profiles. Check the winter mode button in collapsed/expanded states and with the holiday button, scrolling, keyboard, rotation and modal windows; the bottom bar and controls must not overlap.
5. Play videos on the home page, in the biography, feed, profile, search, interesting content, gallery and messages. Check centre/bottom controls, both themes and the system theme, pause, Play and fullscreen mode. System and third-party video players are not controlled by the site CSS.
6. Push: ordinary messages, secret chats, incoming calls and system notifications with the app open, in the background and closed. Check the small monogram, avatar and text according to privacy settings, and navigation to the chat. Media: artwork, buttons, progress, lock screen and minimised app. Check Samsung One UI and at least one other Android skin/version.
7. Regression: multiple photos, removal of selected attachments, long names, chat scrolling and switching from a light theme to the guest dark theme on logout.

Passing static and browser tests is not equivalent to actual verification on a phone. Do not declare the candidate stable before the listed stages are complete.
