# Rakenduse täiustused ja väljalaske kontroll

[English](APP_POLISH_EN.md) · [Русский](APP_POLISH_RU.md) · [Eesti](APP_POLISH_ET.md)

> [!NOTE]
> Ajalooline arendusdokument. Allpool kirjeldatud muudatused, kontrollitulemused ja lõpetamata ülesanded kajastavad tolle töö ajal valitsenud keskkonda ja olukorda, mitte praegust väljalaset.

Muudatused säilitasid olemasoleva veebisaidi ja selle serveripoolsed funktsioonid. Natiivset rakendusekesta täiustati järgmiselt:

- Lehe veateade ei kao enam sündmuse progress=100 või onPageFinished korral. Uuesti proovimine avab algse aadressi koos otsingupäringu ja keelega, mitte Chromiumi sisemise vealehe.
- Puuduva võrguühenduse, serveri HTTP-vigade ja ebausaldusväärse sertifikaadi jaoks on eraldi olekud; tekstid on keeltes RU/ET/EN. TLS-kontrollid jäävad kohustuslikuks.
- WebView ajalugu salvestatakse Activity olekusse ja taastatakse selle uuesti loomisel. See ei säilita lõpetamata vormide sisu ega helivoogu pärast operatsioonisüsteemi poolt protsessi lõpetamist.
- Alumise navigeerimispaneeli tekstide suurust suurendati 8.8 sp-lt 11 sp-ni. Kitsal ekraanil saab paneeli kerida ning iga elemendi laius on vähemalt 64 dp. Toetatud on kaks tekstirida ja süsteemne kirjasuuruse suurendamine.
- Ebapiisava kõrguse korral saab veakuva kerida.
- WebView video toetab natiivset täisekraanirežiimi, süsteemiribade peitmist, Tagasi-nupuga väljumist ja akna vabastamist Activity sulgemisel.
- Kasutajaliidese oleku kogumine arvestab Activity elutsükliga. Seadete lugemisel tekkiva sisend-väljundvea korral kasutatakse vaikeväärtusi.
- Ebausaldusväärsed aadressid ei saa muuta navigeerimisolekut ega uuesti laadimise aadressi. User-Agent kasutab tegelikku järgu versiooni.
- Lisati vigade, uuesti proovimise ja usaldatud navigeerimisteede regressioonikontrollid. CI-sse lisati olemasolev heli üleandmise JS-liidese test.

## Valideerimine

Tollal käivitati kohalikult tools/validate_source.py (60 kontrolli), tools/test_audio_snapshot.js ja git diff --check. Kohalik Androidi järgu koostamine ei olnud võimalik, sest Gradle ja Android SDK puudusid. Ühendatud GitHubi integratsiooni kaudu kirjutamine lükati tagasi veaga HTTP 403 Resource not accessible by integration. Pull request'i ei loodud ja töövoogu ei käivitatud. Pärast lähtekoodi üleslaadimist tuli APK, Robolectric ja lint kontrollida töövoo android.yml abil.

## Lõpliku väljalaske tingimused

Edukas kompileerimine ei kinnita serveripoolsete stsenaariumide toimimist. Vastuvõtuks on vaja tegelikku Firebase'i konfiguratsiooni, juurutatud serveripoolset tõuketeavituste integratsiooni, teavituste jõudmise kontrollimist suletud rakendusse, kõnedeks kaht kontot ja kaht seadet, taasesitust lukustatud ekraanil ja võrgu vahetamisel, failide üleslaadimist, App Links'i kontrolli ning omaniku allkirjastatud release AAB-d. Neid stsenaariume tollases keskkonnas ei kinnitatud. Veebisaiti vaadati ühendatud brauseri kaudu; veebisaidi täielik serveripoolne lähtekood repositooriumis puudus.

Seadmel tuli lisaks kontrollida: täisekraanvideo → Tagasi → eelmine leht; kitsas ekraan 320/360 dp ja 200% kirjasuurus; laadimisviga → uuesti proovimine säilitatud päringuga; Activity uuesti loomine otsingulehel; muusika → navigeerimine → ekraani lukustamine. Rakenduse avaldamine poes ja tootmisserveri muudatused ei kuulunud selle PR-i ulatusse.
