# Firebase LESKOV — algne konfiguratsioon

Ajalooline dokumentatsioon · [English](FIREBASE_REQUIRED_EN.md) · [Русский](FIREBASE_REQUIRED_RU.md) · Eesti

> [!NOTE]
> Algse seadistuse kirje on säilitatud. Hilisem [kontroll 5. novembril 2026](FIREBASE_3_4_1_STATUS_RU.md) kinnitas serveripoolset konfiguratsiooni ilma tegeliku edastuseta. Kehtivad nõuded ja piirangud: [FCM-i integratsioonileping](BACKEND_FCM_CONTRACT.md) ja [3.5.0 kontroll](ANDROID_3_5_0_RU.md).

Registreeritud on projekt `leskov-b3863`, Androidi pakett `com.aistudio.leskov.musix`.
Omaniku antud fail `google-services.json` kontrolliti ja paigaldati kohapeal
asukohas `app/google-services.json`. Fail on Gitist välistatud. GitHub Actions kasutab
saladust `FIREBASE_ANDROID_CONFIG_BASE64`; staatiline valideerimine kontrollib projekti ja paketti.

Serveriintegratsioon lisati ja rakendati asukohas `/var/www/lesv.online`.
Failid, paik ja jäänud toimingud: [backend/README_RU.md](../backend/README_RU.md).

Kuni serveri teenusekonto ühendamise ja telefoni kontrollini ei ole
FCM-i terviklik edastus kinnitatud. Firebase Console'i ülevaade ei olnud
agendi keskkonnast autoriseeritult ligipääsetav; API/IAM-i seadeid ei kontrollitud.
