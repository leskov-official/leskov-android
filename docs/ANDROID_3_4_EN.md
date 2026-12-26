# LESKOV Android 3.4.0

Historical documentation · English · [Русский](ANDROID_3_4_RU.md) · [Eesti](ANDROID_3_4_ET.md)

## Scaling and interface

- Removed automatic shrinking of the desktop page in WebView. The viewport uses the device width, an initial scale of 1, and retains pinch-to-zoom.
- Web text size takes Android's system fontScale into account in the range of 75–200% and updates when the configuration changes.
- Unified app CSS: responsive containers, wrapping of long titles, accessible focus, input fields at least 48 CSS px, player buttons at least 44 CSS px, and modal windows limited to screen height. No zoom/transform of the root page and no replacement of the site's engine.
- The theme uses consistent corner radii and more readable body text and labels. Navigation adapts its width to the system font, scrolls the selected item into view, and limits its width on tablets.
- The More menu scrolls and includes a branded version card, separate icon areas, and an animated press response. The error screen has a width limit, the sign-in/retry buttons grow in height, and document links share the available width.
- Form fields are protected by the IME inset, and navigation is hidden while the keyboard is open. System icons are light on the dark interface.
- Web animations respect prefers-reduced-motion. The error screen no longer pulses continuously. Screen transitions and feedback for navigation and button presses are retained.
- Guest reactions are no longer blocked by an Android injection: authorization is handled by the site itself.

## Site Premium player

`leskov-player-bridge.js` uses `window.__leskovPlayerManager.active`, `instances`, the separate header Premium engine (`__leskovHeaderPlayerAudio`, `[data-header-player]`), `leskov:player:*` events, and the player's actual `media`. It supports audio outside the DOM and players added after the page loads. Where WebView supports it, the script is installed before page scripts; otherwise, it is installed at commit/finish.

The title, artist, artwork, position, duration, and ability to change tracks are passed to Android. For the separate panel in the header, metadata and the queue are read from its current state, while the site's buttons retain their own pause and playback mode logic. Information about the selected track is retained when paused. Android commands are directed to the same player instance via play/pause/seek/next/prev; the first arbitrary audio element on the page is no longer used for control.

Ringtone, notification sound, WebRTC srcObject, video, and unrelated sources are not treated as music. Blob audio is controlled within WebView but is not passed to Media3.

When navigating between documents or leaving the app, Media3 receives the current HTTPS track and position. If the site has already supplied a valid playlist of up to 100 tracks and its current entry matches the URL that is actually playing, the queue and sequential/shuffle/repeat mode are passed as well. The lesv.online HTTPS source is validated, web session cookies are used, and the server continues to check access to each stream. If the queue is incompatible, only the current track is passed. Track changes in Media3 update the information available to the web page. A handoff timeout prevents stalled JS from blocking navigation.

The site's player remains on screen. After playback is passed to Media3, the current track can be controlled through the site player and the system media buttons. Site elements that appear with a delay receive the current state. Queue/mode changes made on the site after the handoff are not automatically transferred to Media3: starting new playback on the site returns control to WebView.

## Verification

- `python3 tools/validate_source.py`: 61 PASS.
- `node tools/test_audio_snapshot.js`: audio handoff rules.
- `NativeAudioQueueTest`: 4 Robolectric tests covering queue order, metadata, unsuitable sources, artwork, and size limits.
- `node tools/test_player_bridge.js`: 69 checks covering Premium, detached audio, metadata, pause, seeking, queues, source restrictions, and exclusion of calls.
- Chromium + Playwright: index.php, discover.php, auth.php, terms.php, privacy_policy.php, profile.php, feed.php, messages.php at widths of 320, 360, 412, 768, and 1024 CSS px. No horizontal overflow was detected in the tested containers across 40 variants. Restricted routes were checked as a guest with server redirects.
- The site's real public `scripts/player.min.js` and `scripts/site.min.js`, downloaded on 05.11.2026, were checked in Chromium using locally generated WAV files: play, pause, resume, seek, next, queue, and detached media. Both the main class and the separate Premium player in the header were checked. This verifies player engine compatibility, not Premium authorization.

Repeat the browser checks (Playwright is installed outside the project):

```bash
npm install --prefix /tmp/leskov-browser-check playwright --no-audit --no-fund
NODE_PATH=/tmp/leskov-browser-check/node_modules node tools/check_mobile_layout.cjs
NODE_PATH=/tmp/leskov-browser-check/node_modules node tools/check_premium_player.cjs
```

The Chromium path can be set using LESKOV_BROWSER. Reports and scaling screenshots are saved in `build/reports/mobile-layout/`. The browser test uses the current version of the site and may detect incompatibility when the site is updated.

GitHub Actions runs the debug APK build, Robolectric, lint, and both offline audio tests. The local environment does not contain Java/Android SDK.

## On-device acceptance testing

Signing in to a real Premium account and testing on Android are required: an authorized stream, closing/opening the player, shuffle/repeat, next track after locking the device, headset controls, navigation between pages, network recovery, and session expiry. Native screens also need to be tested at a font scale of 200%, with TalkBack, gesture navigation, landscape orientation, and the keyboard. These scenarios are not replaced by the browser test environment; no store publication was performed.
