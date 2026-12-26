<p align="center">
  <a href="https://lesv.online/"><img src="../app/src/main/res/drawable-nodpi/leskov_application_icon.png" width="104" alt="LESKOV"></a>
</p>

<h1 align="center">LESKOV Androidile</h1>
<p align="center"><strong>Avasta muusikat, jälgi artiste ja jätka vestlusi Androidis.</strong></p>

<p align="center">
  <a href="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml"><img src="https://github.com/leskov-official/leskov-android/actions/workflows/android.yml/badge.svg?branch=main" alt="Android CI"></a>
  <a href="https://developer.android.com/about/versions/oreo"><img src="https://img.shields.io/badge/Android-8.0%2B-3DDC84?logo=android&logoColor=white" alt="Android 8+"></a>
  <a href="https://kotlinlang.org/"><img src="https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?logo=kotlin&logoColor=white" alt="Kotlin ja Jetpack Compose"></a>
  <a href="https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0"><img src="https://img.shields.io/badge/release-3.5.0-2863d9" alt="Stabiilne versioon 3.5.0"></a>
</p>

<p align="center">
  <strong><a href="https://github.com/leskov-official/leskov-android/releases/download/v3.5.0/LESKOV-3.5.0.apk">Laadi APK alla · 3.5.0</a></strong> &nbsp;·&nbsp;
  <a href="https://lesv.online/install.php">Paigaldusjuhend</a> &nbsp;·&nbsp;
  <a href="https://lesv.online/">Ava LESKOV</a>
</p>
<p align="center">
  <a href="https://github.com/leskov-official">LESKOVi profiil</a> &nbsp;·&nbsp;
  <a href="https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0">Väljalaske üksikasjad</a> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Tugiteenus</a>
</p>
<p align="center"><strong>Dokumentatsiooni keel</strong><br>
  <a href="../README.md">English</a> &nbsp;·&nbsp; Eesti &nbsp;·&nbsp; <a href="README_RU.md">Русский</a>
</p>

---

**Juhendi jaotised**

[Paigaldamine](#allalaadimine-ja-paigaldamine) · [Võimalused](#võimalused) · [Mis on uut](#mis-on-uut-versioonis-350) · [Kontrollitulemused](#väljalaske-kontroll)

[Platvorm](#platvorm) · [Arenduskeskkond](#arenduskeskkond) · [Turvalisus](#turvalisus-ja-privaatsus) · [Dokumentatsioon](#dokumentatsioon)

## Allalaadimine ja paigaldamine

### Stabiilne väljalase · 3.5.0

Vajalik on Android 8.0 või uuem. Laadi alla [allkirjastatud APK](https://github.com/leskov-official/leskov-android/releases/download/v3.5.0/LESKOV-3.5.0.apk) või külasta [ametlikku paigalduslehte](https://lesv.online/install.php). [Väljalase 3.5.0](https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0) on APK, AAB ja väljalaske kontrollitõendite ametlik allikas. Veebisaidilt paigaldades võrdle allalaaditud faili sama kontrollsummaga.

1. Laadi ametlikust väljalaskest alla allkirjastatud APK.
2. Võrdle selle SHA-256 kontrollsummat väljalaskemärkmetega ja kontrolli allkirjastamissertifikaati.
3. Hoia paigaldamise ajal Google Play Protect sisse lülitatuna.

> [!IMPORTANT]
> Kasuta ainult kontrollitud ja allkirjastatud väljalaske APK-d. Silumisjärgud on üksnes testimiseks. Kui paigaldamine blokeeritakse kahjulikuna, peata toiming ja pöördu arendaja poole. Alternatiivina on saadaval veebirakendus.

> [!NOTE]
> **Uuendad juba paigaldatud rakendust?** Android blokeerib tavaliselt vanema versiooni paigaldamise uuema asemele. Enne rakenduse eemaldamist kontrolli ligipääsu oma kontole ja kohalikke andmeid. Senikaua saad kasutada [veebirakendust](https://lesv.online/).

### APK SHA-256

```text
2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c
```

## Võimalused

- **Muusika ja meedia:** veebisaidi juhitav taasesitus Android MediaSessioni, lugude kaanepiltide ja taustal töötavate juhtnuppude abil.
- **Kogukond:** voog, otsing, profiilid ja artistide sisu.
- **Vestlused:** sõnumid, fotod, manused, häälsõnumid ja videokõned, kui need on saadaval.
- **Teavitused:** FCM-i integratsioon, otselingid vestlustesse, saatjate profiilipildid nende olemasolul; kehtivad operatsioonisüsteemi privaatsusseaded.
- **Isikupärastamine:** veebisaidi hele, tume ja hooajalised teemad ning rakenduse enda külaliste navigeerimine.

**Saadaolevad keeled:** [Inglise keel](https://lesv.online/index.php?home_lang_select=en) · [Eesti keel](https://lesv.online/index.php?home_lang_select=et) · [Vene keel](https://lesv.online/index.php?home_lang_select=ru) (lingid avavad LESKOVi valitud keeles).

## Mis on uut versioonis 3.5.0

- Rakenduse enda menüü Rohkem → Tugi kasutab ametlikku aadressi `info@lesv.online` nii e-kirja koostamisel kui ka varuvariandina lõikelauale kopeerimisel.
- Toe alapealkiri, e-kirja teema ja kopeerimise tagasiside järgivad valitud vene, eesti või inglise keelt.
- Rakenduse push-teavituste märgendi registreerimine on seotud aktiivse konto ja sessiooni põlvkonnaga. Registreerimisel ja registreeringu eemaldamisel kontrollitakse veebisaidi CSRF-lõpp-punkti tagastatud autenditud kontot.
- Kaamera- ja mikrofonilubade tulemused on seotud algse usaldatud WebView dokumendi ja päringuga. Konkureerivad või tühistatud päringud ei saa teise päringu tulemust.
- Lähtekoodi regressioonitestid hõlmavad konto põlvkonna ja loapäringute käsitlemist. Need testid ei asenda pärisseadme vastuvõtuteste ega tõesta praeguse tootmiskeskkonna serveriintegratsiooni toimimist.

Üksikasjalik väljalaske ülevaade ja seadme vastuvõtutestid: [Inglise keel](ANDROID_3_5_0_EN.md) · [Vene keel](ANDROID_3_5_0_RU.md) · [Eesti keel](ANDROID_3_5_0_ET.md). Vastuvõtutestide kontrollnimekiri: [Inglise keel](RELEASE_CHECKLIST_EN.md) · [Vene keel](RELEASE_CHECKLIST_RU.md) · [Eesti keel](RELEASE_CHECKLIST_ET.md).

## Väljalaske kontroll

### 3.5.0

Tulemused on fikseeritud 26. detsembril 2026 täpselt nende APK- ja AAB-failide kohta, mis pärinevad [allkirjastatud järgust nr 11](https://github.com/leskov-official/leskov-android/actions/runs/52011002097).

| Kontroll | Fikseeritud tulemus |
|---|---|
| Lähtekood | [`71754dd`](https://github.com/leskov-official/leskov-android/commit/71754dd00449d46eaff4e1cf95773268e5b24855) |
| Allkirjastatud järk ja testid | Edukad; kontrolliti paketti, versiooni, APK silumisvõimaluse puudumist ja APK/AAB allkirjastaja identiteeti |
| Käitusaegsete sõltuvuste audit | OSV: 151 lahendatud Maven-moodulit; koostamise ajal teadaolevate turvateadetega vastavusi ei leitud |
| VirusTotali tuvastused | [0/64 tuvastust täpselt selle APK puhul](https://www.virustotal.com/gui/file/2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c) |
| VirusTotal Behavior | R2DBox ja Zenbox; tuvastusi, IDS- ja Sigma-vasteid ei leitud; 9 informatiivset MITRE signatuuri |
| Zenboxi täielik aruanne | 9/100, klassifikatsioon Non Malicious; koostatud 26. detsembril 2026 kell 21:33:18; üks tekitatud fail klassifitseeriti mittekahjulikuks |
| R2DBoxi vaatlus | Firebase Installationsi POST-päring andis HTTP 400; liivakasti vaatlus ei näita selle põhjust ega lükka ümber hooldaja eraldi pärisseadmel saadud tulemust |
| Androidi pärisseade (hooldaja aruanne, 26. detsember 2026) | Versioonis 3.5.0 toimis seadme registreerimine teavituste jaoks, tegelik teavituste kohaletoimetamine ja videokõned; täielik stsenaariumide maatriks, adressaatide isoleeritus ning praeguse tootmisserveri audit jäävad eraldi kontrollideks. Vt 3.5.0 ülevaadet [inglise](ANDROID_3_5_0_EN.md), [vene](ANDROID_3_5_0_RU.md) või [eesti](ANDROID_3_5_0_ET.md) keeles |

**Artefaktide SHA-256**

```text
APK  2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c
AAB  ce2cb29cabb18f566b11b1c5e5a71ebdef077d81d3ac608cfe6b8d2493c217db
```

**Rakenduse allkirjastamissertifikaadi SHA-256 (vastab olemasolevale usaldatud võtmele)**

```text
529ec8e62e4711e31492c320c664b1ea4ad1a77de33bdd9ad69542e7cc4e7938
```

> [!IMPORTANT]
> Turvaaruanded kajastavad konkreetset käivitatavat faili ja analüüsitingimusi, mitte turvalisuse garantiid. Hoia Play Protect sisse lülitatuna. Edukas allkirjastamine, sõltuvuste kontroll ja liivakasti tulemused ei asenda pärisseadme vastuvõtuteste. Hooldaja eraldi seadmeraport kinnitab teavituste ja videokõnede põhistsenaariumid, kuid mitte kõiki seadmete, lubade, kontode või tootmisserveri stsenaariume.

## Platvorm

| Nõue | Üksikasjad |
|---|---|
| Android | 8.0+ (API 26) |
| Compile / target SDK | 36 |
| Rakenduse ID | `com.aistudio.leskov.musix` |
| Versioon | 3.5.0 / versionCode 19 |
| Arhitektuur | Kotlin · Jetpack Compose · WebView · MediaSession · FCM |

```mermaid
flowchart LR
    A[Android / Compose] --> B[Trusted WebView]
    B --> C[LESKOV website]
    B --> D[Native media bridge]
    D --> E[Android MediaSession]
    C --> F[Firebase Cloud Messaging]
    F --> G[Android notifications]
    G --> A
```

## Arenduskeskkond

### Eeldused

- JDK 21
- Android SDK platform 36 ja build tools 36.0.0
- Gradle 9.3.1
- Python 3, Node.js ja PHP CLI

Gradle Wrapperi JAR-fail puudub sellest lähtekoodi jaotusest; kasuta paigaldatud Gradle'it või loo wrapper usaldatud Gradle'i paigaldusega.

### Kontroll ja silumisjärk

```bash
python3 -m pip install PyYAML playwright
python3 -m playwright install chromium
python3 tools/validate_source.py
node tools/test_player_bridge.js
node tools/test_app_shell.js
node tools/test_logout.js
python3 tools/test_mobile_backend.py
python3 tools/test_verify_release.py
python3 tools/test_security_release.py
python3 tools/test_dialog_layout.py
python3 tools/test_final_ui.py
gradle --no-daemon :app:assembleDebug :app:testDebugUnitTest :app:lintDebug
```

Silumisjärgud võivad töötada ilma Firebase'i konfiguratsioonita; push-teavituste kohaletoimetamine pole siis saadaval. FCM-i täielikuks toimimiseks on vaja selle paketi jaoks registreeritud tegelikku faili `app/google-services.json` ja olemasolevat serveriintegratsiooni. FCM-i serverileping: [Inglise keel](BACKEND_FCM_CONTRACT_EN.md) · [Vene keel](BACKEND_FCM_CONTRACT.md) · [Eesti keel](BACKEND_FCM_CONTRACT_ET.md). Ära salvesta autentimisandmeid commit'idesse.

## Hooldaja väljalaske töövoog

<details>
<summary>Allkirjastamise seadistamine, kandidaadi järk ja väljalaske eeltingimused</summary>

APK otsedistributsiooniks kasuta olemasolevat rakenduse allkirjastamisvõtit. Võtme vahetamine võib takistada olemasolevatel kasutajatel rakenduse uuendamist. Ära loo uut võtit üksnes Play Protectist möödahiilimiseks. Google Play puhul järgi eraldi Play App Signingi ja üleslaadimisvõtme nõudeid.

Seadista GitHubi repositooriumi jaotises **Settings → Secrets and variables → Actions** järgmised **Secrets**:

- `FIREBASE_ANDROID_CONFIG_BASE64`: tegelik Firebase Androidi konfiguratsioon (base64).
- `SIGNING_KEYSTORE_BASE64`: olemasolev väljalaske võtmehoidla (base64).
- `STORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`: olemasolevad allkirjastamisandmed.

Seadista **Variable** `RELEASE_CERT_SHA256` olemasoleva rakenduse allkirjastamissertifikaadi sõltumatult teada oleva SHA-256 sõrmejäljega. Hangi see usaldatud algsest väljalaskest või võtmest, mitte kandidaadist, mida kontrollid. Saladuste väärtused ei kuulu README-sse, commit'idesse, logidesse ega vestlusse.

Kaitse `main` haru, vaata töövoo muudatused läbi, nõua enne ühendamist edukat CI-d ning piira kirjutusõigusi enne allkirjastamistööde käivitamist. Allkirjasta ainult usaldatud ja üle vaadatud lähtekoodi; ära avalda allkirjastamissaladusi ebausaldusväärsetele pull request'idele. Hoia olemasoleva võtme krüptitud võrguühenduseta varukoopiat.

Allkirjastatud järgu töövoog on käsitsi käivitatav ega avalda väljalaset automaatselt. Kandidaadi koostamiseks käivita **Actions → LESKOV Android — signed release candidate → Run workflow → main**. Pärast kõigi sammude õnnestumist laadi alla `LESKOV-3.5.0-signed-candidate`. See sisaldab allkirjastatud APK-d ja AAB-d, nende allkirjastamisaruandeid, paketi metaandmeid, OSV audititõendeid, SHA256SUMS-i ja lähtekoodi commit'i. Kontrolli kohapeal:

```bash
sha256sum -c SHA256SUMS.txt
apksigner verify --verbose --print-certs LESKOV-3.5.0.apk
```

Iga uus kandidaat peab omama oma kontrollsummat, allkirjastamise kontrolli, OSV ja turvatestide tõendeid; ära taaskasuta varasema APK kontrollitulemusi.

Ära levita järku enne väljalaske vastuvõtutestide kontrollnimekirja ([Inglise keel](RELEASE_CHECKLIST_EN.md) · [Vene keel](RELEASE_CHECKLIST_RU.md) · [Eesti keel](RELEASE_CHECKLIST_ET.md)) täitmist. Kui Play Protect blokeerib pärast läbivaatust õiguspärase APK, kasuta [ametlikku vaidlustamise korda](https://support.google.com/googleplay/android-developer/contact/protectappeals). Ära soovita kasutajatel kaitset välja lülitada. Avalda üle vaadatud APK ja selle kontrollsumma/aruanne GitHub Releasesis ning LESKOVi halduse paigalduslehel alles pärast hooldaja väljalaske heakskiitu.

### Väljalaske eeltingimused

| Eeltingimus | Tõend |
|---|---|
| Lähtekood / CI | Ülevaatus, ühiktestid, lint, veebibrauseri regressioonitestid |
| Sõltuvused | OSV aruanne lahendatud käitusaegsete Maven-moodulite kohta |
| Identiteet | APK ja AAB allkirjastamissertifikaadid, teadaolev usaldatud sõrmejälg |
| Terviklikkus | Lõppartefaktide SHA-256, lähtekoodi commit |
| Vastuvõtutestid seadmel | Uuendus andmeid kaotamata, sõnumid, meedia ja teavitused |
| Levitamine | Konkreetse APK VirusTotali aruanne, sisse lülitatud Play Protect, hooldaja heakskiit |

</details>

## Turvalisus ja privaatsus

### Andmed ja õigused

Androidi klient kasutab HTTPS-i ja LESKOVi enda veebisõnumivahetust. Kaamera ja mikrofon toetavad kõnesid ning salvestamist; teavitused toetavad sõnumeid ja kõnesid; meediateenus võimaldab taasesitust juhtida.

### Väljalaske ülevaatus

Turvaülevaatus hõlmab ka serveripoolt ja kolmandate osapoolte sõltuvusi. Väljalaske järkudes saadab OSV kontroll ainult avalikud Maveni koordinaadid ja versioonid; teadaolevate vastete või mittetäieliku kontrolli korral peatatakse allkirjastamine. Tulemus salvestatakse eraldi auditiartefakti. See ei hõlma kõiki teeke, järgupluginaid, natiivseid binaarfaile ega veebisaidi skripte.

Firebase'i HTTP 400 korral järgi serveri ja Firebase'i diagnostikajuhiseid ([Inglise keel](BACKEND_FCM_CONTRACT_EN.md) · [Vene keel](BACKEND_FCM_CONTRACT.md) · [Eesti keel](BACKEND_FCM_CONTRACT_ET.md)), selle asemel et muuta paketti või allkirjastamisvõtit. VirusTotali aruanded peavad vastama levitatava APK täpsele SHA-256 kontrollsummale. Allkiri tõendab terviklust ja allkirjastaja identiteeti, mitte pahavara puudumist.

### Teata probleemist privaatselt

Kirjuta aadressil [info@lesv.online](mailto:info@lesv.online), lisamata konto autentimisandmeid ega privaatseid sõnumeid. Tutvu [turvaprobleemidest teatamise eeskirjaga](SECURITY_ET.md), et teada, mida lisada ja mis andmed varjata.

[Privaatsuspoliitika](https://lesv.online/privacy_policy.php) · [Tingimused](https://lesv.online/terms.php).

## Dokumentatsioon

### Praegune väljalase

- **Väljalaske 3.5.0 ülevaade ja seadme vastuvõtutestid:** [Inglise keel](ANDROID_3_5_0_EN.md) · [Vene keel](ANDROID_3_5_0_RU.md) · [Eesti keel](ANDROID_3_5_0_ET.md)

### Hooldaja viited

- **Väljalaske vastuvõtutestide plaan:** [Inglise keel](RELEASE_CHECKLIST_EN.md) · [Vene keel](RELEASE_CHECKLIST_RU.md) · [Eesti keel](RELEASE_CHECKLIST_ET.md)
- **FCM-i serverileping:** [Inglise keel](BACKEND_FCM_CONTRACT_EN.md) · [Vene keel](BACKEND_FCM_CONTRACT.md) · [Eesti keel](BACKEND_FCM_CONTRACT_ET.md)

- **Turvaprobleemidest teatamise eeskiri:** [Inglise keel](../SECURITY.md) · [Vene keel](SECURITY_RU.md) · [Eesti keel](SECURITY_ET.md)
- **Väljalasete arhiiv ja ajalooline tehniline dokumentatsioon:** [Inglise keel](RELEASE_ARCHIVE.md) · [Vene keel](RELEASE_ARCHIVE_RU.md) · [Eesti keel](RELEASE_ARCHIVE_ET.md)

---

<p align="center">
  <strong><a href="https://lesv.online/">L E S K O V</a></strong> &nbsp;·&nbsp;
  <a href="mailto:info@lesv.online">Tugiteenus</a> &nbsp;·&nbsp;
  <a href="#leskov-androidile">Tagasi üles ↑</a>
</p>
