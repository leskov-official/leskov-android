# LESKOV Android — eksporditud projekti audit

[English](AUDIT_AND_STATUS_EN.md) · [Русский](AUDIT_AND_STATUS.md) · [Eesti](AUDIT_AND_STATUS_ET.md)

> [!NOTE]
> Ajalooline auditidokument. Järeldused, parandused ja kinnitamata punktid kirjeldavad eksporditud projekti ja auditi ajal kättesaadavat keskkonda, mitte praegust väljalaset.

Allikas: üles laaditud arhiiv `leskov.zip` (sisaldas täielikku Androidi/Kotlini projekti ning Google AI Studio katkestatud genereerimise tulemusi). Kontrolliti AndroidManifesti, Gradle'i, ViewModelit, MainActivityt, MediaService'it, WebView'd, Firebase'i klasse ja varem esitatud veebisaidi arhiivi algset serveripoolset JS/PHP koodi.

| Prioriteet | Tuvastatud probleem | Parandus / tollane seis |
|---|---|---|
| P0 | Fail `google-services.json` sisaldas teadaolevalt võltsitud project_number/API key väärtust. | Fail eemaldati; Gradle rakendab Google Services'i ainult tegeliku faili olemasolul. Omaniku Firebase'i teenuse konfiguratsioon oli endiselt vajalik. |
| P0 | Fail `LeskovMediaService.kt` kasutas deklareerimata muutujat `audioManager`. | Lähtekoodis parandatud: kasutamata rida eemaldati. Kotlini/Gradle'i järk tuli veel Android Studios koostada. |
| P0 | Klient saatis tunnuse kontrollimata `profile.php?ajax=register_fcm_token` URL-idele ilma serveripoolse autoriseerimise tõendita. | Ebaturvaline saatmine keelati. Vajalikud olid serveri liideseleping ja FCM HTTP v1. |
| P0 | Väljuv kõne: JS muutis käitusajal kõiki `getUserMedia` väljakutseid (monkey-patch) ja peatas kõik meediavood (tracks) iga 500 ms järel, isegi kui kasutajaliides polnud veel jõudnud olekusse active. | Kahjulik väljakutsete pealtvõtmine eemaldati. Kõne olekut haldas taas serveripoolne `scripts/calls.js`. |
| P0 | Teavituse nupp „Vasta” avas üksnes lehe `profile.php?section=calls`; server ei võtnud kõnet vastu. | Eksitav nupp eemaldati kuni tegeliku kõnetoimingute API teostamiseni. |
| P1 | JS märkis muusika laadimise ajal peatatud olekusse (paused) ega arvestanud sündmustega `playing`/`loadeddata`/`error`. | Parandati oleku tuvastamist ja korrektset sünkroonimist natiivteavituses. |
| P1 | Natiivteavituse Play/Pause juhtis esimesi leitud helielemente ja võis mõjutada korraga kaht pleierit. | Kasutati aktiivset `window.__leskovPlayerManager.active` elementi ning varulahendus piirdus ühe HTML audio elemendiga. |
| P1 | `addJavascriptInterface` oli alamkaadrites olevatele skriptidele kättesaadav. | Asendati HTTPS-päritolu ja põhikaadriga piiratud WebMessageListener'iga. Lisati AndroidX WebKiti teek. |
| P1 | Väljalogimine kustutas küpsised enne serveripoolse väljalogimise päringut, lõpetamata serveriseanssi. | Kasutati kontrollitud navigeerimisteed `auth.php?logout=1`; ViewModel tunneb selle tee ära. |
| P1 | Activity ja Compose kutsusid mõlemad `onDestroy` ajal välja `WebView.destroy()`. | Activitys eemaldati korduv hävitamine. |
| P1 | Esmasel laadimisel või külalise lehel võisid käivituda tühjad pausiteenused. | Natiivteenus ei käivitu, kui varem pole midagi esitatud. |
| P1 | Natiivne FCM-i vaikimisi väike ikoon polnud Manifesti tasandil määratud. | Määrati valge vektorikoon ja süsteemikanal. |
| P1 | WebChromeClient võis anda loa kõigile WebView `resources` ressurssidele, kontrollimata tundmatuid tüüpe. | Tundmatud load lükatakse tagasi ja meedia hõive on piiratud põhidomeeniga. |
| P1 | Failis `build.gradle.kts` sõltus debug-järk puuduvast failist `${rootDir}/debug.keystore`, mis takistas kohalikku Gradle'i järgu koostamist. | Lülitati üle AGP tavapärasele automaatsele debug-allkirjastamisele. |
| P2 | Google AI Studio sisu sisaldas genereeritud TXT/PNG-faile ja Gemini API näiteid, mida Android Studios polnud vaja. | Eemaldati mittevajalikud AI-artefaktid ja kasutamata teegid. |

## Kinnitamata punktid, kuna järgu koostamise keskkond või serveriressursid polnud kättesaadavad

- **APK:** tollases konteineris puudusid Android SDK/Gradle; `assembleDebug`, instrumentation, UIAutomator ja füüsiliste seadmete testid jäid tegemata.
- **Tõuketeavitused:** tegelik Firebase'i projekt, registreerimise taustsüsteem ja FCM-i serveripoolne saatja polnud kättesaadavad; ühtegi kaugelt saadetud testteavitust ei saadetud.
- **Taustamuusika:** HTML5 audio ei säili PHP-lehe täielikul laadimisel ilma spetsiaalse Media3 helivoo omanikuta; teenus jälgis tollal üksnes taasesitust ja kuvas teavitusi.
- **Kõned:** tegelik kõne vastuvõtmise/tagasilükkamise ja Bluetoothi/kaamera kontroll nõudis vähemalt kaht kontot, kaht seadet ja serveripoolset kõnede integratsiooni.
- **Google Play:** allkirjastatud AAB-d, Data Safety andmete jaotist, konto kustutamist, kasutajate loodud sisu (UGC) modereerimisaruannet ja digitaalsete ostude poliitikat ei kontrollitud eraldi.

## Tollases sessioonis tehtud staatilised kontrollid

- AndroidManifesti ja ressursside XML-i sõelumine XML-parseriga õnnestus.
- Kotlinist WebView'sse sisestatud JS-i kontrolliti käsuga `node --check`.
- Projektis ei olnud enam võltsitud Firebase'i faili ega teadlikult fiktiivset FCM-i tunnuse saatmist.

Tegemist oli **edasiseks järgu koostamiseks parandatud lähtekoodiga**, mitte tõendiga, et Play Store'i toode oli valmis.
