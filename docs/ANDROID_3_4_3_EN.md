# LESKOV Android 3.4.3 — release candidate

[Русский](ANDROID_3_4_3_RU.md) · English · [Eesti](ANDROID_3_4_3_ET.md)

Original version from the archive: Gradle 3.4.2 / versionCode 10, README 3.4.1. The new number chosen is 3.4.3 / 11. The app ID is retained. Before release, confirm that code 11 is greater than all previously published codes; otherwise, update Gradle, workflow, release checks and documentation consistently.

## Chats

In `messages.php` the site provides `data-active-user`, the chat list, separate friend results, `messageThread` and `messageComposer`. The previous adaptation assigned all available height only to the chat list, even though search can display a separate list of friends; winter CSS sets conflicting geometry. The new style constrains the page to the WebView, scrolls the entire sidebar and does not force hidden search results to display. The conversation is identified by the presence of the thread/composer and the selected user. On a constrained screen, it remains possible to scroll the main panel to the input field; the history height does not fall below 96 CSS px. The Compose bottom bar accounts for IME and system insets. PHP authentication, message privacy and the call protocol are unchanged.

## Security and Play Protect

The screenshot shows a malicious/counterfeit app block, not just the standard Chrome warning about downloading an APK. The exact cause is unknown without the APK itself, Google's report and verification of build provenance. Disable publication of the old APK in the admin panel. Do not disable Play Protect or change the package ID/certificate to bypass the block.

Source code and standard CI are not equivalent to verification of a specific APK. Verify the APK against the commit, certificate, versions, dependencies, merged AndroidManifest, permissions and site behaviour. Conduct antivirus/dynamic analysis and file an appeal with Google if a false result is confirmed: https://support.google.com/googleplay/android-developer/contact/protectappeals. If a threat is found, fix it, repeat the audit and do not publish until resolved.

The GitHub build now has a separate manual workflow for a signed candidate. GitHub does not provide guaranteed antivirus scanning of the APK. A certificate and SHA-256 are not an antivirus report. See the README for instructions about secrets. If previous versions were signed with a debug key, updating to a correctly signed release APK may be incompatible; do not promise an in-place update from such a version without checking the key. Do not provide private keys to third parties.

## After building

1. Check GitHub Actions logs, tests, lint, signature, SHA-256 and source commit.
2. Perform the acceptance plan on physical Android devices (including Samsung if available), with normal navigation and keyboard use, without disabling protections.
3. Record the actual security verification results with the date and report link. If no report exists, do not mark the APK as verified.
4. Only after passing verification, create a GitHub Release with tag v3.4.3, attach the APK and SHA256SUMS; upload exactly the same APK to the site, version 3.4.3, compare the automatically computed SHA-256 and then enable publication.

## Scope of this patch

The archive does not include an actual APK, signing key, Firebase configuration or active site session. Local Python/Node/PHP and Chromium checks verify source code and isolated scenarios. A full Gradle build, Android lint, verification of the actual signed APK, FCM, Play Protect and a physical device require execution in the owner's environment. Remote GitHub is not modified automatically.
