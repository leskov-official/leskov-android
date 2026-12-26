# LESKOV Android 3.4.6 — kasutajaliidese täiendav viimistlus

[English](ANDROID_3_4_6_EN.md) · [Russian](ANDROID_3_4_6_RU.md) · **Estonian**

Baas: 3.4.5 koos CI kiirparandusega. versionCode 14, muutmata applicationId, minSdk 26, targetSdk 36, sertifikaat ja õigused. Väljalaskekandidaat, mitte valmis allkirjastatud APK.

- Tavalised vestlused: lühendatud kirjeldus (üks rida, täielik kirjeldus profiilil), kompaktne avatar, märgised, toimingud ja sisestusväli. Peaaegu kogu WebView laius on kirjavahetuse päralt. Loendil ja kirjavahetusel on oma kerimisalad. Valguskett asub sisu kohal ja selle kõrgust arvestatakse klaviatuuri tõttu akna vähenemisel. Vestluste serveriloogikas ei ole muudatusi.
- Fotod/failid: süsteemne ACTION_OPEN_DOCUMENT MIME-filtriga ja mitmikvalik ainult vastava välja jaoks. Töödeldakse Intent.data ja ClipData andmeid; HTTPS-päritolu, dokumendi põlvkonna, URI omaniku ja selgesõnalise lugemisõiguse (read grant) kontrollid jäävad alles. Täiendavaid õigusi ei ole. Lisati valitud fotode loendur ja valiku tühistamine; tegelik saatmine jääb veebilehe tavavormi ülesandeks. Valiku tühistamist ei loeta saatmiseks. Ebaturvalisest või tühjast valikutulemusest teatatakse selgelt.
- Väljalogimine: üks AlertDialog säilitab algse teksti ja mõõtmed; kinnitusnupu asemel kuvatakse serveri vastuseni indikaatorit. Serverile tehtav POST ja 401 kontroll on muutmata.
- Külaline: Avaleht, Otsing, Veel. Jaotises Veel puuduvad konto- ja teavitusseaded. Pärast sisselogimist taastuvad kõik kuus vahekaarti ja mõlemad menüüpunktid. Vahekaartide indeksid ei muutu.
- Premium: taust katab WebView, dialoogi kõrgust piirab ekraan, kuid lühikest sisu ei venitata kunstlikult; on üks kerimisala. Helielementi ei looda uuesti.

## Vastuvõtutestid

1. CI peab lõppema vigadeta; seejärel käivita harust main eraldi signed release candidate. Kontrolli APK/AAB SHA-256 kontrollsummasid, paketti, versionCode 14 ja OSV aruannet; võrdle sertifikaati versiooniga 3.4.5. Kontrolli uut APK-d VirusTotali ja Play Protectiga. Ära kasuta varasemate APK-de aruandeid.
2. Paigalda allkirjastatud 3.4.6 versiooni 3.4.5 peale rakendust eemaldamata. Kontrolli sisselogimist ja väljalogimist (kinnitamine, tühistamine, võrguühenduse katkemine), teise akna puudumist, kolme vahekaardiga külalisepaneeli taastumist ja kuue vahekaardi taastumist pärast sisselogimist. Kontrolli RU/ET/EN ning mõlemat teemat.
3. Kontrolli vestluste loendit ja kirjavahetust pika nime, biograafia, märgiste, 50+ sõnumi, uue sõnumi ja klaviatuuriga. Kontrolli sisse- ja väljalülitatud talverežiimi, kerimist, nuppe ja elementide kattumise puudumist.
4. Vali üks foto, neli fotot, tühista valik, eemalda valitud fotod, saada ja kontrolli teisel kontol kohaletoimetamist. Vali eraldi PDF ning lubatud heli-/videofailid. URI tagasilükkamisel või võrguvea korral peab kasutaja nägema põhjust; valikut ei tohi pidada edukaks saatmiseks. Kontrolli salavestlusi, häälsõnumeid, videoringe, kõnesid ja FCM-i.
5. Premium: 0/1/4/20 lugu, lõpuni kerimine, sulgemine, vahekaartide vahetamine, taustal taasesitamine. Kontrolli tegelikus Samsungi seadmes ja teises Android-seadmes.

Kohalikud testid kasutavad Chromiumi ja sünteetilist DOM-i, sealhulgas esitatud veebilehe arhiivist pärit CSS-i. Need ei kinnita manuste tegelikku kohaletoimetamist ega Androidi Documents UI tööd. Kotlin/Compose'i testid tuleb käivitada GitHub Actionsis (paiga ettevalmistamise keskkonnas puudub Android SDK).
