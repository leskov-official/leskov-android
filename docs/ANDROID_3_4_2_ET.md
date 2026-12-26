# Android 3.4.2

Ajalooline dokumentatsioon · [English](ANDROID_3_4_2_EN.md) · [Русский](ANDROID_3_4_2_RU.md) · Eesti

Muudatused ekraanipiltide IMG_6343–IMG_6353 põhjal:

1. Push-teavitused: laiendatav tekst, kategooriad ja bränditud logo turvaliste vahedega; vajutus avab sisemise lehe ka suletud rakendusest käivitamisel.
2. Profiil, voog ja otsing: konteinerite laiuse piiramine, metaandmete reamurdmine ja kompaktne otsing, mis mahub ekraanile.
3. Kompaktsed bränditud rakendusesõnumid. Teavituskeskus saab kinnitatud Firebase'i registreerimise ja Androidi lubade oleku; aktiveeritud nupp avab süsteemiseaded. Seadetest naasmine värskendab olekut.
4. Kleebiste kerimisriba on peidetud, kerimine säilib.
5. Premium-pleieri kolm režiimi paiknevad ühes kompaktses reas.
6. Vestlustes keritakse vestlusajalugu või loendit; päis ja saatmisvorm jäävad nähtavale.
7–8. Külalisekaart ja menüü „Veel” üksused on väiksemad ning nende fondi suurenemist piiratakse.
9–11. Parandati teavitusikooni, teavituste logo suurust ja veebisaidi päiselogo proportsioone. Loo kaanepilt jääb lukustuskuva jaoks meedia metaandmetesse.
12. Loole meeldimise märkimine ja loo lisamine kasutavad kaitstud JSON-otspunkti mobile_tracks.php. Kasutajaliides muutub pärast serveri kinnitust ning Premiumi järjekorda uuendatakse praegust heli vahetamata. Säilivad Premiumi kontroll, CSRF, loo kättesaadavuse kontroll ja päringusageduse piirang.

Serverifailid backend/mobile_tracks.php, mobile_push.php, includes/mobile_push.php ja notification-target-url.patch rakendati saidil lesv.online. Firebase'i võtit ei muudetud ja see puudub repositooriumist. Serverifailide varukoopiad salvestati veebisaidist väljapoole.

Kontrollid: tools/test_app_shell.js; tools/test_player_bridge.js; tools/validate_source.py; PHP lint; tools/test_mobile_backend.py (autoriseerimine, CSRF, Premium, loo kättesaadavus, edukad toimingud); brauseri testfikstuurid tools/check_3_4_2.cjs (320/360/412 px, sealhulgas vestlused ja kerimise säilimine). Natiivsed testid NotificationPresentationTest ja CompactChromeTest käivitatakse CI-s koos koostamise ja Android lint-kontrolliga.

Androidi süsteemse loa taotlust ja süsteemipaneeli kujundust juhib operatsioonisüsteem. Bränditud kujundus rakendub rakendusesõnumitele ja teavituste sisule. Pärast APK paigaldamist tuleb teha kontroll tegelikus telefonis; brauseri testfikstuurid seda ei asenda.
