# Firebase: serveripoolse saatmise ühendamine, 05.11.2026

Ajalooline dokumentatsioon · [English](FIREBASE_3_4_1_STATUS_EN.md) · [Русский](FIREBASE_3_4_1_STATUS_RU.md) · Eesti

Kasutaja antud teenusekonto võti kontrolliti üle: projekt `leskov-b3863`, kehtiv privaatvõti. Võti paigaldati väljapoole veebijuurt: `/etc/leskov/firebase-service-account.json`, omanik root, grupp www-data, õigused 0640. PHP-kasutajale anti ACL-i abil ainult läbimisõigus kataloogis `/etc/leskov`. Võtme sisu ei lisatud repositooriumi, APK-sse ega logidesse.

Kontrollid tehti kasutajana www-data veebisaidi tegelike funktsioonidega:

- `app_mobile_push_delivery_ready()` → true.
- OAuthi pääsutokeni hankimine → edukas; tokenit ei väljastatud.
- FCM HTTP v1, `validate_only: true`, testteema → HTTP 200. Kontrolliti API juurdepääsu ja saatja õigusi sõnumit edastamata.
- Ainsa salvestatud seadme registreeringu kontroll → HTTP 404, `UNREGISTERED`. Kontrollimise ajal oli tabeli viimane registreering 05.11.2026 18:03:48. See token ei kehti enam.

Serveripoolne konfiguratsioon on ühendatud. Kontrolli lõpetamiseks telefonis tuleb avada rakendus 3.4.1, sisse logida ja vajutada „Veel” → „Teavitused”, seejärel kontrollida uuesti värsket registreeringut. Teavituse tegelikku kohalejõudmist telefonis selles etapis ei kinnitatud; testteavitusi ei saadetud.

Sõnumit edastamata valideerimise režiimi kirjeldab [FCM HTTP v1 API](https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages/send).
