# Application improvements and release verification

[English](APP_POLISH_EN.md) · [Russian](APP_POLISH_RU.md) · [Estonian](APP_POLISH_ET.md)

> [!NOTE]
> Historical development record. The changes, verification results and remaining tasks below describe the environment and state at the time of this work, not the current release.

The changes preserved the existing website and its server-side functions. The native shell was improved in the following areas:

- A page error no longer disappears on a progress=100 or onPageFinished event. Retry opens the original address, including the search query and language, instead of Chromium's internal error page.
- Separate states for unavailable networks, server HTTP errors and untrusted certificates, with texts in RU/ET/EN. TLS checks remain mandatory.
- WebView history is saved in Activity state and restored when the Activity is recreated. This does not preserve the contents of unfinished forms or the audio stream after the operating system terminates the process.
- Bottom navigation labels were increased from 8.8 to 11 sp. On narrow screens the bar scrolls, and each item is at least 64 dp wide. Two lines and system font scaling are supported.
- The error screen scrolls when the available height is insufficient.
- WebView video supports native fullscreen mode, hiding the system bars, exiting via the Back button and releasing the window when the Activity closes.
- UI state collection accounts for the Activity lifecycle. An I/O error when reading settings falls back to default values.
- Untrusted addresses cannot change the route state or retry address. The User-Agent uses the actual build version.
- Regression checks were added for errors, retries and trusted routes. The existing JS test for the audio handoff contract was included in CI.

## Validation

At the time, tools/validate_source.py (60 checks), tools/test_audio_snapshot.js and git diff --check were run locally. A local Android build was unavailable because Gradle and the Android SDK were missing. Write access through the connected GitHub integration was rejected with HTTP 403 Resource not accessible by integration. No pull request was created and the workflow was not run. After uploading the source files, the APK, Robolectric and lint needed to be checked using the android.yml workflow.

## Final release requirements

A successful compilation does not confirm server-side scenarios. Acceptance requires a real Firebase configuration, deployed server-side push integration, verification of delivery to a closed app, two accounts and two devices for calls, playback while the screen is locked and when switching networks, file uploads, App Links verification and a release AAB signed by the owner. These scenarios were not confirmed in that environment. The website was viewed through a connected browser; its full server-side code was not present in the repository.

On a device, the following also needed to be checked: fullscreen video → Back → previous page; narrow screens at 320/360 dp and 200% font scaling; loading error → retry with the query preserved; Activity recreation on a search page; music → navigation → screen lock. Store publication and changes to the production server were outside the scope of this PR.
