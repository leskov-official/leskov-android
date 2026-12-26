# LESKOV Android 3.3.1 serveriintegratsioon

Ajalooline dokumentatsioon · [English](README_EN.md) · [Русский](README_RU.md) · Eesti

> [!NOTE]
> Ajalooline juurutuskirje 4. novembrist 2026. Järgmisel päeval [kontrolliti FCM-i serveripoolset konfiguratsiooni](../docs/FIREBASE_3_4_1_STATUS_RU.md). Allpool on säilitatud algse kuupäeva seis. Versiooni 3.5.0 kehtiv integratsioonileping ja vajalikud kontrollid: [BACKEND_FCM_CONTRACT.md](../docs/BACKEND_FCM_CONTRACT.md).

Muudatused rakendati Linuxi serveris `/var/www/lesv.online` 4. novembril 2026.
Algsete failide koopiad asuvad veebijuurest väljaspool: `/home/lesvonline/leskov-backups/`.

Teise serveri korral käivita esmalt `patch --dry-run -p1 < site-integration.patch`
saidi juurkataloogis. Seejärel rakenda paik ja kopeeri `mobile_push.php` ning
`includes/mobile_push.php` saidi vastavatesse kataloogidesse. Ära asenda kogu
veebisaiti selle kataloogiga. Nõutud on PHP curl, openssl ja MySQL; seadmete tabel
luuakse esimesel päringul. Autoriseerimata päringud saavad vastuse 401;
registreeringu muutmiseks on vaja kehtivat seansi CSRF-tokenit.

Seadistatud:
- tokeni registreerimine/ümberseostamine praeguse kasutajaga ning eemaldamine väljalogimisel;
- Androidi registreeringu värskendamine kord päevas;
- FCM HTTP v1 sõnumite ja suhtlusvõrgustiku sündmuste jaoks, arvestades push-teavituste seadeid;
- teavitused ja nende tühistamine mõlema kõnemehhanismi jaoks;
- kõnede lühike TTL, aegunud ja tühistatud kõnede eiramine Androidis;
- mõlema kõnemehhanismi (messages ja profile) kõneaknad lehtedel feed, discover, search, gifts, notifications, saved, user, secret;
- profile-kõneakna sulgemine pärast vestluspartneri poolt kõne tühistamist;
- profiili külgpaneeli puudumine Androidi üldises voos.

Tegelikuks saatmiseks puudub projekti `leskov-b3863` serverivõti.
Paiguta teenusekonto JSON **väljapoole saidi kataloogi**:
`/etc/leskov/firebase-service-account.json`, lugemisõigusega ainult administraatorile
ja PHP-FPM-ile (näiteks root:www-data, 0640; kataloog 0750).
Teine võimalus on määrata PHP-FPM-i muutuja `GOOGLE_APPLICATION_CREDENTIALS`.
Kontol peab olema õigus `cloudmessaging.messages.create`, näiteks rolli
`roles/firebasecloudmessaging.admin` kaudu; Google Cloudis peab olema lubatud
Firebase Cloud Messaging API (v1). Ära lisa võtit GitHubi, APK-sse ega kirjavahetusse.

Ülejäänud kontrollideks on vaja juurdepääsu Firebase Console'ile ja telefonile:
konto õigused, API olek, saatmine tegelikule FCM-tokenile,
teavituste vastuvõtt taustal/lukustuskuval ning WebRTC-kõne vastuvõtmine.
Ülevaatekuva ekraanipildid ja edukas koostamine üksi teavituste kohalejõudmist ei kinnita.
