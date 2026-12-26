# LESKOV Native Push — Androidi kliendi ja serveri liideseleping

[English](BACKEND_FCM_CONTRACT_EN.md) · [Русский](BACKEND_FCM_CONTRACT.md) · Eesti

**Kliendi versioon: 3.5.0** · [Väljalaske kontroll](ANDROID_3_5_0_ET.md) · [Testiplaan](RELEASE_CHECKLIST_ET.md)

See dokument kirjeldab repositooriumi lähtekoodis olevat teostust ja töötava juurutuse nõudeid. 26. detsembril 2026 teatas omanik, et füüsilisel Androidi seadmel versiooniga 3.5.0 registreeriti seade teavituste vastuvõtmiseks ning tegelikud teavitused ja videokõned toimivad. See kinnitab omaniku teate põhjal kasutaja põhistsenaariumi toimimist; juurutatud PHP täpne versioon, serveri täielik audit, taustal kohaletoimetamise testimaatriks ja saajate kontoeraldatus ei ole eraldi kinnitatud.

## Praegune teostus repositooriumis

- Klient: [FcmTokenManager.kt](../app/src/main/java/com/example/push/FcmTokenManager.kt), [LeskovFirebaseMessagingService.kt](../app/src/main/java/com/example/push/LeskovFirebaseMessagingService.kt).
- Server: [mobile_push.php](../backend/mobile_push.php), [includes/mobile_push.php](../backend/includes/mobile_push.php). Serveri integratsiooni arhiivis on ette nähtud HTTPS-liidese otspunkt `https://lesv.online/mobile_push.php`. Töötava veebisaidi versiooni kontrollitakse eraldi.
- Firebase'i projekt: `leskov-b3863`; Androidi pakett: `com.aistudio.leskov.musix`. Tegelik Androidi konfiguratsioon edastatakse allkirjastatud järgule olemasoleva GitHub Secreti kaudu. Serveri teenusekonto võti ei kuulu kliendi konfiguratsiooni ning seda ei paigutata kunagi APK-sse, repositooriumi ega veebiserveri juurkataloogi (web-root).

### Autenditud konto tuvastamine

`GET /mobile_push.php?action=csrf` kutsutakse välja usaldatud WebView's kehtiva serveriseansiga. Teostus tagastab JSON-vastuse:

```json
{
  "ok": true,
  "csrf": "<session-CSRF-token>",
  "user_id": 123,
  "delivery_ready": true
}
```

Näite väärtused on tinglikud. Autentimata, blokeeritud või deaktiveeritud konto korral tagastab otspunkt HTTP 401. `user_id` peab olema arv ja vastama serveris parajasti autenditud kasutajale. Klient 3.5.0 võrdleb seda oodatud kontoga enne registreerimist või registreeringu eemaldamist. Kui tunnused ei kattu, peatatakse toiming.

### Registreerimine ja registreeringu eemaldamine

`POST /mobile_push.php` sama päritolu (same-origin) kehtiva seansi, CSRF-i ja väljadega `action` (`register` või `unregister`), `token`, `language`. Klient ei saada enda väidetud `user_id` väärtust isikusamasuse tõendina. Server saab kasutaja tunnuse autenditud seansist, kontrollib CSRF-i, piirab päringute sagedust ja valideerib FCM-i tunnuse.

Tabelis `mobile_push_devices` säilitatakse tunnuse räsi otsinguks, tunnus ise saatmiseks, omaniku kasutajatunnus, keel ja uuendamise aeg. Kordusregistreerimisel seotakse tunnus praeguse kasutajaga; registreeringu eemaldamisel kustutatakse üksnes praeguse kasutaja kirje. Andmebaasi ja varukoopiate juurdepääs peab olema piiratud ning tunnused kaitstud; räsi hoidmine eraldi väljal ei tähenda iseenesest tunnuse krüpteerimist.

`delivery_ready: true` tähendab praeguses serveriteostuses ainult serveri autentimisandmete olemasolu ja põhilist korrektsust. See ei kinnita IAM-i õigusi, tunnuse kehtivust ega konkreetse teavituse kohaletoimetamist. Ka edukas registreerimine ei võrdu tegeliku kohaletoimetamisega.

## Saatmine ja kõned

Teostus saadab FCM HTTP v1 andmesõnumeid (data messages) registreeritud seadmetele, eemaldab tunnused vastuse `UNREGISTERED` korral ning kasutab kõnede puhul piiratud TTL-i. Teenusekonto privaatvõti ja OAuthi tunnused jäävad serverisse. Eraldi tuleb kontrollida kasutaja seadistusi, saaja õigusi ning lukustuskuval kuvatava teksti privaatsust.

Klient kontrollib `recipient_id` väärtust, kui see tunnus on andmesõnumis olemas. Töötava serveri iga teavitustüübi tegelik vorming ja käitumine konto vahetamisel tuleb kontrollida; välja olemasolu ei tohi eeldada kõigi sündmuste korral. Kõned vajavad kehtivat `call_id` väärtust, ajakohast olekut ja tühistamissündmust. Teavitusel vajutamine võib avada LESKOVi, kuid ei võrdu kõne vastuvõtmisega serveris ega WebRTC-ühenduse loomisega.

## Vastuvõtutestid töötaval veebisaidil ja telefonis

1. Võrdle kehtivat Firebase'i konfiguratsiooni ja serveri API versiooni, võtmeid ega tunnuseid avaldamata.
2. Hangi autenditud testiseansis ajakohane CSRF-vastus; kontrolli arvulist `user_id` väärtust, registreerimist ja registreeringu eemaldamist, ilma et klient saadaks enda väidetud kasutajatunnust.
3. Kinnita tegelik kohaletoimetamine telefonile: avatud rakendus, taust, Activity tavapärane sulgemine ja lukustuskuva; kontrolli kategooriate seadistusi ning teavituste loast keeldumist.
4. Tee sisse- ja väljalogimine ning vaheta kiiresti testkontosid. Aegunud vastused ei tohi muuta uue seansi valmisolekut; uuele kontole ei tohi ilmuda eelmise konto teavitusi.
5. Kontrolli sissetulevat kõnet, selle tühistamist ning tegelikku vastuvõtmist või tagasilükkamist serveris kahe seadme vahel.
6. Firebase Installationsi HTTP 400 korral kontrolli Firebase'i konfiguratsiooni, API kättesaadavust ja võtme piiranguid vastavalt [tõrkeotsingu plaanile (vene keeles)](ANDROID_3_4_4_RU.md#firebase-installations--http-400). Ära muuda probleemi vältimiseks paketi tunnust, allkirja ega turvaseadeid.

## Ajaloolised märkmed

- [Serveri integratsioon 4. novembril 2026 (vene keeles)](../backend/README_RU.md).
- [Registreerimise kontroll 4. novembril 2026 (vene keeles)](FIREBASE_3_3_1_STATUS_RU.md).
- [Serveri konfiguratsiooni kontroll 5. novembril 2026 (vene keeles)](FIREBASE_3_4_1_STATUS_RU.md): OAuth ja FCM-i validate_only õnnestusid, varem salvestatud tunnus osutus kehtetuks (UNREGISTERED). See on ajalooline tõend seadistuse, mitte tänase tegeliku kohaletoimetamise kohta.

Projekti algne eksport sisaldas võltsitud Firebase'i konfiguratsiooni ja kinnitamata otspunkte. Neid ajaloolisi puudusi ei tohi segi ajada praeguse lähtekoodi liideselepinguga. Allkirjastatud järk 3.5.0 läbis konfiguratsioonikontrolli; omanik teatas eraldi edukast põhitaseme kohaletoimetamisest. R2DBoxi aruandes täheldatud HTTP 400 on jätkuvalt liivakastivaatlus, mille põhjus ei ole tuvastatud. Töötava serveri ja telefoni täielikku stsenaariumi kontrollitakse eraldi.
