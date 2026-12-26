# LESKOV — pre-release acceptance test plan

English · [Русский](RELEASE_CHECKLIST_RU.md) · [Eesti](RELEASE_CHECKLIST_ET.md) · [3.5.0 release review](ANDROID_3_5_0_EN.md) · [Overview](../README.md)

For each scenario, record the date, device model, Android version, logs and PASS/FAIL/BLOCKED. Compilation alone does not count as a PASS.

## Playback

- [ ] Select a public track on the home page; Play starts **audible** playback without immediately pausing.
- [ ] After 60 seconds, audio continues playing and progress advances.
- [ ] Navigate Home → Feed → Search → Profile → Back. The track does not restart from the beginning.
- [ ] Minimize the app and lock the screen for 2 minutes. The MediaSession notification shows the correct track and working Play/Pause controls.
- [ ] Disconnect headphones: playback stops without unwanted automatic loading.
- [ ] A new track on the website stops the previous stream; two streams do not play simultaneously.
- [ ] Premium mode, playlists and private URLs do not bypass server authorization and operate only with the required permissions.

## Authentication and navigation

- [ ] A guest can open Home, Search and More but cannot like, post or send messages.
- [ ] Sign-in and registration open on the first tap and return to the requested section.
- [ ] The profile shows every section to the bottom without the bottom menu clipping content.
- [ ] RU / ET / EN selection remains synchronized with the website and Android panel and persists after restarting.
- [ ] Sign-in, sign-out and signing in again do not break cookies or the current session.
- [ ] Terms, privacy policy and support at `info@lesv.online` work.

## Push notifications and calls

- [ ] The app initializes Firebase with the real project; `FirebaseApp initialization unsuccessful` does not occur.
- [ ] After signing in, the FCM token is registered in `mobile_push_devices` through `mobile_push.php`, without the client sending a `user_id`.
- [ ] Incoming messages and comments arrive while the app is open, in the background and after a normal Activity closure.
- [ ] On sign-out, the FCM token is unregistered. A new user on the same device does not receive another user's notifications.
- [ ] An incoming call shows the ringing state; accepting or declining occurs through the server-side `call_id`, rather than merely opening a screen.
- [ ] Call between two accounts: audio, video, muting the microphone, ending and calling again.
- [ ] The push icon is legible in light and dark themes, and notification permission is available on Android 13+.

## Quality, security and release

- [ ] Gradle `testDebugUnitTest`, `lintDebug`, `assembleDebug` and the release bundle complete without errors.
- [ ] No recurring `FATAL EXCEPTION`, `E/AudioManager`, `E/ExoPlayer` or `FirebaseApp initialization unsuccessful` during the scenarios above.
- [ ] The WebView blocks external schemes; HTTPS policy and the scoped bridge work.
- [ ] `versionCode` is unique and the Android target API meets Play requirements.
- [ ] Direct APK distribution uses the existing app-signing key; the key is not in the ZIP or published in the repository. For Google Play, check the upload key separately.
- [ ] Google Play: Data Safety, UGC/reporting/blocking, account deletion, payments and policies/contact details match the product.

## Conversations and keyboard

- [ ] A long conversation list scrolls to the final item; friend search shows every match.
- [ ] An empty list or missing conversation partner does not display an empty conversation instead of the list.
- [ ] Opening conversations, returning to Conversations, system Back, entry from push and the bottom menu all work.
- [ ] At widths of 320–412 dp and with the keyboard open, the input field and send control are accessible; long conversation history scrolls independently.
- [ ] Check light/dark/winter themes, rotation, attachments, voice messages, secret chat and calls.

## Inherited security and regression checks

- [ ] Check single and multiple attachments in conversations and posts from the system file manager, gallery and cloud provider; cancellation and selecting again work.
- [ ] Without an explicit read grant, for a URI from the app's own provider, or after navigating to another page, the result must not be delivered to WebView; valid attachments are not lost.
- [ ] When transferring to another device, the local session and tokens are not restored; sign-in is performed again.
- [ ] Confirm receipt of an FCM token and push delivery on a physical device; investigate Firebase Installations HTTP 400 (see ANDROID_3_4_4_RU.md).
- [ ] Obtain an OSV report for resolved runtime dependencies without errors or advisory matches; check build plugins, the website, native libraries and other components outside OSV coverage separately.
- [ ] The AAB signer's SHA-256 matches the trusted certificate; the APK updates over the previous stable release with the same key and a higher version.
- [ ] Main is protected, the release workflow is reviewed and the private key and password have a protected backup.
- [ ] The new APK has its own VirusTotal report and behavioral analysis; reports for other APKs are not reused.

## Additional 3.5.0 checks

See [recorded 3.5.0 results](ANDROID_3_5_0_EN.md). On 26 December 2026, the owner confirmed successful notification registration, actual notification receipt and working video calls on a physical Android device. This is basic acceptance as reported by the owner; the separate extended checkboxes below remain unchecked until each scenario is verified.

- [ ] More → Support: RU / ET / EN, with and without a mail app; the recipient and copied address are `info@lesv.online`. Sending an email is not required.
- [ ] On the live website, the CSRF response for push registration/unregistration contains the numeric `user_id` of the current account; the client does not send a claimed `user_id` to the server. Check normal sign-in/sign-out, rapid switching between two test accounts and delayed registration/unregistration responses; the new account must not receive old notifications.
- [ ] Confirm actual push delivery with the live Firebase project (app open, background, Activity closed, locked screen), including call cancellation. Investigate Firebase Installations errors and compatibility with the actual server data format separately, including the recipient ID in messages; notifications for the previous account must not appear after a session change.
- [ ] On a physical device, check normal audio and video calls, previously granted permissions, partial denial, cancellation and another attempt, navigation to another page during a system request and Activity restoration. An old request must not receive the new request's result or activate after leaving the page.

## Mandatory APK acceptance

- [ ] The `signed release candidate` finishes successfully, the certificate matches the trusted original and versionCode increases monotonically.
- [ ] Verify SHA256SUMS; the website and GitHub APK files match byte for byte.
- [ ] Review the merged manifest, dependencies, network behavior and the particular APK; record the security report.
- [ ] Google Play Protect does not block the verified release on test devices; if incorrectly blocked, obtain the appeal resolution. Protection was not disabled.
- [ ] After acceptance, publish the release manually and fill in the version and report on the admin installation page.
