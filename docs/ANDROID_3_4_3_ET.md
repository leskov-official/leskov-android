# LESKOV Android 3.4.3 — väljalaskekandidaat

[Русский](ANDROID_3_4_3_RU.md) · [English](ANDROID_3_4_3_EN.md) · Eesti

Algversioon arhiivist: Gradle 3.4.2 / versionCode 10, README 3.4.1. Uueks numbriks valiti 3.4.3 / 11. Rakenduse identifikaator on säilitatud. Enne väljalaset kinnitage, et kood 11 on suurem kõigist varem avaldatud koodidest; kui ei ole, muutke kooskõlastatult Gradle'i, töövoogu, väljalaskekontrolli ja dokumentatsiooni.

## Vestlused

Failis `messages.php` väljastab sait `data-active-user`, vestlusloendi, eraldi sõprade otsingutulemused, `messageThread` ja `messageComposer`. Varasem kohandus eraldas kogu saadaoleva kõrguse üksnes vestlusloendile, kuigi otsing võib kuvada eraldi sõprade loendi; talvine CSS määrab konfliktse paigutuse. Uus stiil piirab lehe WebView mõõtmetega, võimaldab kerida kogu külgpaneeli ega sunni peidetud otsingutulemusi kuvama. Vestlus tuvastatakse thread/composer'i ja valitud kasutaja olemasolu põhjal. Kitsal ekraanil säilib võimalus kerida põhipaneeli sisestusväljani; vestlusajaloo kõrgus ei lange alla 96 CSS px. Compose'i alumine riba arvestab IME ja süsteemi siseveeristega. PHP autentimist, sõnumite privaatsust ega kõnede protokolli ei muudeta.

## Turvalisus ja Play Protect

Kuvatõmmis näitab pahatahtliku/võltsitud rakenduse blokeerimist, mitte üksnes Chrome'i tavapärast APK allalaadimise hoiatust. Täpne põhjus pole teada ilma APK enda, Google'i aruande ja järgu päritolu kontrollita. Lülitage vana APK avaldamine halduspaneelis välja. Ärge keelake Play Protecti ega muutke blokeeringu vältimiseks package ID-d/sertifikaati.

Lähtekood ja tavapärane CI ei võrdu konkreetse APK kontrollimisega. Kontrollige APK vastavust commit'ile, sertifikaadile, versioonidele, sõltuvustele, ühendatud AndroidManifestile, õigustele ja saidi käitumisele. Tehke viirustõrje-/dünaamiline audit ja esitage Google'ile vaie, kui ekslik tulemus on kinnitatud: https://support.google.com/googleplay/android-developer/contact/protectappeals. Ohu avastamisel kõrvaldada see, korrata auditit ja mitte avaldada enne probleemi lahendamist.

GitHubi järgul on nüüd allkirjastatud kandidaadi jaoks eraldi käsitsi käivitatav töövoog. GitHub ei taga APK viirustõrjekontrolli. Sertifikaat ja SHA-256 ei ole viirustõrjearuanne. Secret'ite juhised leiate README-st. Kui varasemad versioonid allkirjastati debug-võtmega, võib õigesti allkirjastatud väljalaske-APK-le uuendamine osutuda ühildumatuks; ärge lubage selliselt versioonilt otse uuendamist ilma võtit kontrollimata. Privaatvõtmeid ei tohi anda kolmandatele osapooltele.

## Pärast järgu loomist

1. Kontrollida GitHub Actionsi logisid, teste, lint-kontrolli, allkirja, SHA-256 ja lähtekoodi commit'i.
2. Teha vastuvõtuplaani kontrollid füüsilistel Android-seadmetel (sh Samsung, kui saadaval), tavapärase navigeerimise ja klaviatuuriga, kaitset välja lülitamata.
3. Fikseerida tegelikud turvakontrolli tulemused koos kuupäeva ja aruande lingiga. Kui aruannet ei ole, ei tohi APK-d kontrollituks märkida.
4. Alles pärast kontrollide läbimist luua GitHub Release sildiga v3.4.3 ja lisada APK ning SHA256SUMS; laadida saidile täpselt sama APK versiooniga 3.4.3, võrrelda automaatselt arvutatud SHA-256 ning seejärel lubada avaldamine.

## Selle paranduse ulatus

Arhiivis puuduvad tegelik APK, signing key, Firebase'i konfiguratsioon ja aktiivne saidiseanss. Kohalikud Python/Node/PHP ja Chromiumi kontrollid kontrollivad lähtekoodi ja isoleeritud stsenaariume. Täielik Gradle'i järk, Android lint, tegeliku allkirjastatud APK kontroll, FCM, Play Protect ja füüsiline seade nõuavad käivitamist omaniku keskkonnas. GitHubi kaughoidlat ei muudeta automaatselt.
