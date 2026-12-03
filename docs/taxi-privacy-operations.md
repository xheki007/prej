# Privatësia, kushtet dhe fshirja — zbatimi para publikimit

Përditësuar më 03.12.2026. Pronari ka autorizuar përgatitjen dhe publikimin e PREJ Taxi Rider (`com.prejtaxi.rider`) dhe PREJ Taxi Driver (`com.prejtaxi.driver`). Kjo detyrë përgatit skedarët corporate për shqyrtimin dhe publikimin nga root; nuk kryen deploy, push ose merge. Teksti publik hyn në fuqi nga publikimi i tij, para release-it të aplikacioneve. Një faqe pa shenjën draft nuk është provë se detyrimet operative janë zbatuar.

## Qasja dhe skedarët

U ruajt gjeneratori ekzistues statik pa JavaScript, formular, analytics ose shërbim të ri. U shtua `/taxi/terms/` krahas privacy, delete-account dhe support; secila ka SQ, EN dhe DE, gjithsej 12 faqe. Emrat e aplikacioneve janë identikë në tri gjuhët. Ky është zgjerim i modelit të miratuar të faqeve statike; nuk kërkon backend për faqet publike.

Burimet e redaktimit janë `i18n/taxi-{sq,en,de}.json` dhe `scripts/taxi_pages.py`; HTML nën `taxi/` gjenerohet. Gjeneratori ruan navigimin reciprok, canonical/hreflang, kontaktin publik ekzistues, escape të tekstit dhe referenca HTTPS pa kredenciale. CNAME, faqet kryesore të kompanisë dhe kodi i aplikacioneve nuk ndryshohen nga kjo detyrë.

Plani i zbatimit brenda këtij fushëveprimi:

1. Teste për 12 rrugë, identitetin e saktë, mungesën e draft/noindex, kërkesën e përbashkët Rider/Driver, lidhjet, escape dhe skanimin e kredencialeve. U vëzhguan dështimet para ndryshimit.
2. Përmbajtje SQ/EN/DE dhe Terms, duke ndarë faktet e provuara nga zotimet që duhen zbatuar para release-it.
3. Gjenerim i pastër e determinist, suite e plotë corporate dhe shqyrtim i ndryshimeve të lejuara.
4. Root shqyrton tekstet, zbaton portat operative dhe publikon; pastaj verifikon HTTPS/GET për URL-të finale dhe lidhjet nga aplikacionet reale.

## Çfarë duhet zbatuar ose provuar para se tekstet të quhen përfundimtare

| Fusha | Fakt i njohur | Veprimi / prova që mbetet |
|---|---|---|
| Kërkesa in-app dhe erasure | Backend-i është provuar lokalisht sipas pronarit të tij; kontrata mbulon një llogari në të dy aplikacionet | Root vendos versionin e shqyrtuar dhe provon marrjen/statusin në deployment-in real. Native verifikon rrugën nga profili në të dy kandidatët. Marrja e kërkesës nuk quhet fshirje. |
| Emaili publik | `ferizixhevdet@gmail.com` është kontakti ekzistues. Faqja ka mailto dhe model manual që mund të dërgohet nga Gmail ose një shërbim tjetër | Cakto përgjegjësinë e inbox-it, regjistrimin e datës së marrjes, ndjekjen e afateve, trajtimin e mungesës së qasjes në numër dhe mënyrën proporcionale të verifikimit. Testet e HTML nuk provojnë dorëzim emaili ose përgjigje personeli. |
| Ofruesit / transferimet | Inventari i 03.12.2026 mbështet rolet e Google Maps/Places/Geocoding/Routes, Twilio Verify, Expo/FCM, ngrok dhe hostit PREJ. Faqet përdorin GitHub Pages; emaili përdor Gmail | Konfirmo marrëveshjet, rolet, rajonet dhe bazën/masat e transferimit jashtë Kosovës. Referencat e privatësisë së ofruesve nuk janë provë se PREJ ka lidhur një marrëveshje ose konfiguruar një rajon të caktuar. Nëse kjo nuk dokumentohet, politika nuk certifikohet si plotësisht e zbatuar. |
| Fshirja te procesorët | Çaktivizimi i token-it PREJ nuk provon fshirje te FCM/Expo; skadimi i OTP-së nuk provon fshirje te Twilio | Dokumento kërkesën reale, referencën dhe rezultatin për procesorët përkatës. Mbaj hapur rastet pa provë. Mos përdor një flamur manual si konfirmim të fshirjes. |
| Afatet jo-financiare | TTL/skadimet ekzistuese nuk provojnë purge periodik; inventari nuk gjeti planifikim për çdo kategori | Përcakto dhe zbato kriteret/afatet për GPS, historik jo financiar, aplikime/dokumente shoferi, OTP/sesione, njoftime dhe log-e. Propozimet 30/90 ditë të inventarit nuk janë afate të miratuara ose të zbatuara nga ky tekst. |
| Backup dhe rikthimi | Inventari aktual gjeti arkiva/log-e më të vjetra se 30 ditë; provat historike të restore-it janë sintetike | Zbato kontrollin e qasjes, politikën e arkivave, rotacionin dhe riaplikimin e evidencës së fshirjes para rihapjes së një restore-i. Verifiko mbrojtjen, kopjen e pavarur dhe provën e rikuperimit. Mos fshi arkiva ekzistuese pa procedurë dhe kopje zëvendësuese të verifikuar. |
| Ruajtja financiare | Afatet 6/10-vjeçare janë të bazuara në kategoritë ligjore më poshtë | Lidh çdo rekord me kategorinë, bazën, fillimin e afatit dhe kufizimin e qasjes. Regjistrat e përbashkët, pronësia biznesore dhe pretendimet ligjore kërkojnë shqyrtim të veçantë. Mbajtja e një fature nuk justifikon gjithë GPS-in. |
| AAB-të dhe transparenca | Emrat dhe paketat e reja janë të përcaktuara; inventari i mëparshëm i SDK-ve i përket artefakteve historike | Verifiko SDK-të, Maps, SMS/push, background location dhe ndalimin offline në artefaktet e reja. Deklarimet Data safety duhet të përputhen me versionin e dorëzuar. |
| Publikimi i faqeve | Auditi i 03.12.2026 gjeti privacy/delete-account 404; root zotëron publikimin | Pas merge/deploy, verifiko GET 200, përmbajtjen dhe navigimin për 12 rrugët, Gmail fallback, identitetin e aplikacioneve dhe Terms URL të Google Play. Mos dorëzo URL të papublikuara. |

Nuk premtohen: purge automatik i përgjithshëm 30/90 ditë; fshirje e menjëhershme e çdo backup-i ose kopjeje te ofruesit; afat specifik ngrok/Twilio/FCM për llogarinë pa prova; enkriptim i arkivave, vendndodhje vetëm në Kosovë, kontrata ndërkombëtare, uptime apo dorëzim SMS/push i paprovuar. Politika përdor qëllime dhe kritere ruajtjeje; objektivi 30-ditor i erasure është veçmas një zotim operacional i miratuar që duhet përmbushur.

## Kanali i kërkesës dhe fushëveprimi

Faqja nuk mbledh numrin e telefonit në një formular web dhe nuk e dërgon atë në një endpoint. Butoni hap një draft emaili; përdoruesi e plotëson dhe e dërgon. Modeli manual punon pa JavaScript ose klient të parazgjedhur emaili. Njoftimi i privatësisë shpjegon se Google Gmail përpunon korrespondencën, ndërsa GitHub Pages merr të dhëna të zakonshme lidhjeje për shërbimin e faqeve.

Kërko vetëm aplikacionin e përdorur, telefonin e llogarisë dhe qëllimin e kërkesës. Mos kërko fjalëkalime, kode OTP, fotografi dokumentesh ose karta pagese në email. Adresa e dërguesit nuk provon pronësinë e telefonit. Verifiko përmes procesit të kontrolluar; mos kërko t’i përcillet personelit kodi i hyrjes.

Kërkesa in-app fshin **llogarinë e përbashkët në të dy aplikacionet**, jo vetëm rolin Rider ose Driver. Emaili mund të përdoret edhe për qasje, korrigjim ose kërkesa për të dhëna të caktuara. Ndarja e roleve nuk duhet të fshijë të dhënat e një subjekti tjetër. Udhëtimet aktive, pagesat e pazgjidhura, pronësia e biznesit, dokumentet e përbashkëta dhe ndalimet konkrete ligjore trajtohen në shqyrtim; nuk shënohen si përfunduar nga një deaktivizim hyrjeje.

## Afati ligjor i përgjigjes kundrejt objektivit operacional

Sipas [Ligjit 06/L-082, neni 11(3)–(4)](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=18616&lang=sq), informacioni për veprimin jepet pa vonesë të panevojshme dhe brenda **një muaji kalendarik nga marrja e kërkesës**. Regjistro datën reale të marrjes; mos e barazo muajin kalendarik me 30 ditë. Verifikimi i identitetit nuk e rinis afatin. Kërko menjëherë informacionin shtesë proporcional kur nevojitet.

Zgjatja deri në dy muaj të tjerë zbatohet vetëm kur e justifikon kompleksiteti ose numri i kërkesave. Arsyet dhe njoftimi duhen dhënë brenda muajit të parë. Nëse nuk veprohet, brenda atij afati njoftohen arsyet dhe e drejta për ankesë te [Agjencia për Informim dhe Privatësi](https://aip.rks-gov.net/) dhe mjet gjyqësor.

Objektivi i miratuar nga pronari më 15.11.2026 është fshirja e zakonshme pa vonesë të panevojshme dhe brenda **30 ditëve pas verifikimit**. Ai nuk zëvendëson ose shtyn përgjigjen ligjore dhe nuk lejon vonesë të panevojshme. Marrja, verifikimi, përgjigjja dhe përfundimi janë prova të ndryshme. Nuk konfirmohet fshirje e plotë kur procesorët, arkivat ose të dhënat e përjashtuara mbeten pa trajtim të dokumentuar.

## Financat — kategori, jo gjithë llogaria

Burimi i kontrollit financiar: `prej-platform/docs/google-play/kosovo-financial-retention.md`, verifikuar në burime zyrtare më 16.11.2026. Politika nuk zgjedh një afat arbitrar për gjithë llogarinë.

| Kategoria reale | Minimumi dhe fillimi | Burimi |
|---|---|---|
| Regjistrat tatimorë | 6 vjet pas periudhës përkatëse | [08/L-257, 6(3.1)](https://gzk.rks-gov.net/ActDetail.aspx?ActID=85269) |
| Faturat/kuponët sipas TVSH-së | 6 vjet nga 1 janari pas vitit të momentit tatimor | [05/L-037, 56–57](https://gzk.rks-gov.net/ActDetail.aspx?ActID=11015) |
| Ditari, libri kryesor, librat mbështetës kontabël | 10 vjet nga dita e fundit e vitit financiar | [06/L-032, 20(3)](https://gzk.rks-gov.net/ActDocumentDetail.aspx?ActID=16268) |
| Regjistrat për shërbime elektronike | 10 vjet pas periudhës përkatëse, vetëm kur klasifikimi vlen realisht | [08/L-257, 6(3.7)](https://gzk.rks-gov.net/ActDetail.aspx?ActID=85269) |

Për një faturë TVSH-je të vitit 2026, minimumi mbulon 01.01.2027–31.12.2032. Një PDF i taksisë nuk e bën transportin fizik shërbim elektronik dhe nuk certifikon fiskalizim. Ndarja PREJ/platformë–transportues ruhet edhe në Terms. Minimumi i skaduar nuk urdhëron fshirje verbërisht; çdo mbajtje shtesë kërkon arsye të dokumentuar. GPS-i i papërpunuar dhe gjithë profili nuk klasifikohen si libra kontabël.

Integriteti i dokumenteve/ledger-it, hash-et dhe gjurmueshmëria financiare ruhen. Qasja te origjinalet e mbajtura kufizohet për qëllimin ligjor; regjistrimi i afatit pa kontroll leximi nuk mjafton. Përjashtimi ligjor nga erasure dhe pretendimet ligjore trajtohen veçmas sipas nenit 16(3.2)/(3.5), jo si mbajtje pa afat për çdo të dhënë.

## Përmbajtja publike dhe kufijtë e Terms

Politika identifikon kontrolluesin, kategoritë e të dhënave, qëllimet dhe bazat e përpunimit, Rider foreground kundrejt Driver background location, marrësit, transferimet, kriteret e ruajtjes dhe të drejtat. Ligji 06/L-082 dhe faqja e AIP u rihapën në burimet zyrtare më 03.12.2026. Baza e shërbimit, interesat legjitime, detyrimi ligjor dhe pëlqimi opsional nuk përdoren si një pëlqim i përgjithshëm për çdo gjë.

Terms rregullojnë përdorimin e softuerit, llogarinë, sigurinë, pagesën aktuale cash, support-in dhe demo-n sintetike. Nuk u shpikën çmime, abonime, tarifa anulimi, zona/orare mbulimi, status licence, kontrata transporti, garanci disponueshmërie ose heqje dorë nga të drejta të detyrueshme. Nuk u vendos kufi arbitrar moshe ose juridiksion ekskluziv; çdo kriter konkret i përdorimit duhet të përputhet me konfigurimin, shërbimin dhe ligjin e zbatueshëm.

Demo është e dallueshme nga shërbimi real: llogari/udhëtime sintetike, pa rezervim real ose pagesë reale. Kjo nuk pohon se çdo screenshot apo çdo llogari është demo. Faqet nuk publikojnë kredenciale reviewer ose identifikues përdoruesish.

## Evidenca dhe verifikimi

- Faktet e procesorëve: `prej-platform/docs/google-play/privacy-provider-inventory-20261203.md`. MTL e Twilio është minimum, jo premtim purge në ditën 30. Expo receipt nuk provon lexim në pajisje. Google Maps disclosure i fundit nuk certifikon automatikisht SDK historike.
- Rruga e kërkesës: profili dhe komponentët `account-deletion` / `policy-links` të mobile u lexuan për përputhjen e udhëzimit; nuk u ndryshuan.
- Provat para ndryshimit: testet e reja dështuan për mungesën e Terms, emrat e vjetër dhe draft/noindex. Testet pas gjenerimit mbulojnë 12 faqe, lidhjet/metadata, emailin manual, identitetin, kategoritë, escape, gjenerimin determinist dhe modele të njohura kredencialesh. Skanimi nuk është garanci universale kundër çdo sekreti.
- Komandat: `.venv\Scripts\python.exe -X utf8 scripts/taxi_pages.py` dhe `.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v`. **Më 03.12.2026: gjenerimi i 12 faqeve kaloi; suite e plotë 32/32 teste kaloi; `git diff --check` për skedarët e kësaj detyre kaloi.**
- U hapën burimet zyrtare të lidhura për ligjin e privatësisë/AIP dhe Google, Firebase, Expo, Twilio, ngrok e GitHub. Për ngrok u lidh DPA e shërbimit, sepse privacy notice e faqes së marketingut nuk mbulon vetvetiu trafikun e klientit. Prania e një DPA-je publike nuk provon pranimin ose konfigurimin e saj për llogarinë PREJ.
- Nuk u krye publikim, email real, fshirje reale, deploy ose provë browser-rendering nga kjo detyrë. Root zotëron review dhe publikimin. URL-të duhet të verifikohen pas publikimit, sepse HTML lokal nuk provon shërbim publik.
