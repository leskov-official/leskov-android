# LESKOV Android 3.4.9 — ajalooline vastuvõtuplaan

[Русский](ANDROID_3_4_9_RU.md) · [English](ANDROID_3_4_9_EN.md) · Eesti

> [!NOTE]
> Allpool on säilitatud väljalaske-eelse kandidaadi kontrollimise plaan. LESKOV Android 3.4.9 avaldati varem stabiilse versioonina; enne avaliku väljalaskekirje, üleslaaditud failide ja vana avaliku sildi eemaldamist säilitas omanik algse annoteeritud sildi, hoidla Git-viited (refs), allkirjastatud APK/AAB, ülejäänud väljalaskefailid ja väljalaske metaandmed kinnises arhiivis. [3.4.9 ajalooline lähtekoodi commit](https://github.com/leskov-official/leskov-android/commit/100b41888bff32cbce3b3c5f0aa1eabd58123bd8) on fikseeritud; vana allkirjastatud APK avalik allalaadimine ja link varasemale sildile pole enam saadaval. Vastuvõtustsenaariumide loetelu määrab vajalikud kontrollid, kuid ei kinnita iseenesest nende tegemist füüsilistel seadmetel.

Alus: 3.4.8, versionCode 16. Uus versionCode 17 (veenduda, et seda pole kasutatud avaldatud APK-s). Package ID, sertifikaat, Firebase, õigused ja serveri API-d ei muutu.

## Muudatused

- WebView CSS seotakse ühise atribuudiga `data-leskov-native`, mitte lehe ega autentimisolekuga. Talverežiimi nupu vahe WebView alumisest servast on 12 CSS px; nähtava pühaderežiimi nupu korral 76 px, et need ei kattuks. Pühaderežiimi nupu vahe on 12 px. Säilivad tavapärased peitmisreeglid täisekraanirežiimides ja avatud modaalakende korral. Compose'i alumine riba asub väljaspool WebView'd.
- Serveriparandus `LESV_VIDEO_PAUSE_3_4_9` muudab ainult ühist CSS-i ja selle minimeeritud versiooni. Tavalise, manustatud, ümmarguse ja kataloogi videopleieri pausimärk saab tumeda joone tumedas ning süsteemi tumedas teemas. Heledat teemat, Play-nuppu, heli ega täisekraaninuppu ei muudeta. WebView sisaldab sama CSS-i kaitseks vanade vahemällu salvestatud stiilide eest.
- `leskov_application_icon.png` on algne `leskov-icon.png` ilma ümberkodeerimiseta. `android:icon` ja `android:roundIcon` viitavad sellele endiselt. FCM-i, tõuketeavituste ja süsteemi pleieri jaoks kasutatakse üht 24dp vektormärki; värviline pilt jääb väikesest ikoonist eraldi. Android määrab maski, süsteemi värvi ja paigutuse. Saatja avatar ja loo kaanepilt säilivad.
- README: uuendatud päis, arhitektuur, võimalused, lingid, versioon, väljalaskeprotsess ja turvalisus. Ei kinnitata litsentsi olemasolu, kui seda hoidlas ei ole.

## Vastuvõtukontroll seadmel

1. Rakendada serveriparandus pärast värske varukoopia tegemist, kontrollida SHA-256 ja avada sait uuendatud stiilidega.
2. CI: `assembleDebug`, `testDebugUnitTest`, `lintDebug`, brauserikontrollid. Pärast main-harru liitmist: allkirjastatud väljalaskekandidaat, APK/AAB, SHA-256, eelmise väljalaske sertifikaat, OSV, VirusTotal ja Play Protect. Mitte avaldada enne vastuvõttu.
3. Kontrollida uuendamist versioonilt 3.4.8 rakendust eemaldamata ja eraldi puhast installi. Võrrelda algset ikooni installijas pärast uuendust ja käivitajas; süsteemi maskid ja vahemälu võivad erineda.
4. Külaline ja kasutaja: avaleht, voog, otsing, vestlused, profiil, teavituskeskus, seaded ja avalikud profiilid. Kontrollida talverežiimi nuppu suletud/avatud olekus ja pühaderežiimi nupu korral, kerimisel, klaviatuuri kasutamisel, pööramisel ja modaalakendes; alumine riba ja juhtnupud ei tohi kattuda.
5. Esitada videoid avalehel, biograafias, voos, profiilis, otsingus, huvitava sisu jaotises, galeriis ja sõnumites. Kontrollida kesk-/alumisi juhtnuppe, mõlemat teemat ja süsteemiteemat, pausi, Play-nuppu ning täisekraanirežiimi. Saidi CSS ei juhi süsteemi ega kolmandate osapoolte videopleiereid.
6. Tõuketeavitused: tavasõnumid, salajased vestlused, sissetulevad kõned ja süsteemiteavitused avatud, taustal töötava ja suletud rakenduse korral. Kontrollida väikest monogrammi, avatari ja teksti vastavalt privaatsusseadetele ning vestlusesse navigeerimist. Meedia: kaanepilt, nupud, edenemisriba, lukustuskuva ja minimeeritud rakendus. Kontrollida Samsung One UI-d ja vähemalt üht muud Androidi kasutajaliidest/versiooni.
7. Regressioon: mitu fotot, valitud manuste kustutamine, pikad nimed, vestluse kerimine ja väljalogimisel heledalt teemalt külalise tumedale teemale naasmine.

Staatiliste ja brauseritestide läbimine ei võrdu tegeliku kontrolliga telefonis. Mitte kuulutada kandidaati stabiilseks enne loetletud etappide lõpuleviimist.
