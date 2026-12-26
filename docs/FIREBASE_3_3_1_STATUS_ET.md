# LESKOV 3.3.1 — kontroll 4. novembril 2026

Ajalooline dokumentatsioon · [English](FIREBASE_3_3_1_STATUS_EN.md) · [Русский](FIREBASE_3_3_1_STATUS_RU.md) · Eesti

Androidi kood: c4a005d. GitHub Actions: https://github.com/leskov-official/leskov-android/actions/runs/41824617607

CI-logiga kinnitatud: saladus FIREBASE_ANDROID_CONFIG_BASE64 on olemas,
projekti leskov-b3863 konfiguratsioon koos paketiga com.aistudio.leskov.musix
läbib kontrolli; assembleDebug, testDebugUnitTest ja lintDebug lõpetati edukalt.
APK asub märgitud koostamise artefaktis LESKOV-Android-debug-APK.

Serveris läbiti PHP süntaksikontrollid; tabel mobile_push_devices on loodud
ja PHP-FPM-ile kättesaadav. Avalik mobile_push.php tagastab seansita 401 JSON-vastuse.
Serverifailide paika kontrolliti algsete failide koopiatel käsuga git apply --check.

Chromium/Playwright, vaateala 412×915, test-signaling-vastused ilma tegelike
kontode/kõnedeta: feed.php, discover.php, search.php — kõneakna kuvamine ja
keeldumise saatmine messages-kõne puhul; akna kuvamine ning sulgemine pärast teise poole tühistamist
profile-kõne puhul. JavaScripti vigu ei tuvastatud. See ei ole seadmete vahelise
tegeliku WebRTC ega FCM-i edastuse kontroll.

Jäänud on järgmised tööd: Firebase'i teenusekonto puudub; autoriseeritud juurdepääs
Firebase Console'ile puudub. Cloud Messaging API v1 ja IAM-i olekut ei ole kontrollitud.
FCM-i testi telefonis (taustal, lukustuskuval, pärast väljalogimist) ei ole tehtud.
Ühendamise üksikasjad: backend/README_RU.md.
