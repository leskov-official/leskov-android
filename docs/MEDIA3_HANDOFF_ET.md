# Meedia: brauser → Media3

Ajalooline dokumentatsioon · [English](MEDIA3_HANDOFF_EN.md) · [Русский](MEDIA3_HANDOFF_RU.md) · Eesti

Enne muudatusi kuvas `LeskovMediaService` teavitust, kuid ei hallanud tegelikku helimootorit. Nüüd sisaldab `LeskovNativeAudioService` komponente `ExoPlayer` / `MediaSession` ning `LeskovAudioHandoff` loeb enne navigeerimist **esitamisel olevat HTMLAudioElementi** ja edastab URL-i, taasesituse asukoha ja metaandmed natiivsele pleierile. WebView peatub, et mitte konkureerida AudioFocusi pärast. Minipleier kuvatakse navigeerimispaneeli kohal. Uus veebist esitatav lugu peatab varasema natiivse taasesituse.

Piirangud:

- Heli üleandmine on lubatud vaid otseste URL-ide `https://lesv.online/...` korral. `blob:`, media source, video/WebRTC ja muud hostid ei ole hõlmatud.
- CDN-i ümbersuunamised ning Premium/DRM ei ole integreeritud ja neist **ei tohi** mööda minna. Selle etapi klient kasutab olemasoleva seansi pääsutokenit; enne tootmiskeskkonnas käivitamist tuleb testida redirects/auth ning vajaduse korral luua serveri meedia otspunkt lühikest aega kehtiva allkirjastatud URL-iga.
- ExoPlayeri edukat ettevalmistamist **ei ole veel seadmel kontrollitud**. Kui helivoo laadimine pole lubatud, võib taasesitus ebaõnnestuda; vaja on logimist ja serveripoolseid täiustusi.
- Ära ürita kasutada sama voo korral korraga veebi `mediaSession`-it ja natiivset Media3 sündmust.
