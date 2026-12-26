# LESKOV — väljalaske-eelne vastuvõtutestide plaan

[English](RELEASE_CHECKLIST_EN.md) · [Русский](RELEASE_CHECKLIST_RU.md) · Eesti

[Versiooni 3.5.0 kontrollitulemused](ANDROID_3_5_0_ET.md) · [Ingliskeelne README](../README.md)

Iga stsenaariumi kohta märgi kuupäev, seadme mudel, Androidi versioon, logi ja tulemus PASS/FAIL/BLOCKED. Ära märgi PASS üksnes kompileerimise põhjal.

## Taasesitus

- [ ] Vali avalehel avalikult kättesaadav lugu. Play käivitab **kuuldava** taasesituse ilma kohese pausita.
- [ ] 60 sekundi pärast mängib heli edasi ja edenemisnäidik liigub.
- [ ] Liigu Avaleht → Voog → Otsing → Profiil → Tagasi. Lugu ei alga uuesti algusest.
- [ ] Vii rakendus taustale ja lukusta ekraan kaheks minutiks. MediaSessioni teavitus kuvab õige loo ning töötavad Play/Pause-nupud.
- [ ] Kõrvaklappide eemaldamisel peatub taasesitus ilma soovimatu automaatse laadimiseta.
- [ ] Veebisaidil uue loo käivitamine peatab eelmise voo; kaks voogu ei mängi korraga.
- [ ] Premium-režiim, esitusloend ja privaatsed URL-id ei lähe mööda serveri autoriseerimisest ning on kasutatavad ainult vastavate õiguste olemasolul.

## Autentimine ja navigeerimine

- [ ] Külaline saab avada avalehe, otsingu ja menüü „Veel”, kuid ei saa lisada meeldimisi, avaldada ega sõnumeid kirjutada.
- [ ] Sisselogimine ja registreerimine avanevad esimese vajutusega ning viivad kasutaja tagasi soovitud jaotisse.
- [ ] Profiili kõik jaotised on nähtavad lõpuni, alumine menüü ei lõika sisu ära.
- [ ] RU / ET / EN keelevalik on veebisaidi ja Androidi menüü vahel sünkroonis ning säilib pärast taaskäivitamist.
- [ ] Sisselogimine, väljalogimine ja uuesti sisselogimine ei riku küpsiseid ega aktiivset seanssi.
- [ ] Kasutustingimuste, privaatsuspoliitika ja tugiaadressi `info@lesv.online` lingid toimivad.

## Tõuketeavitused ja kõned

- [ ] Rakendus initsialiseerib Firebase'i tegeliku projektiga; veateadet `FirebaseApp initialization unsuccessful` ei teki.
- [ ] Pärast sisselogimist on FCM-i tunnus registreeritud tabelis `mobile_push_devices` liidese `mobile_push.php` kaudu, ilma et klient saadaks `user_id` väärtust.
- [ ] Saabuv sõnum ja kommentaar jõuavad kohale avatud rakenduses, taustal ja Activity tavapärase sulgemise järel.
- [ ] Väljalogimisel eemaldatakse FCM-i tunnuse seos. Samas seadmes uus kasutaja ei saa teise konto teavitusi.
- [ ] Sissetuleva kõne korral kuvatakse helisemisolek; kõne vastuvõtmine ja tagasilükkamine toimuvad serveripoolse `call_id` kaudu, mitte üksnes ekraani avamisega.
- [ ] Kõne kahe konto vahel: heli, video, mikrofoni väljalülitamine, lõpetamine ja korduskõne.
- [ ] Tõuketeavituse ikoon on loetav nii heleda kui ka tumeda teemaga ning Android 13+ korral on teavituste luba olemas.

## Kvaliteet, turvalisus ja väljalase

- [ ] Gradle'i `testDebugUnitTest`, `lintDebug`, `assembleDebug` ja release bundle lõpetavad töö veatult.
- [ ] Eespool nimetatud stsenaariumides ei esine korduvaid `FATAL EXCEPTION`, `E/AudioManager`, `E/ExoPlayer` ega `FirebaseApp initialization unsuccessful` teateid.
- [ ] WebView blokeerib kõrvalised skeemid; HTTPS-poliitika ja piiratud ulatusega sild (scoped bridge) toimivad.
- [ ] `versionCode` on unikaalne, Androidi target API vastab Google Play nõuetele.
- [ ] Otse levitatava APK allkirjastamiseks kasutatakse kehtivat rakenduse allkirjastamisvõtit; võti ei ole ZIP-failis ega avaldatud repositooriumis. Google Play jaoks kontrollitakse upload key'd eraldi.
- [ ] Google Play: Data Safety, kasutajate loodud sisu (UGC), kaebused, blokeerimine, konto kustutamine, maksed, poliitikad ja kontaktid vastavad tootele.

## Vestlused ja klaviatuur

- [ ] Pikast vestluste loendist saab kerida viimase elemendini; sõprade otsing kuvab kõik vasted.
- [ ] Tühja loendi või puuduva vestluspartneri korral ei kuvata loendi asemel tühja vestlust.
- [ ] Vestluse avamine, tagasiliikumine jaotisse „Vestlused”, süsteemi Tagasi-nupp ning avamine tõuketeavitusest või alumisest menüüst toimivad.
- [ ] Laiustel 320–412 dp ja avatud klaviatuuriga on sisestusväli ning saatmisnupp kasutatavad; pikk vestluse ajalugu kerib iseseisvalt.
- [ ] Kontrollitud on hele, tume ja talvine teema, ekraani pööramine, manused, häälsõnumid, salajane vestlus ja kõned.

## Varasematest versioonidest säilitatud turva- ja regressioonikontrollid

- [ ] Vestlustes ja postitustes on kontrollitud ühe või mitme manuse valimist süsteemi failihaldurist, galeriist ja pilveteenuse pakkujalt; tühistamine ning uuesti valimine toimivad.
- [ ] Selgesõnalise lugemisloa (read grant) puudumisel, rakenduse enda pakkuja URI korral või teisele lehele liikumisel ei edastata tulemust WebView'le; korrektsed manused ei lähe kaduma.
- [ ] Teisele seadmele üleviimisel ei taastata kohalikku seanssi ega tunnuseid; sisse tuleb logida uuesti.
- [ ] Füüsilisel seadmel on kinnitatud FCM-i tunnuse saamine ja tõuketeavituste kohaletoimetamine; Firebase Installationsi HTTP 400 viga on uuritud (vaata [FCM-i liideselepingut ja tõrkeotsingut](BACKEND_FCM_CONTRACT_ET.md)).
- [ ] OSV aruanne lahendatud käitusaegsete sõltuvuste kohta on saadud ilma vigade ja vasteteta; eraldi on kontrollitud järgu pluginaid, veebisaiti, natiivteeke ning muid komponente väljaspool OSV ulatust.
- [ ] AAB allkirjastaja SHA-256 vastab usaldatud sertifikaadile; APK uuendatakse eelmise stabiilse versiooni peale sama võtme ja suurema versiooninumbriga.
- [ ] Haru main on kaitstud, väljalaske töövoog on kontrollitud ning privaatvõtmest ja paroolist on olemas kaitstud varukoopia.
- [ ] Uuel APK-l on oma VirusTotali aruanne ja käitumisanalüüs; teiste APK-de aruandeid ei kasutata uuesti.

## Versiooni 3.5.0 lisakontrollid

Vaata [versiooni 3.5.0 fikseeritud tulemusi](ANDROID_3_5_0_ET.md). 26. detsembril 2026 kinnitas omanik füüsilisel Androidi seadmel eduka teavituste registreerimise, tegelike teavituste saamise ja videokõnede toimimise. See on omaniku teatatud põhitaseme vastuvõtutest; allolevad täiendavad märkeruudud jäävad täitmata kuni iga stsenaariumi eraldi kontrollimiseni.

- [ ] „Veel” → „Tugi”: RU / ET / EN, meilirakendusega ja ilma selleta; adressaat ja kopeeritav aadress on `info@lesv.online`. Kirja ei ole vaja saata.
- [ ] Töötaval veebisaidil sisaldab tõuketeavituste registreerimise või registreeringu eemaldamise CSRF-vastus praeguse konto arvulist `user_id` väärtust; klient ei saada serverile enda väidetud `user_id` väärtust. Kontrollitud on tavapärane sisse- ja väljalogimine, kiire vahetus kahe testkonto vahel ning viivitusega registreerimise ja eemaldamise vastused; uus konto ei saa vanu teavitusi.
- [ ] Kinnitatud on tegelik tõuketeavituste kohaletoimetamine töötava Firebase'i projektiga (avatud rakendus, taust, suletud Activity, lukustatud ekraan), sealhulgas kõne tühistamine. Firebase Installationsi vigu ja tegeliku serveri andmevormingu ühilduvust on eraldi kontrollitud, sealhulgas sõnumites saaja tunnust; eelmise konto teavitused ei tohi pärast seansi vahetust ilmuda.
- [ ] Füüsilisel seadmel on kontrollitud tavalisi heli- ja videokõnesid, varem antud lube, osalist keeldumist, tühistamist ja uut katset, teisele lehele liikumist süsteemse loapäringu ajal ning Activity taastamist. Vana päring ei saa uue päringu tulemust ega aktiveeru pärast lehelt lahkumist.

## APK kohustuslik avaldamiseelne heakskiit

- [ ] `signed release candidate` on täielikult läbitud, sertifikaat vastab usaldatud originaalile ning versionCode kasvab monotoonselt.
- [ ] SHA256SUMS on kontrollitud, veebisaidi ja GitHubi APK-d kattuvad bait-baidilt.
- [ ] Kontrollitud on ühendatud manifest, sõltuvused, võrgukäitumine ja konkreetne APK; turvaaruanne on fikseeritud.
- [ ] Google Play Protect ei blokeeri kontrollitud väljalaset testseadmetel; eksliku blokeeringu korral on saadud vaideotsus. Kaitset ei ole välja lülitatud.
- [ ] Pärast heakskiitu avaldatakse väljalase käsitsi, versioon ja aruanne on sisestatud halduspaneeli.
