# LESKOV Android 3.3 — parandused Samsungi testimise põhjal

[English](LESKOV_3_3_CHANGES_EN.md) · [Russian](LESKOV_3_3_CHANGES_RU.md) · **Estonian**

See on GitHubi repositooriumi `leskov-official/leskov-android` paik, mis põhineb edukal koostul #5 (commit `4c9bd31`).

## Androidi koodis tehtud muudatused

1. Manustatud veebileht: eemaldati globaalne CSS `html { zoom: .82 }`, mis rikkus akna koordinaate, fikseeritud kihte ja kohanduvat laiust. Standardne textZoom=100% on säilinud. Suurte H1/H2/H3 pealkirjade suurust vähendati ning meedia ja vormide laiust piirati; teavituste seadete modaalakende kõrgus on piiratud ja neil on oma kerimisala. Ilma telefonist tehtud uute ekraanipiltideta ei saa seda kontrollituks lugeda.
2. Native-külalise aknad (Voog, Vestlused, Profiil): vähendati vahesid, logo suurust, nuppude kõrgust ja kaardi maksimaalset laiust.
3. Kohanduv ikoon: tume taust asendati valgega, et algse ruudukujulise pildi vasakul ja paremal küljel ei oleks näha musti ribasid. LESKOVi originaalgraafikat ei asendatud. Paigaldaja ja avakuva kasutavad endiselt Samsungi maskireegleid; SplashScreen on eraldi ressurss.
4. Manustatud WebView: lisati `onRenderProcessGone` koos Activity uuesti loomisega. See on *ühe klassi* Chromiumi tõrgete käsitlemine. Kui rakenduse protsess jookseb kokku muul põhjusel, on vajalik telefonist pärit `FATAL EXCEPTION`; vt `tools/CAPTURE_ANDROID_CRASH_RU.sh`.
5. Veebipleierist tulev heli: Android MediaSessionile edastatakse esituspositsioon, kestus ning nuppude „Järgmine/Eelmine“ olemasolu tunnused. Android võib kuvada edenemist ja võimaldada esituspositsiooni muutmist; noolenupud on saadaval **ainult siis, kui veebilehel tuvastatakse toimiv juhtimisfunktsioon**. Kaanepildid dekodeeritakse mälupiiranguid arvestades. Android 13+ määrab ise kaardi kujunduse teavituspaneelil/lukustuskuval.
6. Pärast järgmisele PHP-lehele liikumist saadab Android sündmuse `leskov:native-playback` ning olemasoleva veebipleieri leidmisel lisab selle sisse kompaktse juhtnupu praeguse native-taasesituse jaoks, ilma teise pleierita alumise navigeerimispaneeli kohal. Serveripoolne kasutajaliides peab seda sündmust kuulama oma esitusloendi ja esituse edenemise täielikuks sünkroniseerimiseks; liideseleping allpool.
7. Alumise navigeerimise URL-i olek salvestatakse pärast tegelikku lehe laadimist, mitte vajutamisel. Lisati test, mis kinnitab autentitud kasutaja otsest liikumist lehele `feed.php`, kuid kui PHP-server vastab ümbersuunamisega lehele `profile.php`, ei saa seda parandada ainult Androidis. Probleemne ümbersuunamine logitakse `LeskovNavigation` kaudu.
8. APK versioon on tõstetud väärtusele `3.3.0` / versionCode 6.

## Piirangud ja kinnitamata asjaolud

- **Samsungi kokkujooksmise tegelik põhjus ei ole veel kindlaks tehtud.** Käsitletud on võimalikke põhjusi (renderer death, suured bittrastrid, esiplaani teenuse käivitamisest keeldumine), kuid täielikuks paranduseks on vaja Logcati.
- **Liikumine Voog → Profiil**: Androidi kood valib `feed.php`. Kui server ise tagastab `302 Location: profile.php` või suunab JavaScriptiga ümber, on vaja serveripoolset parandust. Kontrolli `LeskovNavigation` logi.
- **Veebilehe täielik sünkroniseerimine Media3-ga**: Android saadab sündmuse, kuid veebilehe pleier peab seda (ja vastassuunalisi käske) serveri poolel toetama. Ära kuuluta probleemi lahendatuks enne terviklikku end-to-end testi.
- **Prev/Next Media3 sees**: kui olemas on ainult üks valitud helivoog, siis native-esitusjärjekorras pole järgmisi lugusid. Täielikuks esitusjärjekorraks tuleb edastada serveri autoriseeritud esitusloend, Premiumist mööda minemata.
- **Native FCM push-teavitused**: Firebase ja serveri endpoint tuleb veel eraldi seadistada. Süsteemiteavituses kuvatav meediapleier ei asenda FCM-i.
- Need muudatused läbisid ainult staatilise kontrolli, **mitte Gradle'i ega Samsungi testimist**. Pärast push'i kontrolli `assembleDebug`, `testDebugUnitTest`, `lintDebug` ning laadi alla uus APK.

## Meediasündmus veebilehe poolel

Veebileht võib tellida järgmise sündmuse:

```javascript
window.addEventListener('leskov:native-playback', function (event) {
  const {active, playing, title, artist} = event.detail;
  // Показать в оригинальном UI, что поток сейчас управляется Android Media3;
  // обновлять Play/Pause и текущий трек без повторного запуска HTML <audio>.
});
```

See sündmusekäsitleja on liideselepingu näide; **seda ei ole veel veebilehele `lesv.online` paigaldatud**. Sama helivoogu ei tohi WebView's ja Media3-s samal ajal taasesitada.
