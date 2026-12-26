# LESKOV Android 3.2 — parandused Samsungi testimise põhjal

[English](LESKOV_3_2_CHANGES_EN.md) · [Russian](LESKOV_3_2_CHANGES_RU.md) · **Estonian**

## Muudatused lähtekoodis

1. WebView: väikestel ekraanidel on veebilehe kasutajaliidest vähendatud kohanduva CSS-i ja vaateava/mastaabi õigete seadete abil. textZoom=90%; kõiki lehti, vorme ja hüpikaknaid tuleb seadmes kontrollida. Kasutaja saab mastaapi žestiga käsitsi muuta.
2. Alumise navigeerimise kohalt eemaldati dubleeriv native-**minipaneel**. Peamine nähtav pleier on veebilehe originaalpleier. Media3 jääb teenuseks, millega viiakse toetatud HTTPS-helivoog taustale ja juhitakse seda lukustatud ekraanilt. Veebipleieri indikaatorite täielik sünkroniseerimine Media3-ga PHP-dokumendi vahetamisel nõuab kooskõlastatud serveri API-t: ilma testimiseta ei tohi seda stsenaariumi täielikult lahendatuks kuulutada.
3. Loo andmete edastamine: veebilehe Media Sessionist või DOM-ist loetakse pealkiri, esitaja ning esimene sobiv kaanepilt. Native-teenustele edastatakse ainult HTTPS-kaanepilte domeenilt lesv.online. Varasem WebView teavitus kasutab lukustuskuva jaoks Android MediaSessionit/MediaStyle'i ning laadib kaanepildi turvaliselt alla, rakendades mahu- ja ajapiiranguid. Android 13+ süsteemides valib teavituse kujunduse operatsioonisüsteem ise.
4. Alumine navigeerimispaneel: kompaktsemad sildid; „Profiil“ ei tohiks süsteemi tavalise kirjasuuruse juures ära lõigatud olla.
5. Paigaldus- ja käivituskuva ikoonid: LESKOVi originaalmärk on valgel taustal väiksem, kusjuures joonist ennast ei ole muudetud.
6. Veebi Push-teavituste seadete lehed: nupp „Luba Push“ suunatakse turvalisse native-silda, brauseri Push-teavituste puudumise kohta esitatav teade on täpsustatud. **Tegelik FCM ei ole veel võimalik ilma Firebase'i konfiguratsiooni ja serveripoolse kohaletoimetamiseta**.
7. Robolectricu test: parandati ekslik ootus, et juba avatud avaleht laaditakse uuesti. Testid tuleb API 36 puhul käivitada JDK 21-ga.
8. GitHub Actions: SDK action v4; JDK21; lint-kontroll tehakse ka testide ebaõnnestumisel.

## Vajalikud toimingud PHP-veebilehel

LESKOV_SERVER_CALLS_PATCH.py arhiiv on eraldi. Vana arhiivikoodi analüüs näitas, et `feed.php`, `search.php`, `discover.php`, `notifications.php` ei lisa olemasolevaid `app_calls_global_html()`/`cms_calls_assets()` komponente. Skript lisab olemasoleva serverikomponendi ainult autentitud kasutajatele. See EI käivitu iseseisvalt ega ASENDA praeguse serverikoodi kontrollimist. Käivita see esmalt testkeskkonnas (staging), varukoopiaga, seejärel kontrolli tegelikke sissetulevaid kõnesid teiselt kontolt.

## Koostu testimine

GitHubi jaoks: paki PATCH praeguse `~/Projects/leskov-android` sisu peale lahti, käivita `git add -A && git commit && git push`. Kontrolli jaotises `Actions` toiminguid `assembleDebug`, `testDebugUnitTest`, `lintDebug` ning laadi alla uus `LESKOV-Android-debug-APK`.

**Tähtis:** uuest CI-koostust pärineval APK-l võib olla erinev debug-allkiri. Kui Android ei luba vana testpaigaldust uuendada, eemalda vana versioon enne uue paigaldamist (APK kohalikud andmed kustutatakse; serveris olevaid kontoandmeid säilitatakse).

Ühtegi muudatust ei ole siin Androidis käivitamise teel kontrollitud: staatiline kontroll ei asenda kompileerimist ega tegelikke teste. Versioon on valmis **uuesti kompileerimiseks ja testimiseks**, mitte Google Plays avaldamiseks.
