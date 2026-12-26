# LESKOV Android 3.4.4 — turvalisus ja lõpliku väljalaske ettevalmistamine

[Русский](ANDROID_3_4_4_RU.md) · [English](ANDROID_3_4_4_EN.md) · Eesti

Versioon 3.4.4, versionCode 12. Säilitatud on `com.aistudio.leskov.musix`, Android 8.0+, target/compile SDK 36, Gradle 9.3.1, olemasolev väljalaskesertifikaat, GitHub Secrets'i nimed ja Firebase'i projekt. See on lõpliku väljalaske kandidaat, mitte väide seadmetel tehtud kontrollide lõpuleviimise kohta. Enne järgu loomist kontrollige, et versionCode 12 pole kasutatud teistes väljalasetes.

## Mis muutus

* WebView: failivalija aktsepteerib ainult `content://` URI-sid tuvastatud väliselt pakkujalt, millele Android on andnud selgesõnalise lugemisõiguse. Rakenduse enda, ühise UID, tundmatu pakkuja ja teise profiili (`user@authority`) URI-d lükatakse tagasi. Vigane mitme faili kogum lükatakse tervikuna tagasi. Varasem valimistoiming ei saa pärast uue dokumendi laadimist / URL-i muutmist tulemust edastada. Salvestusruumi õigusi pole lisatud ja Androidi kaitset pole tühistatud. Kasutatakse algseid WebChromeClienti filtreid; konkreetsete galeriide ja pilvefailihaldurite toimimist tuleb seadmetel kinnitada. `allowContentAccess` säilitatakse süsteemimanustega ühildumiseks; server peab kontrollima sisu, suurusi ja üleslaadimisõigusi. Saidi ja selle skriptide usaldustase vajab eraldi kontrolli.
* Varundamine: nii vanades kui ka uutes XML-failides on peamised ja device-protected salvestusalad välistatud; cloud-backup ja device-transfer välistavad kohalikud andmed. Serveris olevaid andmeid ei kustutata. Tegelik ülekande käitumine sõltub operatsioonisüsteemist/tootjast ja seda kontrollitakse eraldi.
* FCM: õige Firebase'i kliendi kontroll järgu loomisel, aegunud valmisolekuoleku lähtestamine tokeni vea korral, diagnostiline erindikategooria ilma tokeni/paroolita rakenduse enda logides. Oleku avaldamine on piiratud usaldatud lehega.
* CI: Node 24 Actions on uuendatud, PR CI ei laadi Firebase'i secret'it tavapärase sammuga; lisatud on turvakontrollid, transitiivsete Maven runtime-sõltuvuste eksport ja OSV. Turvateatise vaste või lõpetamata päringu korral allkirjastatud järgu loomine peatub; auditi artefakt on eraldi saadaval. AAB kontroll täiendab senist APK kontrolli. Automaatset avaldamist ei toimu.
* Vestlused: versiooni 3.4.3 muudatused on säilitatud; vestlusloendi, sõprade otsingu, vestluse ja klaviatuuri tõttu väiksema ekraani stsenaariume kontrolliti Chromiumis. Ilma kinnitatud uue veata CSS-i ümber ei kirjutatud.

## Firebase Installations — HTTP 400

Versiooni 3.4.3 VirusTotali aruandes tagastas projekti `leskov-b3863` Firebase Installationsi POST-päring koodi 400. See on vaatlus liivakastis, mitte tõend vea kohta kõigil seadmetel. Ilma vastuse sisu ja Firebase Console'i juurdepääsuta pole täpne põhjus teada.

1. Avage Firebase Console → Project settings → Your apps → Android. Veenduge, et valitud on just `com.aistudio.leskov.musix`, projekt `leskov-b3863` ja õige App ID. Lisage **olemasoleva** väljalaskesertifikaadi SHA-1/SHA-256, kui neid pole lisatud. Ärge looge teist võtit. Sõrmejäljed saadakse käsuga `keytool -list -v -keystore ~/.leskov-signing/leskov-release.p12 -alias leskov` (parool sisestatakse kohapeal).
2. Kontrollige API-võtme piiranguid ning Firebase Installations API kättesaadavust Google Cloud Console'is. Android application restriction'i puhul peavad package/SHA-1 olema õiged; ärge eemaldage piiranguid vajaduseta ega laiendage võtme õigusi mitteseotud API-dele. Vaadake https://firebase.google.com/docs/projects/api-keys ja https://firebase.google.com/support/guides/init-options.
3. Kui konfiguratsioon on tegelikult muutunud või vale, laadige oma projektist alla värske `google-services.json` ja asendage GitHub CLI kaudu ainult `FIREBASE_ANDROID_CONFIG_BASE64` (määrake kohaliku faili tee ise): `base64 -w 0 /path/to/google-services.json | gh secret set FIREBASE_ANDROID_CONFIG_BASE64 --repo leskov-official/leskov-android`. Ärge avaldage JSON-i ega tokeneid vestluses. Ärge muutke teisi Secrets'eid. Kui andmed on õiged, pole neid vaja muuta.
4. Pärast turvakontrolli avage lubatud testseadmel, kus Play Protect on sisse lülitatud, rakendus, logige testkontole sisse ja lubage teavitused. Vaadake kohalikust logist käsuga `adb logcat -d -s LeskovFCM FirebaseInstallations FirebaseMessaging` ainult veakategooriaid; enne logide edastamist eemaldage tokenid, isikuandmed ja võtmed. Kontrollige sõnumi tegelikku kohaletoimetamist foreground/background olekus ja pärast tavapärast sulgemist; ärge ajage Activity sulgemist segi operatsioonisüsteemi seadete kaudu sundpeatamisega.
5. Kui Play Protect blokeerib pärast auditit õiguspärase rakenduse, ärge lülitage kaitset välja, ärge muutke blokeeringu vältimiseks package ID-d või võtit ega avaldage APK-d. Ametlik vaie: https://support.google.com/googleplay/android-developer/contact/protectappeals.

## Väljalase

Pärast CI-d ja PR-i läbivaatamist liitke muudatused main-haruga. Käivitage `gh workflow run release.yml --ref main --repo leskov-official/leskov-android` ainult kontrollitud main-harust. Väljalase peab sisaldama LESKOV-3.4.4.apk/.aab, allkirjaaruandeid, SHA256SUMS.txt, apk-info.txt, source-commit.txt, release-dependencies.tsv ja osv-report.json. OSV hõlmab ainult Maven-moodulite kohta andmebaasis teadaolevaid kirjeid, mitte kogu koodi ega kõiki turvaauke. Tuvastatud turvaaukudega sõltuvusi tuleb uurida ja ohutult uuendada, seejärel korrata kontrolle. Ärge eemaldage kontrolli üksnes CI edukaks läbimiseks.

Võrrelge allkirja/räsi, kontrollige uut APK-d VirusTotalis (sh Behavior) ja läbige RELEASE_CHECKLIST_RU.md. Aruanne 0/60 puudutab ainult 3.4.3; 3.4.4 vajab oma aruannet. Pärast heakskiitu looge käsitsi GitHub Release v3.4.4 ja laadige sama kontrollitud fail saidi halduspaneeli. Kuni selle ajani on avalik levitamine välja lülitatud. Kui telefoni on paigaldatud vana debug-APK, on sellel teine sertifikaat; ühildumatute allkirjade korral pole otse uuendamine toetatud. Ärge eemaldage rakendust kohalike andmete kaotsimineku ohtu hindamata.

## Teostuse lingid

- Android: https://developer.android.com/privacy-and-security/risks/content-resolver
- Android: https://developer.android.com/identity/data/autobackup
- OSV: https://google.github.io/osv.dev/post-v1-querybatch/

## Piirangud

Parandus põhineb lähtekoodi arhiivil ja rakendatud versiooni 3.4.3 parandusel, mitte vahetul juurdepääsul praegusele GitHubile või Firebase Console'ile. Kohalikud Python/Node/PHP/Chromiumi testid ei asenda Gradle/Android lint-kontrolli, täielikku APK testimist ega saidi auditit. Võti, paroolid ja Firebase'i konfiguratsioon ei kuulu arhiivi. Ärge omistage järgu või allkirja põhjal staatust „turvaline”.
