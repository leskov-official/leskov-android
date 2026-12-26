# LESKOV music engine: state at the time and recommended approach

[English](AUDIO_ARCHITECTURE_EN.md) · [Russian](AUDIO_ARCHITECTURE.md) · [Estonian](AUDIO_ARCHITECTURE_ET.md)

> [!NOTE]
> Historical architecture analysis and technical plan. The findings and remaining work describe the source code examined at the time, not the current release.

## What was established from the code

The website used `scripts/player.js` with `window.__leskovPlayerManager`, the active player `active`, the method `pauseAll(except)` and HTMLMediaElement. The Android project included `LeskovMediaService` with a notification and a CPU wake lock, but it **did not decode audio or own the stream**. The stream played in Chromium WebView. This distinction is essential: `FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK` and WakeLock alone do not make a player resilient to navigation and process termination.

In the previous code, the Android bridge sent a paused state for a track that was not yet ready to be decoded. Notification buttons could also act on the first `audio` element rather than the current player. These mechanisms were fixed. The unsafe `addJavascriptInterface` was replaced with an origin-validated listener (AndroidX WebView).

## What was still missing

**There was no autonomous Media3 ExoPlayer/MediaSessionService receiving the correct server media URL.** Without it, a full load of another PHP document destroys the playing DOM element; uninterrupted audio between tabs could not yet be guaranteed.

## Architecture for production

1. Agree with the PHP developer on a legitimate authenticated endpoint for providing the stream/track, Premium access rights, link TTL, Content-Type, Range requests and protection against unauthorized access. Do not bypass Premium restrictions.
2. Make **Media3 `MediaSessionService`** the sole owner of the actual audio stream (ExoPlayer), queue, position, volume and audio focus.
3. Connect the web UI and native player with a bidirectional **origin-scoped protocol**: source ID, track ID, play/pause/seek, metadata, queue, state, error. WebView must no longer play the same track in parallel.
4. Enable MediaStyle notification, lockscreen controls, Bluetooth/headset buttons, audio becoming noisy handling and the correct foreground-service permissions. Comply with restrictions in newer Android APIs when starting from the background.
5. Tests: 1 minute of playback, navigation across 6 tabs, screen off, foreground/background, incoming call, headphones, network switching, absence of duplicate audio and Premium substitution.

Until these integrations were in place, **full background music functionality could not be considered fixed**. This document is a technical plan, not a claim that the feature is ready.
