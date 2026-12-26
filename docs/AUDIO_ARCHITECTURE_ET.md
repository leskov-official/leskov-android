# LESKOVi muusikamootor: tollane seis ja soovitatav lahendus

[English](AUDIO_ARCHITECTURE_EN.md) · [Русский](AUDIO_ARCHITECTURE.md) · [Eesti](AUDIO_ARCHITECTURE_ET.md)

> [!NOTE]
> Ajalooline arhitektuurianalüüs ja tehniline plaan. Järeldused ja lõpetamata ülesanded kirjeldavad tollal uuritud lähtekoodi, mitte praegust väljalaset.

## Mida lähtekoodi põhjal tuvastati

Veebisait kasutas faili `scripts/player.js` koos objektiga `window.__leskovPlayerManager`, aktiivse pleieriga `active`, meetodiga `pauseAll(except)` ja HTMLMediaElementiga. Androidi projektis loodi teavituse ja protsessori ärkvel hoidmise lukuga `LeskovMediaService`, kuid see **ei dekodeerinud heli ega olnud helivoo omanik**. Helivoogu esitas Chromium WebView. See vahe on põhimõtteline: `FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK` ja WakeLock üksi ei taga pleieri töökindlust navigeerimise ja protsessi lõpetamise korral.

Varasem Androidi sild edastas oleku paused loo kohta, mis ei olnud veel dekodeerimiseks valmis. Samuti võisid teavituse nupud juhtida esimest `audio` elementi, mitte aktiivset pleierit. Need mehhanismid parandati. Ebaturvaline `addJavascriptInterface` asendati päritolu kontrolliva listener'iga (AndroidX WebView).

## Mis oli veel puudu

**Puudus autonoomne Media3 ExoPlayer/MediaSessionService, mis saaks serverilt korrektse meedia URL-i.** Ilma selleta hävitab teise PHP-dokumendi täielik laadimine heli esitava DOM-elemendi; katkematut heli vahekaartide vahel ei saanud veel garanteerida.

## Tootmiskeskkonna arhitektuur

1. Leppida PHP-arendajaga kokku õiguspärane autenditud voo/loo väljastamise otspunkt, Premium-juurdepääsuõigused, linkide TTL, Content-Type, Range requests ja kaitse volitamata juurdepääsu eest. Premium-piirangutest ei tohi mööda minna.
2. Määrata **Media3 `MediaSessionService`** tegeliku helivoo (ExoPlayer), esitusjärjekorra, esituskohas oleva positsiooni, helitugevuse ning helifookuse ainsaks omanikuks.
3. Ühendada veebiliides ja natiivne pleier kahesuunalise **päritoluga piiratud protokolli** abil: source ID, track ID, play/pause/seek, metadata, queue, state, error. WebView ei tohi sama lugu enam paralleelselt esitada.
4. Kasutada MediaStyle'i teavitust, lukustuskuva juhtnuppe, Bluetoothi/kõrvaklappide nuppe, heliväljundi muutumisele reageerimist (audio becoming noisy) ja korrektseid foreground-service õigusi. Taustalt käivitamisel järgida uuemate Android API-de piiranguid.
5. Testid: 1 minut taasesitust, navigeerimine 6 vahekaardil, väljalülitatud ekraan, foreground/background, sissetulev kõne, kõrvaklapid, võrgu vahetamine, dubleeritud heli ja Premium-asendamise puudumine.

Kuni nende integratsioonide valmimiseni **ei saanud täielikku taustamuusika funktsiooni pidada parandatuks**. Dokument on tehniline plaan, mitte kinnitus funktsiooni valmimise kohta.
