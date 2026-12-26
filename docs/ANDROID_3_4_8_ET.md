# LESKOV Android 3.4.8 — kandidaat (versionCode 16)

[Русский](ANDROID_3_4_8_RU.md) · [English](ANDROID_3_4_8_EN.md) · Eesti

Paigaldada manuste ja video pausi serveriparandused eraldi. Kontrollida algsete failide SHA-256 enne rakendamist. Android kasutab saidi algset kujundust eraldi paigutuspiirangutega ega muuda rakenduse identifikaatorit, allkirjastamisvõtmeid ega õigusi.

## Vastuvõtukontroll nutitelefonis

- Uuendamine versioonilt 3.4.7 seanssi kaotamata, sama allkirjastamisvõtmega.
- Pikk vestlus: kerimine vestlusajaloos nii avatud kui ka suletud klaviatuuriga; ekraani pööramine, hele ja tume teema, talverežiim.
- Pikad manusenimed ja eemaldamisrist mahuvad ära; valida fail ja 1/2/10 fotot; eemaldada fail fotodest sõltumatult ning vastupidi; valida sama foto uuesti. Saatmisel ei kuvata valesid 0% edenemisribasid, viga jääb nähtavaks. Kontrollida tegelikku kättesaamist vestluspartneri poolt ja korduskatset pärast võrguviga.
- Foto avab võimaluse korral süsteemi Photo Pickeri; vanematel seadmetel võib kasutada dokumendivalija varulahendust. Kontrollida URI õigusi, tühistamist ja lehelt lahkumist.
- Teavitused: tavaline, isiklik, meedia, lukustuskuva; ikoon on Androidi süsteemireeglite järgi ühevärviline, suur logo on originaal ning saatja avatar kuvatakse olemasolu korral.
- Talve- ja pühaderežiimi nupud asuvad avalehel madalamal; talverežiimi nupp asub ka teistel lehtedel madalamal ega kata elemente; video pausimärk on tumedas teemas gradiendiga nupul tume, hele teema jääb muutmata.
- CI, allkirjastatud kandidaat, APK/AAB SHA-256 ja sertifikaadid, OSV, VirusTotal just uue APK kohta, Play Protect. Mitte avaldada ilma kinnituseta.
