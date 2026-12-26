# LESKOV Android 3.4.4 — security and final release preparation

[Русский](ANDROID_3_4_4_RU.md) · English · [Eesti](ANDROID_3_4_4_ET.md)

Version 3.4.4, versionCode 12. Retained: `com.aistudio.leskov.musix`, Android 8.0+, target/compile SDK 36, Gradle 9.3.1, the existing release certificate, GitHub Secrets names and Firebase project. This is a final release candidate, not a claim that verification on devices has been completed. Before building, check that versionCode 12 has not been used in other releases.

## What changed

* WebView: file picking accepts only `content://` from a resolved external provider with an explicit read grant from Android. URIs from the app itself, a shared UID, an unknown provider and another profile (`user@authority`) are rejected. An invalid multi-file set is rejected in its entirety. An old file selection operation cannot deliver a result after a new document load/URL change. No storage permissions have been added and Android protection has not been disabled. The original WebChromeClient filters are used; compatibility with specific galleries and cloud managers must be confirmed on devices. `allowContentAccess` is retained for compatibility with system attachments; the server must check content, sizes and upload permissions. The trust level of the site and its scripts requires a separate review.
* Backup: primary and device-protected storage areas are excluded in both old and new XML; cloud-backup and device-transfer exclude local data. Server data is not deleted. Actual transfer behaviour depends on the OS/manufacturer and is checked separately.
* FCM: verification of the correct Firebase client at build time, reset of stale readiness state on token errors, diagnostic exception category without tokens/passwords in the app's own logs. State publication is restricted to the trusted page.
* CI: updated Node 24 Actions; PR CI does not load the Firebase secret through its standard step; security checks, export of transitive Maven runtime dependencies and OSV have been added. In the event of an advisory match or an incomplete query, the signed build stops; the audit artifact is available separately. AAB verification complements the existing APK verification. There is no automatic publication.
* Chats: the 3.4.3 changes are retained; the list, friend search, conversation and keyboard-reduced viewport scenarios were checked in Chromium. CSS was not rewritten without a confirmed new defect.

## Firebase Installations — HTTP 400

In the VirusTotal report for 3.4.3, a POST request to Firebase Installations for the `leskov-b3863` project returned 400. This is an observation in a sandbox, not evidence of an error on all devices. Without the response body and access to Firebase Console, the exact cause is unknown.

1. Open Firebase Console → Project settings → Your apps → Android. Make sure that `com.aistudio.leskov.musix`, the `leskov-b3863` project and the correct App ID are selected. Add SHA-1/SHA-256 of the **existing** release certificate if they are missing. Do not create another key. The fingerprints can be obtained with `keytool -list -v -keystore ~/.leskov-signing/leskov-release.p12 -alias leskov` (enter the password locally).
2. Check API key restrictions and the availability of the Firebase Installations API in Google Cloud Console. If Android application restriction is enabled, the correct package/SHA-1 must be used; do not disable restrictions unnecessarily or expand the key's permissions to unrelated APIs. See https://firebase.google.com/docs/projects/api-keys and https://firebase.google.com/support/guides/init-options.
3. If the configuration has actually changed or is incorrect, download a fresh `google-services.json` from your project and replace only `FIREBASE_ANDROID_CONFIG_BASE64` via GitHub CLI (specify the path to your local file): `base64 -w 0 /path/to/google-services.json | gh secret set FIREBASE_ANDROID_CONFIG_BASE64 --repo leskov-official/leskov-android`. Do not publish JSON or tokens in chat. Do not change any other Secrets. If the data is correct, no change is needed.
4. After the security review, on an authorised test device with Play Protect enabled, open the app, log in to a test account and allow notifications. In the local log from `adb logcat -d -s LeskovFCM FirebaseInstallations FirebaseMessaging` look only at error categories; remove tokens, personal data and keys before sharing logs. Verify actual message delivery in foreground/background/after normal closing; do not confuse closing an Activity with force-stopping via OS settings.
5. If Play Protect blocks the legitimate app after the audit, do not disable protection, do not change the package ID or key to bypass it and do not publish the APK. Official appeal: https://support.google.com/googleplay/android-developer/contact/protectappeals.

## Release

After CI and PR review, merge changes into main. Run `gh workflow run release.yml --ref main --repo leskov-official/leskov-android` only from verified main. The release must include LESKOV-3.4.4.apk/.aab, signature reports, SHA256SUMS.txt, apk-info.txt, source-commit.txt, release-dependencies.tsv and osv-report.json. OSV covers only known database entries for Maven modules, not the entire codebase or every vulnerability. Dependencies with identified vulnerabilities must be investigated and updated safely, followed by rerunning the checks. Do not remove the check merely to make CI pass.

Compare signature/hash, check the new APK in VirusTotal (including Behavior) and complete RELEASE_CHECKLIST_RU.md. The 0/60 report applies only to 3.4.3; 3.4.4 requires its own report. After approval, manually create GitHub Release v3.4.4 and upload the same verified file to the site's admin panel. Until then, public distribution remains disabled. If the phone has an old debug APK installed, it has a different certificate; an in-place update is not supported without a compatible signature. Do not uninstall the app without assessing the loss of local data.

## Implementation links

- Android: https://developer.android.com/privacy-and-security/risks/content-resolver
- Android: https://developer.android.com/identity/data/autobackup
- OSV: https://google.github.io/osv.dev/post-v1-querybatch/

## Limitations

The patch is based on the source archive and the applied 3.4.3 patch, not direct access to the current GitHub or Firebase Console. Local Python/Node/PHP/Chromium tests do not replace Gradle/Android lint, full APK testing and a site audit. The key, passwords and Firebase configuration are not included in the archive. Do not assign a “safe” status on the basis of a build or signature.
