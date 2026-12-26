# LESKOV Android 3.4.5 — interface and session termination fixes

**English** · [Russian](ANDROID_3_4_5_RU.md) · [Estonian](ANDROID_3_4_5_ET.md)

Release candidate. Base: 3.4.4 (versionCode 12); new versionCode 13. Application ID, SDK, Firebase, permissions, backup policy and signing parameters are unchanged.

## Fixes

- Logout from the menu: the server version of auth.php from the supplied archive accepts POST with action=logout and CSRF. The previous GET request does not terminate the server session. The client first revokes the FCM token using the standard procedure, sends a POST request and checks that the session query returns 401 auth_required. Only then does it report successful logout, open auth.php and clear the WebView history after the page loads. On error, it reports that logout has not been confirmed. Repeated clicks and logout during an active call are blocked.
- Conversations: separate areas for the conversation list and messages, space reserved for the winter garland only when it is present, a compact contact card and buttons, wrapping of long names and descriptions, and a separate message scrolling area. The floating player moves above the input area without creating a second audio engine.
- Premium: the panel and dimmed backdrop fill the entire WebView; scrolling takes place inside the dialog rather than in the background. The playlist and buttons remain accessible, and the image is more compact.
- Guest sections, six tabs and menu: the site's light/dark theme palette, outlined Material icons, gradient login button, wrapping of long menu labels and more compact legal links. The existing origin-scoped bridge monitors data-theme; the user's site preference is not changed.
- Source validation, browser regression checks, logout scenario and release identity tests. New ViewModel tests run in CI.

## Phone testing before publication

1. Install the signed 3.4.5 over 3.4.4 without uninstalling the app. Verify the hash and certificate and keep Play Protect enabled. If a warning appears, stop distribution and investigate the cause.
2. Sign in, open “More” and confirm logout. After the success message, open the profile, chats and feed, press the system Back button, then restart the app. Sign-in must be required again. Repeat without a network connection: success must not be reported. Check cancellation of the dialog.
3. Test with the winter theme enabled and disabled, a long conversation list, long messages, secret chats, attachments, voice and video messages; scrolling with the keyboard open, 320–412 dp, portrait and landscape orientations.
4. Premium: open, scroll to the last track, change the track, seek, close and reopen. Check that music continues when switching tabs and with the screen off.
5. Check the guest feed/chats/profile, terms/privacy links, sign-in and registration, light/dark/automatic theme, RU/ET/EN, text accessibility and navigation.
6. Test push with a real Firebase configuration, calls, media, logout and sign-in again. The OSV dependency audit and scanning must be performed again for 3.4.5; the 3.4.4 report does not apply to the new binary.

## Limitations

Local browser tests use DOM fixtures, including CSS from the supplied site archive, rather than live accounts. The full Gradle build, lint, Robolectric, live server and Android device tests were not performed during patch preparation; they must be completed before publication. Complete security, absence of all bugs or Play Protect approval of the new version is not asserted. Applying the patch does not change the server, publish the APK or read the private key.
