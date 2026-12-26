# LESKOV Android 3.4.0

Ajalooline dokumentatsioon · [English](ANDROID_3_4_EN.md) · [Русский](ANDROID_3_4_RU.md) · Eesti

## Mastaap ja kasutajaliides

- WebView töölaualehe automaatne vähendamine eemaldati. Vaateala kasutab seadme laiust ja algmastaapi 1 ning säilitab kahe sõrmega suumimise.
- Veebiteksti suurus arvestab Androidi süsteemse fontScale'i väärtust vahemikus 75–200% ning uueneb konfiguratsiooni muutumisel.
- Rakenduse ühtne CSS: kohanduvad konteinerid, pikkade pealkirjade reamurdmine, ligipääsetav fookus, vähemalt 48 CSS px sisestusväljad, vähemalt 44 CSS px pleierinupud ja modaalakende piiramine ekraani kõrgusega. Juurlehel ei kasutata zoom/transform atribuute ega asendata veebisaidi mootorit.
- Kujundusel on ühtsed ümardused ning paremini loetavad põhitekst ja sildid. Navigeerimine kohandab laiust süsteemifondiga, kerib valitud üksuse nähtavale ja piirab laiust tahvelarvutites.
- Menüü „Veel” on keritav, sisaldab bränditud versioonikaarti, eraldi ikoonialasid ja animeeritud vajutusreaktsiooni. Veakuva laius on piiratud, sisselogimise ja uuesti proovimise nupud kasvavad kõrguses ning dokumendilingid jagavad vaba laiust.
- Vormivälju kaitseb IME-inset, navigeerimine peidetakse klaviatuuri avamisel. Süsteemiikoonid on tumedal kasutajaliidesel heledad.
- Veebianimatsioonid arvestavad prefers-reduced-motion eelistust. Veakuva ei pulseeri enam pidevalt. Ekraanide üleminekud ning navigeerimise ja nuppude vajutusreaktsioonid on säilinud.
- Külaliste reaktsioone ei blokeerita enam Androidi sisestatud skriptiga: autoriseerimist haldab veebisait ise.

## Veebisaidi Premium-pleier

`leskov-player-bridge.js` kasutab `window.__leskovPlayerManager.active`, `instances`, eraldi päise Premium-mootorit (`__leskovHeaderPlayerAudio`, `[data-header-player]`), sündmusi `leskov:player:*` ning pleieri tegelikku `media` elementi. Toetatud on DOM-ist eraldatud heli ja pärast lehe laadimist lisatud pleierid. Kui WebView seda toetab, paigaldatakse skript enne lehe skripte, muul juhul commit/finish etapis.

Loo pealkiri, esitaja, kaanepilt, taasesituse asukoht, kestus ja loo vahetamise võimalus edastatakse Androidile. Päise eraldi paneeli metaandmed ja järjekord loetakse selle hetkeseisust ning veebisaidi nupud säilitavad oma pausirežiimi ja taasesitusrežiimide loogika. Pausi ajal säilib teave valitud loo kohta. Androidi käsud suunatakse samale pleierieksemplarile play/pause/seek/next/prev kaudu; juhtimiseks ei kasutata enam lehe juhuslikku esimest audio-elementi.

Helinat, teavitusheli, WebRTC srcObject'i, videot ega muid asjassepuutumatuid allikaid ei käsitata muusikana. Blob-heli juhitakse WebView sees, kuid seda ei edastata Media3-le.

Dokumentide vahel liikumisel või rakendusest lahkumisel saab Media3 hetkel esitatava HTTPS-loo ja taasesituse asukoha. Kui veebisait on juba andnud kehtiva kuni 100 looga esitusloendi ja selle praegune kirje kattub tegelikult esitatava URL-iga, edastatakse ka järjekord ning režiim sequential/shuffle/repeat. Kontrollitakse lesv.online HTTPS-allikat, kasutatakse veebiseansi küpsiseid ja server kontrollib jätkuvalt juurdepääsu igale voole. Mittesobiva järjekorra korral edastatakse vaid praegune lugu. Media3-s loo vahetamisel uuendatakse veebilehele kättesaadavat teavet. Edastamise ajalimiit ei lase kinni jäänud JS-il navigeerimist blokeerida.

Ekraanile jääb veebisaidi pleier. Pärast taasesituse üleandmist Media3-le saab käimasolevat lugu juhtida veebisaidi pleieris ja süsteemi meedianuppudega. Viivitusega ilmuvad veebisaidi elemendid saavad ajakohase oleku. Pärast üleandmist veebisaidil muudetud järjekord/režiim ei kandu automaatselt Media3-le: veebisaidil uue taasesituse alustamine annab juhtimise tagasi WebView'le.

## Kontrollitud

- `python3 tools/validate_source.py`: 61 PASS.
- `node tools/test_audio_snapshot.js`: heli üleandmise reeglid.
- `NativeAudioQueueTest`: 4 Robolectricu testi järjekorra, metaandmete, mittesobivate allikate, kaanepiltide ja suurusepiirangute kohta.
- `node tools/test_player_bridge.js`: 69 kontrolli Premiumi, DOM-ist eraldatud heli, metaandmete, pausi, kerimise, järjekorra, allikapiirangute ning kõnede välistamise kohta.
- Chromium + Playwright: index.php, discover.php, auth.php, terms.php, privacy_policy.php, profile.php, feed.php, messages.php laiustel 320, 360, 412, 768 ja 1024 CSS px. 40 variandi puhul ei tuvastatud kontrollitud konteinerite horisontaalset ülevoolu. Piiratud juurdepääsuga marsruute kontrolliti külalisena koos serveri ümbersuunamistega.
- Veebisaidi tegelikke avalikke faile `scripts/player.min.js` ja `scripts/site.min.js`, mis laaditi alla 05.11.2026, kontrolliti Chromiumis kohapeal genereeritud WAV-failidega: play, pause, resume, seek, next, järjekord ja DOM-ist eraldatud meedia. Kontrolliti nii põhiklassi kui ka päise eraldi Premium-pleierit. See kontrollib mootorite ühilduvust, mitte Premiumi autoriseerimist.

Brauserikontrollide kordamine (Playwright paigaldatakse projektist väljapoole):

```bash
npm install --prefix /tmp/leskov-browser-check playwright --no-audit --no-fund
NODE_PATH=/tmp/leskov-browser-check/node_modules node tools/check_mobile_layout.cjs
NODE_PATH=/tmp/leskov-browser-check/node_modules node tools/check_premium_player.cjs
```

Chromiumi tee saab määrata LESKOV_BROWSER abil. Aruanded ja mastaabi ekraanipildid salvestatakse kausta `build/reports/mobile-layout/`. Brauseritest kasutab veebisaidi kehtivat versiooni ja võib tuvastada veebisaidi uuendamisel tekkiva sobimatuse.

GitHub Actions koostab debug APK, käivitab Robolectricu, lint-kontrolli ja mõlemad võrguühenduseta helitestid. Kohalik keskkond ei sisalda Java/Android SDK-d.

## Seadmel tehtav vastuvõtutestimine

Vaja on tegelikule Premium-kontole sisse logida ja kontrollida Androidis järgmist: lubatud voog, pleieri sulgemine/avamine, shuffle/repeat, järgmine lugu pärast seadme lukustamist, peakomplektiga juhtimine, lehtede vahel navigeerimine, võrguühenduse taastumine ja seansi aegumine. Samuti tuleb kontrollida natiivseid kuvasid 200% fondimastaabi, TalkBacki, žestipõhise navigeerimise, rõhtpaigutuse ja klaviatuuri korral. Brauseri testkeskkond neid stsenaariume ei asenda; rakendust ei avaldatud poes.
