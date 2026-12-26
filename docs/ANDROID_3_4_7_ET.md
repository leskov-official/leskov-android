# LESKOV Android 3.4.7 / versionCode 15 — väljalaskekandidaat

[Русский](ANDROID_3_4_7_RU.md) · [English](ANDROID_3_4_7_EN.md) · Eesti

- Vestlused kasutavad saidi algset kohanduvat paigutust ilma ainult Androidile mõeldud paneelide fikseerimise, loendi sunniviisilise peitmise, valgusketi suuruse muutmise ja pleieri ujuvnupu ümberpaigutamiseta. Ülejäänud lehtedel säilivad rakenduse senised stiilid.
- Uued tavalised tõukesõnumid: vestluspartneri otseaadress, nimi, tekst ja tegelik avatar olemasolu korral. Salajasi vestlusi ei avalikustata. Lukustuskuval kehtivad operatsioonisüsteemi privaatsusseaded.
- Süsteemi meediapleier saab metaandmetesse algse värvilise logo ja smallIcon-i ühevärvilise märgi; Android/One UI otsustavad, kuidas seda täpselt kuvatakse.
- Kui praegune konto on registreeritud, avab menüü „Veel” teavituskeskuse, vastasel juhul jääb alles teavituste ühendamise võimalus. Külalisrežiim ei muutu.
- Android säilitab kõik süsteemivalijast pärit unikaalsed URI-d; content URI, omaniku ja lugemisõiguse piiranguid ei leevendata. Tõuketeavituste loomiseks ja kõigi fotode kontrollimiseks on vajalik saidi eraldi PHP/JS-parandus.

- Kinnitatud väljalogimise või seansi lõppemise korral naasevad alumine riba, menüü ja süsteemiribad natiivsesse tumedasse teemasse; külalise heledat teemat puudutavaid teateid eiratakse. Ebaõnnestunud väljalogimise korral säilib konto teema. Pärast sisselogimist rakendatakse praeguse kasutaja teema. Saidi seadeid ei kirjutata üle.

- Installija ning rakenduse tavaline ja ümmargune ikoon kasutavad saidi algset 512×512 PNG-faili `images/icon-512x512.png` pilti muutmata. Vananenud kohanduvaid kihte manifestis enam ei määrata. Android/One UI võivad ikooni skaleerida, maskida või raamida ning uuendamisel kuvada juba paigaldatud versiooni ikooni. Kontrollida puhast installi ja uuendamist ilma töötavat profiili kontrollimise huvides kustutamata.

## Vastuvõtukontroll

Esmalt CI harus, seejärel liitmine, allkirjastatud kandidaat, SHA-256, eelmise väljalaske sertifikaat, OSV, VirusTotal ja Play Protect. Testkontol kontrollida mõlemat teemat, talverežiimi, vestlusloendit ja kerimist, klaviatuuri, 1/2/5/10 fotot, suurt failikogumit/viga ja korduskatset, PDF-faili, salajasi vestlusi, tõuketeavitusi avatud/suletud rakendusega, profiili avatariga ja ilma, külalist, õiguse andmist/tühistamist ning muusikat taustal. Mitte avaldada enne vastuvõttu. 3.4.6 APK ja selle kontrollitulemused ei asenda 3.4.7 kontrollimist.
