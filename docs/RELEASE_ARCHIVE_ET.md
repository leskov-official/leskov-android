# LESKOV Androidi väljalasete arhiiv

[English](RELEASE_ARCHIVE.md) · [Русский](RELEASE_ARCHIVE_RU.md) · Eesti

Ajaloolised märkmed ja säilitatud parandused on eraldatud ajakohasest [LESKOV Android 3.5.0 juhendist](README_ET.md). Varasem lähtekoodiajalugu ja ajaloolised kontrolliandmed on säilitatud. [GitHub Releases](https://github.com/leskov-official/leskov-android/releases) sisaldab praegust avalikku väljalaset. Ära kasuta praeguse APK puhul vanema binaarfaili kontrollsummat ega kontrolliaruannet.

Varasemad diagnostikaandmed, sealhulgas ebaõnnestunud ja tühistatud Actionsi käivitused, säilitati enne avaliku loendi korrastamist privaatses arhiivis. Nende käivituste puudumine avalikust Actionsi loendist ei tähenda, et kõik varasemad käivitused õnnestusid. Kontrollitulemused kehtivad ainult konkreetse testitud binaarfaili kohta.

## Uuendused versioonis 3.4.9

- Talvise režiimi juhtnupu ühtne asukoht ainult native-rakenduses, kõigil lehtedel, külalis- ja sisselogitud režiimis; pidulikul juhtnupul on nähtaval olles oma eraldi koht ilma kattumiseta.
- Ühtne tume pausimärgi värv veebilehe tavalistel videopleieritel, videoringidel ja otsingu/soovituste (Search/Discover) kataloogipleieril; hõlmab ka tumedat süsteemiteemat. Brauserites nõuab see vastavat 3.4.9 serveri CSS-paika.
- Pikslitihedusest sõltumatu LESKOVi monogramm meedia- ja push-teavituste ikoonide ning Firebase'i vaikimisi teavitusikooni jaoks. Värvitooni ja suuruse valib SystemUI. Omaniku antud originaalne pidulik logo säilitatakse bait-baidilt rakenduse tavalise ja ümara ikoonina.
- Varasemad manuste, sõnumside, väljalogimise, allkirjastamise ja turvalisuse reeglid on säilitatud.

Vt [3.4.9 vastuvõtutestide märkmeid](ANDROID_3_4_9_ET.md). Selle versiooni native-tugimenüüs võidakse endiselt kuvada varasemat aadressi; kasutajatoe saamiseks pöördu otse aadressile [info@lesv.online](mailto:info@lesv.online). Turvakontrollide tulemused kehtivad konkreetse binaarfaili kohta; vt allpool arhiveeritud kontrolliandmeid. Android ja tootja avakuvarakendused võivad rakenduse ikooni maskeerida või ajutiselt vahemälus olevaid ikoone kasutada; olekuriba on kavandatud ühevärvilisena.

<details>
<summary>Varasemad väljalasked ja säilitatud parandused</summary>

### 3.4.8

- Kirjavahetuse sõltumatu kerimine, manuste laiuse piiramine, Androidi fotovalija ja manuste valiku lähtestamine. Vt [3.4.8 vastuvõtuteste](ANDROID_3_4_8_ET.md).

### 3.4.7

- Veebilehe kujundust järgiv sõnumivahetuse paigutus, otsene sõnumile suunamine, saatja eelvaated, registreeritud seadmete teavituskeskus ja mitme foto töötlemine. Nõuab vastavat serveripaika. Vt [3.4.7 vastuvõtuteste](ANDROID_3_4_7_ET.md).

### 3.4.4-st pärit parandused

- Manuse valik nõuab nüüd tuvastatavat välist sisupakkujat ja selgesõnalist ajutist lugemisõigust. Rakendusele kuuluvad ja sama UID-ga sisupakkujad, muu kui content-tüüpi URI-d ning kehtetud mitme faili valikud lükatakse tagasi. Dokumendist lahkumise järel saadud valikutulemus jäetakse kõrvale.
- Pilvevarundusest ja Androidi seadmetevahelisest andmeedastusest on välistatud rakenduse privaatne salvestusruum, seaded, andmebaasid ja WebView seansi olek.
- Firebase'i konfiguratsiooni eelkontroll valideerib vastava Androidi kliendi, projekti numbri, rakenduse ID ja võtme vormingu ilma autentimisandmeid kuvamata. Tokeni tõrgete korral puhastatakse vahemällu salvestatud valmisoleku olek; seadme edukas registreerimine ei tõenda push-teavituste tegelikku kohaletoimetamist.
- Allkirjastatud koostu töövoog kontrollib enne allkirjastamist sõltuvuste lahendamisel leitud Maveni runtime-mooduleid OSV andmebaasi alusel, kinnitab nii APK kui ka AAB allkirjastamise identiteedid ning kasutab uuendatud Node 24 Actionsit. OSV audit on teadaolevate turvanõrkuste kontroll, mitte viirusetõrjeskann.
- 3.4.3-st pärit dialoogide paigutuse parandused on säilitatud ja neid kontrollitakse regressioonitestidega kitsa vaateala ning IME (ekraaniklaviatuuri) tõttu vähenenud vaateala puhul.

### Säilitatud 3.4.3 parandused

- Sõnumivahetus järgib veebilehe kohanduvat paigutust; native-piirangud vähendavad horisontaalset ületäitumist ja võimaldavad kirjavahetust sõltumatult kerida.
- Native-alumine riba peidetakse klaviatuuri ilmumisel; WebView arvestab IME ja süsteemsete ääristega.
- Rakenduses on säilitatud olemasolev pakett, piiratud ulatusega sillad teenuse enda veebilehtedega, TLS-i kontrollid, seansi- ja teavitusintegratsioonid. Muusika taasesitust juhib veebileht; Android MediaSession kajastab taasesituse olekut.
- WebView Safe Browsing on endiselt sisse lülitatud; file URL-ide ligipääs on keelatud. Failivalik on piiratud content URI-dega usaldusväärsel lehel. Välise Intenti käivitamiseks lehel navigeerimise kaudu on vaja kasutaja žesti.
- Allkirjastatud väljalaskekandidaadi töövoog kontrollib paketti, versiooni, allkirjastamissertifikaati, silumisrežiimi keelatust ja SHA-256 kontrollsummat. Töövoo käsitsi käivitamisel valmib ülevaatamiseks kandidaat.

</details>

## Ajaloolised väljalaske kontrollitulemused

### 3.4.9

Fikseeritud 27. novembril 2026 konkreetse kandidaadi kohta, mis pärineb [allkirjastatud koostust #7](https://github.com/leskov-official/leskov-android/actions/runs/45983888176).

| Kontroll | Fikseeritud tulemus |
|---|---|
| Lähtekood | `100b418` (PR #8 ühendamine) |
| CI ja allkirjastatud koost | Õnnestunud |
| APK ja AAB kontrollsummade valideerimine | Läbitud |
| OSV runtime-sõltuvuste audit | 151 moodulit; teadaolevaid leide ei tuvastatud |
| VirusTotal | [0/66 tuvastust](https://www.virustotal.com/gui/file/6733f8ecb668755467b7f2918f32cadff765e351ec8328a45863836ff67483f8) |
| Käitumine liivakastis | Tuvastusi, IDS-i või Sigma reeglite vasteid ei registreeritud; 9 informatiivset MITRE signatuuri |

> [!IMPORTANT]
> Võrdle ajaloolist 3.4.9 APK-d selle enda SHA-256 kontrollsummaga: `6733f8ecb668755467b7f2918f32cadff765e351ec8328a45863836ff67483f8`. Need tulemused kehtivad konkreetse binaarfaili, mitte järgnevate koostude kohta. Need ei tõenda kõigi turvanõrkuste või pahatahtliku käitumise puudumist. Sertifikaadi kontroll ja vastuvõtutestid seadmes jäävad kohustuslikeks väljalaskeeelseteks tingimusteks.

[3.4.9 ajalooline lähtekoodi commit](https://github.com/leskov-official/leskov-android/commit/100b41888bff32cbce3b3c5f0aa1eabd58123bd8)

Enne avaliku väljalaskekirje, üleslaaditud failide ja vana avaliku tag'i eemaldamist arhiveeris projekti hooldaja privaatselt algse annotatsiooniga tag'i, repositooriumi viited (refs), allkirjastatud APK/AAB, kõik üleslaaditud väljalaskefailid, kontrollsummad ja väljalaske metaandmed. Ajaloolised allkirjastatud failid ja tag ei ole enam avalikud allalaaditavad failid ega viited. Muutumatu lähtekoodi commit on endiselt ülal dokumenteeritud. Säilitatud räsi ja aruanne tuvastavad algse binaarfaili, mitte täna samast lähtekoodist uuesti kompileeritud APK.

## Ajalooline dokumentatsioon

- **3.4.9: vastuvõtutestide märkmed ja muudatused:** [Inglise](ANDROID_3_4_9_EN.md) · [Vene](ANDROID_3_4_9_RU.md) · [Eesti](ANDROID_3_4_9_ET.md)
- **3.4.8: vastuvõtutestide märkmed ja muudatused:** [Inglise](ANDROID_3_4_8_EN.md) · [Vene](ANDROID_3_4_8_RU.md) · [Eesti](ANDROID_3_4_8_ET.md)
- **3.4.7: vastuvõtutestide märkmed:** [Inglise](ANDROID_3_4_7_EN.md) · [Vene](ANDROID_3_4_7_RU.md) · [Eesti](ANDROID_3_4_7_ET.md)
- **3.4.4: turvalisus, Firebase ja väljalaskemärkmed:** [Inglise](ANDROID_3_4_4_EN.md) · [Vene](ANDROID_3_4_4_RU.md) · [Eesti](ANDROID_3_4_4_ET.md)
- **3.4.3: parandused:** [Inglise](ANDROID_3_4_3_EN.md) · [Vene](ANDROID_3_4_3_RU.md) · [Eesti](ANDROID_3_4_3_ET.md)

### Täiendavad ajaloolised versioonimärkmed

Need on säilitatud arendus- ja väljalaskekandidaatide märkmed; kõiki versioone ei avaldatud avalike väljalasetena.

- **3.4.6: kasutajaliidese viimistlus:** [Inglise](ANDROID_3_4_6_EN.md) · [Vene](ANDROID_3_4_6_RU.md) · [Eesti](ANDROID_3_4_6_ET.md)
- **3.4.5: kasutajaliidese ja seansi parandused:** [Inglise](ANDROID_3_4_5_EN.md) · [Vene](ANDROID_3_4_5_RU.md) · [Eesti](ANDROID_3_4_5_ET.md)
- **3.4.2: versioonimärkmed:** [Inglise](ANDROID_3_4_2_EN.md) · [Vene](ANDROID_3_4_2_RU.md) · [Eesti](ANDROID_3_4_2_ET.md)
- **3.4.1: telefonis testimise põhjal tehtud parandused:** [Inglise](ANDROID_3_4_1_EN.md) · [Vene](ANDROID_3_4_1_RU.md) · [Eesti](ANDROID_3_4_1_ET.md)
- **3.4.0: versioonimärkmed:** [Inglise](ANDROID_3_4_EN.md) · [Vene](ANDROID_3_4_RU.md) · [Eesti](ANDROID_3_4_ET.md)
- **3.3: Samsungi testimise põhjal tehtud parandused:** [Inglise](LESKOV_3_3_CHANGES_EN.md) · [Vene](LESKOV_3_3_CHANGES_RU.md) · [Eesti](LESKOV_3_3_CHANGES_ET.md)
- **3.2: Samsungi testimise põhjal tehtud parandused:** [Inglise](LESKOV_3_2_CHANGES_EN.md) · [Vene](LESKOV_3_2_CHANGES_RU.md) · [Eesti](LESKOV_3_2_CHANGES_ET.md)

### Ajaloolised tehnilised viitematerjalid

Need dateeritud märkmed kirjeldavad varasemat lähtekoodi või juurutuskonteksti, mitte tingimata praegust tootmiskeskkonna konfiguratsiooni.

- **Rakenduse viimistlus ja väljalaske kontroll:** [Inglise](APP_POLISH_EN.md) · [Vene](APP_POLISH_RU.md) · [Eesti](APP_POLISH_ET.md)
- **Heliarhitektuur:** [Inglise](AUDIO_ARCHITECTURE_EN.md) · [Vene](AUDIO_ARCHITECTURE.md) · [Eesti](AUDIO_ARCHITECTURE_ET.md)
- **Ekspordi audit ja olek:** [Inglise](AUDIT_AND_STATUS_EN.md) · [Vene](AUDIT_AND_STATUS.md) · [Eesti](AUDIT_AND_STATUS_ET.md)
- **Firebase'i registreerimise olek (3.3.1):** [Inglise](FIREBASE_3_3_1_STATUS_EN.md) · [Vene](FIREBASE_3_3_1_STATUS_RU.md) · [Eesti](FIREBASE_3_3_1_STATUS_ET.md)
- **Firebase'i serverikonfiguratsioon (3.4.1):** [Inglise](FIREBASE_3_4_1_STATUS_EN.md) · [Vene](FIREBASE_3_4_1_STATUS_RU.md) · [Eesti](FIREBASE_3_4_1_STATUS_ET.md)
- **Firebase'i konfiguratsiooni nõuded:** [Inglise](FIREBASE_REQUIRED_EN.md) · [Vene](FIREBASE_REQUIRED_RU.md) · [Eesti](FIREBASE_REQUIRED_ET.md)
- **Taasesituse juhtimise üleandmine brauserist Media3-le:** [Inglise](MEDIA3_HANDOFF_EN.md) · [Vene](MEDIA3_HANDOFF_RU.md) · [Eesti](MEDIA3_HANDOFF_ET.md)
- **Serveri integratsioon:** [Inglise](../backend/README_EN.md) · [Vene](../backend/README_RU.md) · [Eesti](../backend/README_ET.md)

---

[Praegune väljalase 3.5.0](README_ET.md) · [Turvapoliitika](SECURITY_ET.md)
