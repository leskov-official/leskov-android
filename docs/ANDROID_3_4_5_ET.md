# LESKOV Android 3.4.5 — kasutajaliidese ja seansi lõpetamise parandused

[English](ANDROID_3_4_5_EN.md) · [Russian](ANDROID_3_4_5_RU.md) · **Estonian**

Väljalaskekandidaat. Baas: 3.4.4 (versionCode 12); uus versionCode 13. Application ID, SDK, Firebase, õigused, varunduspoliitika ja allkirjastamise parameetrid ei ole muutunud.

## Parandused

- Menüüst väljalogimine: esitatud arhiivis olev serveri auth.php versioon võtab vastu POST-päringu koos action=logout ja CSRF-iga. Varasem GET-päring ei lõpeta serveriseanssi. Klient tühistab esmalt FCM-tokeni tavapärasel viisil, saadab POST-päringu ja kontrollib, kas seansipäring tagastab 401 auth_required. Alles seejärel teatab klient edukast väljalogimisest, avab auth.php ja puhastab pärast lehe laadimist WebView ajaloo. Vea korral teatab klient, et kinnitus puudub. Korduv vajutus ja aktiivse kõne ajal väljalogimine on blokeeritud.
- Vestlused: vestluste loendil ja kirjavahetusel on eraldi alad; talvise valgusketi jaoks jäetakse ruumi üksnes selle olemasolul. Vestluspartneri kaart ja nupud on kompaktsemad, pikad nimed ja kirjeldused murtakse mitmele reale ning sõnumitel on eraldi kerimisala. Hõljuv pleier viiakse sisestusalast ülespoole, loomata teist helimootorit.
- Premium: paneel ja tausta tumendus katavad kogu WebView; kerimine toimub dialoogiaknas, mitte taustal. Esitusloend ja nupud jäävad kättesaadavaks, pilt on kompaktsem.
- Külalise jaotised, kuus vahekaarti ja menüü: veebilehe heleda/tumeda teema värvipalett, kontuurstiilis Materiali ikoonid, sisselogimisnupu värviüleminek, pikkade menüünimede reamurdmine ja kompaktsemad õigusaktide lingid. Olemasolev päritoluga piiratud sild jälgib data-theme väärtust; kasutaja veebilehe seadeid ei muudeta.
- Lähtekoodi kontroll, brauseri regressioonitestid ning väljalogimisstsenaariumide ja väljalaske identiteedi testid. Uued ViewModeli testid käivitatakse CI-s.

## Telefonis kontrollimine enne avaldamist

1. Paigalda allkirjastatud 3.4.5 versiooni 3.4.4 peale rakendust eemaldamata. Kontrolli räsi ja sertifikaati ning jäta Play Protect sisse lülitatuks. Hoiatuse korral peata levitamine ja uuri põhjust.
2. Logi sisse, ava „Veel“ ja kinnita väljalogimine. Pärast eduteadet ava profiil, vestlused ja voog, vajuta süsteemi tagasi-nuppu ning taaskäivita rakendus. Uuesti peab nõutama sisselogimist. Korda ilma võrguühenduseta: eduteadet ei tohi kuvada. Kontrolli dialoogi tühistamist.
3. Kontrolli sisse- ja väljalülitatud talveteemat, pikka vestluste loendit, pikki sõnumeid, salavestlusi, manuseid, hääl- ja videosõnumeid ning kerimist avatud klaviatuuriga, laiustel 320–412 dp, püst- ja rõhtpaigutuses.
4. Premium: ava, keri viimase looni, vaheta lugu, muuda esituspositsiooni, sulge ja ava uuesti. Kontrolli muusika jätkumist vahekaartide vahetamisel ja väljalülitatud ekraaniga.
5. Kontrolli külalise voogu/vestlusi/profiili, kasutustingimuste/privaatsuspoliitika linke, sisselogimist ja registreerimist, heledat/tumedat/automaatset teemat, RU/ET/EN, teksti ligipääsetavust ja navigeerimist.
6. Kontrolli tõelise Firebase'i konfiguratsiooniga push-teavitusi, kõnesid, meediat, väljalogimist ja uuesti sisselogimist. OSV sõltuvuste audit ja skannimine tuleb versioonile 3.4.5 uuesti teha; 3.4.4 aruanne ei kehti uue binaarfaili kohta.

## Piirangud

Kohalikud brauseritestid kasutavad DOM-testiandmeid, sealhulgas esitatud veebilehe arhiivist pärit CSS-i, mitte tegelikke kontosid. Täielikku Gradle'i kompileerimist, lint-kontrolli, Robolectricut, tegeliku serveri ja Android-seadme teste paiga ettevalmistamisel ei tehtud; need tuleb enne avaldamist lõpule viia. Ei väideta täielikku turvalisust, kõigi vigade puudumist ega uue versiooni Play Protecti kontrolli läbimist. Paiga rakendamine ei muuda serverit, ei avalda APK-d ega loe privaatvõtit.
