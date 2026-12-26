# 3.4.1 parandused telefoni ekraanipiltide põhjal

Ajalooline dokumentatsioon · [English](ANDROID_3_4_1_EN.md) · [Русский](ANDROID_3_4_1_RU.md) · Eesti

Ekraanipiltidel IMG_6330–6339 oli näha suurendatud veebiteksti, äralõigatud vahelehti, üleliigset taasesitusnuppu ja videokõne valesid mõõtmeid. Varasem ainult külaliselehtede kontroll neid stsenaariume ei hõlmanud.

## Muudatused

- WebView textZoom on taas 100%. Süsteemne fontScale ei korruta enam veebisaidi mõõtmeid. Käsitsi kahe sõrmega suurendamine säilib; juurlehel CSS zoom/transform atribuute ei rakendata.
- Kuus võrdset vahelehte mahuvad ekraanile horisontaalse kerimiseta: vahelehe kõrgus 50 dp, ikoon 20 dp, kompaktne silt. Navigeerimissiltide mastaap on piiratud 115%-ga; täisnimetus on TalkBackile kättesaadav. Muu natiivne kasutajaliides säilitab süsteemifondi.
- Eemaldati dubleeriv IME-padding ja varasemad üldised lehele sisestatud skriptid, mis muutsid profiile ning piirasid täisekraanil role=dialog elemente kaardi mõõtmetega.
- CSS kohandab eraldi pealkirju, vorme, seadete tabeleid, põhilist Premium-pleierit ning mõlema mootori sissetulevat ja aktiivset kõnet. Täisekraaniline taustakiht katab kogu WebView; keritav on ainult kaart. Kõne juhtnupud paigutuvad ümber kahe veeru piires.
- Androidi navigeerimisel käivitatakse veebisaidi tegelik `__leskovNavigateWithPlayer`. Sama veebiheli element, taasesituse asukoht, esitusjärjekord ja veebisaidi oma juhtnupud jäävad samasse dokumenti. Toetatud on veebisaidi enda navigeerimisajalugu.
- Eemaldati LeskovNativeAudioService/Media3, heli üleandmine Home-nupu vajutamisel või failide valimisel ning pleieri sisse lisatud nupp. Android MediaSession juhib algset veebipleierit ja kuvab süsteemse teavituse teist voogu esitamata.
- Kõne kuvamisel peidetakse alumine paneel; navigeerimine ja Back kaitsevad aktiivset kõnet dokumendi juhusliku hävimise eest.
- Tühistatud WebRTC PermissionRequest'i ei kasutata enam pärast süsteemidialoogist naasmist. Meediateenuse BroadcastReceiver registreeritakse eksplitsiitse lipuga; teenuse lõpetamisel puhastatakse selle olek ja peatamine ei käivita uut teenust.

## Firebase

Projekt `leskov-b3863` ja Android package `com.aistudio.leskov.musix` kattuvad esitatud konsooli ekraanipiltide ja kohaliku google-services.json failiga. APK konfiguratsioon jääb privaatseks ning GitHub Actions keeldub nüüd ilma selleta APK koostamisest.

Serveris oli 05.11.2026 kontrollimise ajal üks registreeritud seade, viimane registreerimine kell 18:03:48. Serveripoolseks saatmiseks vajalik teenusekonto võti puudus. Projekti olemasolu Firebase Console'is ja google-services.json fail APK-s ei asenda FCM HTTP v1 serveripoolset autoriseerimist.

- WebView nupp `[data-notifications-push-enable]` aktiveeritakse uuesti ja käivitab natiivse FCM-loa taotluse/registreerimise. Brauseri Web Push ei käivitu.
- Registreerimise vastust töödeldakse JSON-ina. Kasutajaliides eristab registreeritud seadet, APK konfiguratsiooni puudumist, Androidis loa andmisest keeldumist, FCM-tokeni viga, sisselogimise vajadust ja serverivõtme puudumist.
- Serveri otspunkt salvestab seadme ka enne võtme ühendamist ja tagastab `delivery_ready`. Muudatus rakendati kohalikus serveris; PHP süntaksit kontrolliti ja autoriseerimata päring saab endiselt vastuse 401.
- Saatmiseks on vaja projekti teenusekonto JSON-faili asukohas `/etc/leskov/firebase-service-account.json` või GOOGLE_APPLICATION_CREDENTIALS. Võti ei kuulu rakendusse ega GitHubi. Pärast võtme saamist tuleb kontrollida OAuth/FCM v1 ja teavituste jõudmist tegelikku seadmesse.

## Kontrollid

- Helisilla ja app shell'i võrguühenduseta testid: allikad, paus, metaandmed, kerimine, mõlema pleieri käsud, navigeerimine, kõne kaitse ja natiivse Push-nupu aktiveerimine.
- Tegelikud `player.min.js` ja `site.min.js` Chromiumis kohalike WAV-failidega: play/pause/resume/seek/next; rakendusest navigeerimine ja Back säilitavad **sama dokumendi ja sama edasi mängiva audio-elemendi**. Lisatud nupp puudub.
- Tegelikud kõnede märgendid failidest messages.php ja includes/calls.php ilma isikuandmeteta: 32 kombinatsiooni mõlemast mootorist, heledast/tumedast kujundusest ja püst-/rõhtpaigutusest. Nupud püsivad ekraani piires ega lõika teksti ära.
- Teavituskeskuse ja seadete tegelik märgendus sünteetiliste andmetega: laiused 320/360/412 px, lehe ja modaalakna piirid, Android Push-nupu taasaktiveerimine pärast selle keelamist brauseriskriptiga.
- Androidi testides kontrollitakse, et süsteemifondi 200% mastaabi korral on kõik kuus vahelehte nähtavad laiusega 320 dp nii vene kui ka eesti keeles.
- CI: assembleDebug, Robolectric, lintDebug. Täielik logi ja APK on vastava kommiti juures GitHub Actionsis kättesaadavad.

Brauseritestide kordamine: Playwright paigaldatakse projektist väljapoole; NODE_PATH osutab selle node_modules kaustale.

```bash
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_premium_player.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_call_layout.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_notifications_layout.cjs
NODE_PATH=/tmp/leskov-ui-check/node_modules node tools/check_mobile_layout.cjs
```

Edukas koostamine ja brauseri testkeskkonna läbimine ei tõenda kõigi Samsungi krahhide puudumist. Varasema krahhi täpse põhjuse kinnitamiseks on vaja Android logcat'i. Tegeliku WebRTC kontroll seadmete vahel, taasesitus lukustatud seadmel ja FCM-i edastus pärast serverivõtme ühendamist jäävad telefonis tehtavateks eraldi vastuvõtutestideks.
