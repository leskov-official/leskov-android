# LESKOV Android 3.5.0 — väljalaske kontroll ja vastuvõtutestid

**26. detsember 2026** · [GitHubi väljalase v3.5.0](https://github.com/leskov-official/leskov-android/releases/tag/v3.5.0) · [Ülevaade inglise keeles](../README.md) · [Dokument vene keeles](ANDROID_3_5_0_RU.md) · [Täielik testiplaan (vene keeles)](RELEASE_CHECKLIST_RU.md)

> [!IMPORTANT]
> Allkirjastatud faili kontroll, sõltuvuste analüüs ja liivakastide tulemused kehtivad ainult allpool nimetatud APK kohta. Need ei kinnita iseenesest tõuketeavituste tegelikku kohaletoimetamist, kõnede toimimist füüsilistel seadmetel ega praegust serveri juurutuse seisu. Omaniku eraldi telefonitesti tulemus on esitatud allpool.

## Muudatused

- Menüüs „Veel” → „Tugi” kasutatakse aadressi `info@lesv.online`. Sama aadress on kasutusel nii meilirakenduses kui ka lõikelauale kopeerimisel. Alapealkiri, kirja teema ja kopeerimise tagasiside on lokaliseeritud vene, eesti ja inglise keeles.
- FCM-i registreerimisel ja registreeringu eemaldamisel kontrollitakse CSRF-vastuses autenditud kasutaja tunnust. Toimingud on seotud seansi põlvkonnaga, et aegunud asünkroonsed vastused ei muudaks uue seansi olekut.
- Süsteemi kaamera- ja mikrofoniloa päringu tulemus seotakse konkreetse päringu ning usaldatud WebView dokumendiga. Konkureerivad ja tühistatud päringud ei tohiks saada teisele päringule kuuluvat tulemust. Füüsilise seadme kontrollid on loetletud allpool.
- Rakenduse paketi tunnus, senine allkirjastamissertifikaat, minimaalne Androidi versioon ja õigused on säilinud.

## Järgu identifitseerimine

| Parameeter | Väärtus |
|---|---|
| Versioon | 3.5.0 / versionCode 19 |
| Paketi tunnus | `com.aistudio.leskov.musix` |
| Android | 8.0+ (API 26), compile/target SDK 36 |
| Lähtekoodi commit | [71754dd00449d46eaff4e1cf95773268e5b24855](https://github.com/leskov-official/leskov-android/commit/71754dd00449d46eaff4e1cf95773268e5b24855) |
| Allkirjastatud järk | [GitHub Actions #11](https://github.com/leskov-official/leskov-android/actions/runs/52011002097), edukas |
| Sertifikaat | APK ja AAB on allkirjastatud senise usaldatud rakenduse allkirjastamisvõtmega |

**Failide SHA-256 kontrollsummad**

```text
LESKOV-3.5.0.apk
2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c

LESKOV-3.5.0.aab
ce2cb29cabb18f566b11b1c5e5a71ebdef077d81d3ac608cfe6b8d2493c217db
```

**Allkirjastamissertifikaadi SHA-256 sõrmejälg**

```text
529ec8e62e4711e31492c320c664b1ea4ad1a77de33bdd9ad69542e7cc4e7938
```

## Fikseeritud kontrollitulemused

| Kontroll | Tulemus |
|---|---|
| Allkirjastatud järgu töövoog | Edukas käivitus #11: staatilised kontrollid, regressioonitestid, Androidi ühiktestid, lint, APK/AAB, allkiri, pakett, versioon ja kontrollsummad |
| OSV | 151 lahendatud Maven-moodulit käitusaegsetes sõltuvustes; järgu koostamise hetkel ei leitud teadaolevate turvanõrkuste teadetega vasteid |
| VirusTotal Detection | [0/64](https://www.virustotal.com/gui/file/2d38fd91b26eafc0fcc0ee976e2399bcd14923d68e86429e7c6d4f3c3bbaff0c) nimetatud APK kohta |
| VirusTotal Behavior | R2DBox + Zenbox; Detections, IDS, Sigma: Not Found; 9 informatiivset MITRE signatuuri |
| Täielik Zenboxi aruanne | 26.12.2026 21:33:18; 9/100, Non Malicious; üks analüüsi käigus loodud fail (dropped file) klassifitseeriti mittepahatahtlikuks |
| R2DBox Firebase Installations | POST → HTTP 400 liivakastis; põhjus pole tuvastatud. See ei lükka ümber omaniku eraldi edukat tulemust tegelikul seadmel. |

Versiooni 3.5.0 aruanne kehtib ainult selle APK kohta. Teiste järkude tulemused on säilitatud eraldi [väljalasete arhiivis](RELEASE_ARCHIVE.md) ja neid ei kanta üle praegusele versioonile. Allkirja, OSV analüüsi ega liivakastitesti ei saa pidada tõendiks kõigi turvanõrkuste puudumise kohta.

## Vastuvõtutestid füüsilisel seadmel ja töötavas serveris

### Omaniku kinnitus · 26. detsember 2026

Omanik teatas tegelikul Androidi seadmel LESKOV 3.5.0 kasutades järgmistest tulemustest:

- [x] Seade registreeriti edukalt teavituste vastuvõtmiseks (omaniku teatel).
- [x] Tegelikud teavitused jõuavad kohale ja toimivad õigesti (omaniku teatel).
- [x] Videokõned toimivad (omaniku teatel).

Omaniku teate põhjal on kinnitatud FCM-i registreerimise, teavituste kohaletoimetamise ja videokõnede põhifunktsioonide toimimine töötavas projektis. Seadme mudelit, Androidi versiooni, üksikasjalikke logisid ega allpool loetletud eri stsenaariume pole eraldi fikseeritud. Seda tulemust ei võrdsustata töötava serveri täieliku auditiga, teavituste saajate kontoeraldatuse tõendiga ega kogu testimaatriksi läbimisega.

### Eraldi kinnitamist vajavad stsenaariumid

Alltoodud kontrollide kohta tuleb eraldi fikseerida tegelik tulemus, kuupäev, seadme mudel ja Androidi versioon. CI, VirusTotali aruanne ega omaniku üldine positiivne hinnang ei tähenda, et need kontrollid on läbitud.

- [ ] Paigaldada täpselt märgitud SHA-256 kontrollsummaga APK, kontrollida puhast paigaldust ja eelmise stabiilse versiooni uuendamist rakendust eemaldamata; Google Play Protect peab olema sisse lülitatud.
- [ ] Kontrollida menüüd „Veel” → „Tugi” vene, eesti ja inglise keeles, nii meilirakendusega kui ka ilma selleta, kirja saatmata.
- [ ] Kontrollida sisse- ja väljalogimist, konto vahetamist, tõuketeavituste registreerimise ja registreeringu eemaldamise aegunud vastuseid ning tegeliku CSRF-vastuse vastavust praegusele liideselepingule.
- [ ] Kontrollida eraldi FCM-i registreerimistunnuse saamist ja teavituste kohaletoimetamist igas režiimis: avatud ekraan, taust, Activity tavapärane sulgemine ja lukustuskuva; pärast seansi vahetust ei tohi eelmise konto teavitused ilmuda.
- [ ] Kontrollida eraldi helikõnet ja kõnede täielikku testimaatriksit kahe testkonto vahel: loa andmine, keeldumine, tühistamine, uus katse, teisele lehele liikumine süsteemse loapäringu ajal, Activity vahetus ja kõne lõpetamine.
- [ ] Võrrelda GitHub Releasesis ja ametlikul paigalduslehel oleva lõpliku APK SHA-256 kontrollsummat pärast faili veebisaidile üleslaadimist.

Vaata [praegust FCM-i liideselepingut (vene keeles)](BACKEND_FCM_CONTRACT.md), [Firebase Installationsi HTTP 400 vea tõrkeotsingut (vene keeles)](ANDROID_3_4_4_RU.md#firebase-installations--http-400) ning [üldist vastuvõtutestide plaani (vene keeles)](RELEASE_CHECKLIST_RU.md). Varasemate väljalasete ajaloolised tulemused on säilitatud eraldi.

---

[Turvapoliitika](../SECURITY.md) · [info@lesv.online](mailto:info@lesv.online) · [LESKOV](https://lesv.online/)
