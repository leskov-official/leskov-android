# Media: browser → Media3

Historical documentation · English · [Русский](MEDIA3_HANDOFF_RU.md) · [Eesti](MEDIA3_HANDOFF_ET.md)

Before the changes, `LeskovMediaService` displayed a notification but did not own the actual audio engine. Now `LeskovNativeAudioService` contains `ExoPlayer` / `MediaSession`, and `LeskovAudioHandoff` reads the **playing HTMLAudioElement** before navigation and passes the URL, position, and metadata to the native player. WebView stops to avoid competing for AudioFocus. The mini player appears above navigation. A new web track stops the old native playback.

Limitations:

- Handoff is allowed only for direct URLs `https://lesv.online/...`. `blob:`, media source, video/WebRTC, and other hosts are not captured.
- CDN redirects and Premium/DRM are not integrated and **must not** be bypassed. In the client at this stage, the access token is taken from the existing session; before production launch, redirects/auth must be tested and, if necessary, a server media endpoint with a short-lived signed URL must be built.
- Successful preparation of ExoPlayer has **not yet been verified on a device**. If loading the audio stream is not permitted, playback may fail; logging and server-side improvements are required.
- Do not attempt to use web `mediaSession` and a native Media3 event on the same stream at the same time.
