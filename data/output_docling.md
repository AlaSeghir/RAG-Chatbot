UPUTSTVO ZA UPOTREBU
1 stranica
PREGLED RADNOG PROSTORA
Nakon prijavljivanja,  bićete  preusmereni  na  glavnu stranicu  platforme. Ova stranica  omogućava  pristup  najčešćim funkcijama i postavkama praćenja, položaj objekta praćenja na mapi i dobiti detaljne informacije kao što su brzina, adresa, koordinate, istorija i još mnogo toga.
1. Meni
2. Navigaciona tabla
3. Kontrola mape
MENI
4. Administrativna tabla
5. Alatke
6. Podešavanje
7. Nalog
Meni se koristi za brzi pristup često korišćenim alatkama i postavkama. Takođe možete lako da promenite jezik tako što ćete kliknuti na zastavicu u gornjem desnom uglu. Proverite zasebne stranice korisničkog priručnika za alatke, instalaciju i moj nalog.
2 stranica
NAVIGACIONA TABLA
1. Kartica "Objekti " -prikaz svih uređaja i upravljanje njima
2. Kartica  " Događaji "  -istorija  događaja  i  obaveštenja  se  može  prikazati  (prekoračenje  brzine ,  geofence obaveštenje, baterija na izmaku itd.)
3. Kartica "Istorija " - prikaz detaljne istorije za svaki GPS uređaj, grafikon i, evidencija podataka
4. Pretraga -pronalaženje uređaja po imenu ili IMEI
5. Dodaj uređaj - dodaj nove GPS uređaje
6. Grupe -ime grupe i broj uređaja u toj grupi
7. Proširivanje grupe razvijanje ili skupljanje grupa
8. Polje za potvrdu vidljivost -uključuje ili isključuje vidljivost objekata na mapi
9. Informacije o objektu -ime uređaja, datum, vreme poslednje primljene lokacije, status na mreži/van mreže
10. Brzina - prikazuje trenutnu brzinu objekta
11. Uredi objekat -promeni ikonu uređaja, dodeli grupi, dodaj senzore i upravljaj njima, prati , postavke tačnosti i još mnogo toga.
TABLA SA DETALJIMA OBJEKTA
Ova tabla vam omogućava da vidite više informacija o objektu. Pojavljuje se kada izaberete objekat. Postoje 2 opcije: prikažite manje (standardno) i prikažite više.
U prikaži manje iskačuć em meniju videćete adresu, trajanje zaustavljanja, senzore. U Prikaži više iskačuć em meniju videćete dodatne informacije kao što su usluge, protokol itd.
3 stranica
KONTROLA MAPE
1. Režim celog ekrana - krije sve alate i prikazuje samo GPS uređaje u mapi
2. Promenite mapu - promenite mapu u prikaz ulica, satelitski prikaz i još mnogo toga
4 stranica
3. Zumiranje -uvećavanje i umanjivanje u mapi
4. Tikboks objekata - prikazivanje ili skrivanje objekata na mapi
5. Geofences tikboks -prikaži ili sakrij geofence u mapi
6. Rute tikboksa - prikazivanje ili skrivanje ruta na mapi
7. POI tikboks -prikaži ili sakrij POI u mapi
8. Prikaži imena -prikaži ili sakrij imena objekata iznad ikone na mapi
9. Prikaži repove -prikaži ili sakrij repove objekata na mapi (XXX)
ČLANSTVO
U prozoru za članstvo možete da pregledate plan pretplate, ograničenje uređaja, rok važenja i e -poštu naloga. Da biste nadogradili članstvo, kliknite na dugme "Promeni članstvo"
MOJE IKONE
Možete da otpremite sopstvene prilagođene ikone za GPS uređaje. Otpremljene ikone se mogu koristiti u objektima>Edit object->Icons
PROMENA LOZINKE
Da biste promenili lozinku, kliknite na dugme "Promeni lozinku" i bićete preusmereni u novi obrazac gde možete da promenite lozinku.
PODRŠK A
Ukoliko imate bilo kakvih poteškoća pri povezivanju uređaja ili imate pitanja, obratite se našem timu za podršku.
ODJAVITE SE
Kliknite na dugme "Odjavi se" da biste izašli sa platforme GPS servera.
KREIRANJE UREĐAJA
Da biste počeli sa kreiranjem i konfigurisanjem uređaja, na levoj tabli ispod kartice "Uređaji" izaberite ikonu "+".
No devices
5 stranica
Pojaviće se novi meni sa pitanjem da popuni te ime objekta i  IMEI. IMEI uređaja se može pronaći odštampan na nalepnici na uređaju.
Kada se detalji o objektima popune, izaberite opciju "Sačuvaj" i kreirani uređaj će se pojaviti na listi uređaja.
KONFIGURISANJE UREĐAJA
Većina GPS uređaja za praćenje se može konfigurisati pomoću niza SMS komandi. Najvažnije konfiguracije da bi server priznao uređaj za praćenje su IP adresa servera koji koristite, port uređaja, APN ime i korisničko ime i lozinka (ako to zahteva nosilac podataka) i v remenska zona, koja bi trebalo da bude podešena na UTC -0. Listu IP adresa našeg servera možete pronaći i na stranici podržanih tragača. Obavezno pogledajte korisnički priručnik određenog uređaja za komande za KONFIGURACIJU SMS -a. U nastavku se nalazi primer SMS komandi koje se koriste za Coban GT02A uređaje :
Timezone#e0# - Timezone settings (UTC-0)
Apn#APNname#APNusername#APNpassword# -APN detalji. Ako nema akreditiva za APN, može ostati prazan. Ip#138.201.205.20#6002# - IP adresa i konfiguracije portova.
Upload#10# - Interval otpremanja podataka (sekundi)
Kada uređaj bude konfigurisan, pojaviće se na mreži. Dozvolite serveru do 1 minuta da primi prvi paket podataka sa uređaja.
6 stranica
KREIRANJE UREĐAJA
Softver obezbeđuje alatku koja vam omogućava da konfigurišete GPS uređaj za praćenje za slanje podataka na server bez potrebe da ručno šaljete SMS poruke. Uređaji se mogu konfigurisati sa platforme koja je dizajnirana za prijem SMS poruka za konfiguracije IP, APN i portova. Tragači koji zahtevaju konfigurisanje određeno g softvera ne mogu se podesiti pomoću alatke za aktiviranje GPS uređaja. Takođe je potrebno da podesite SMS mrežni prolaz da biste slali SMS poruke radi konfiguracije. Pogledajte SMS d a biste počeli sa kreiranjem i konfigurisanjem uređaja, na levoj tabli u okviru kartice "Uređaji" izaberite ikonu "+".
Pojaviće se novi meni sa pitanjem da popuni ime objekta i IMEI. IMEI uređaja se može pronaći odštampan na nalepnici na uređaju. Kada se informacije popune, izaberite opciju "Aktiviranje GPS uređaja" i izaberite proizvođača uređaja i APN nosača podataka za SIM.
7 stranica
NAPOMENA : Uverite se da ste uneli broj telefona SIM kartice sa pozivom zemlje u detaljie objekta -> Advanced.
Ako postoje dodatne APN konfiguracije koje biste želeli da dodate ili dodatni proizvođači sa SMS komandama, postavke se nalaze na kartici administratorskog panela "Sadržaj".
8 stranica
AKTIVIRANJE GPS UREĐAJA
Sledeći meni prikazuje sve dostupne proizvođače i modele. Da biste dodali nove komande za drugog proizvođača, izaberite ikonu "+" u desnom uglu. Ili ako već postojeće komande proizvođača treba dodati/prilagoditi, u okviru "Radnje" izaberite ikonu zupčanik a.
U  okviru  menija  unesite  proizvođača  i  model  uređaja.  Za  SMS  komande  izaberite  ikonu  "+"  i  otkucajte  potrebnu komandu za konfigurisanje uređaja. Ako uređaj zahteva da se više komandi konfiguriše i određenim redosledom, ponovo pritisnite dugme "+", a biće dodata i druga linija za komande. Dodajte onoliko komandnih linija koliko je potrebno za uređaj. Redosled kojim će komande biti poslate je od vrha ka dnu.
Kada dodajete komande na listu, umesto da koristite stvarna APN imena i IP adrese, uključite promenljive , jer sistem automatski prepoznaje APN konfiguracije i IP adresu.
APN promenljive:
%APNNAME% Ovo je APN ime dobavljača podataka za SIM.
%APNUSERNAME%, %APNPASSWORD% - Ov o su korisnička imena i lozinke za APN. Ako nosilac podataka ne zahteva akreditive za prijavljivanje, sistem će ih ostaviti prazanim.
9 stranica
Promenljiva IP adrese:
%IP% - Sistem automatski unosi Vašu IP adresu servera u konfiguraciju.
Kada unesete detalje, izaberite opciju "Sačuvaj" i nedavno dodati proizvođač sa komandama biće dodat na listu.
APN KONFIGURACIJA
Svi SIM nosači podataka sa APN detaljima navedeni su u APN meniju za konfiguraciju. Da biste dodali dodatnog dobavljača, izaberite ikonu "+" sa desne strane menija. Ili ako APN konfiguracije treba da budu ispravne, u okviru "Radnje" izaberite ikonu zupčani k.
Prilikom kreiranja nove APN konfiguracije pojaviće se prozor sa pitanjem da unese ime nosača podataka, APN ime, APN korisničko ime i lozinku. Informacij e se moraju popuniti u skladu sa detaljima dobavljača.
10 stranica
Kada informacije budu popunjene, izaberite opciju "Sačuvaj" i nosač podataka sa AP N detaljima će biti dodat na listu.
Kako početi sa praćenjem?
· Idite na https://mt24w.mobilesolutions.rs/ i kreirajte svoj nalog besplatno.
· Dajte uređaju ime (na primer: "Aplikacija za praćenje")
· Kreirajte ID praćenja koji može da sadrži bilo koje znakove. (Ovaj ID praćenja će se koristiti za prijavljivanje u aplikaciju za praćenje).
11 stranica
· Preuzmite Tracker aplikaciju sa App Store-a/Android
· Prijavite se u aplikaciju Tracker pomoću ID -a tragača koji ste kreirali na Web platformi.
· Nakon prijavljivanja obavezno dozvolite pristup lokaciji.
· Idite  na  postavke aplikacije  i  pritisnite  prekidač  "Omogući  praćenje"  da  biste  započeli  praćenje.
Proverite w eb platformu. Za nekoliko minuta (u zavisnosti od frekvencije) videćete lokaciju telefona na mapi.
Kako se koristi sistem zadataka?
· Idite na https://mt24w.mobilesolutions.rs/ i prijavite se na nalog.
· Pritisnite alatke i izaberite stavku Zadaci.
12 stranica
· Izaberite uređaj kojem želite da dodelite zadatak.
· Popunite ostatak obrasca i kliknite na dugme Sačuvaj.
· Otvorite aplikaciju za praćenje i prijavite se.
· Idite na karticu "Zadaci" i tamo bi trebalo da vidite zadatke.
· Kliknite na zadatak da biste videli više detalja o njemu i kliknite na dugme "Prihvati" da biste započeli tok izabranog zadatka.
13 stranica
· Vratite se na listu zadataka da biste videli promenjeni status.
· Da biste označili zadatak kao dovršen, ponovo kliknite na njega i pritisnite dugme "Dovršeno".
Nabavite potpis i pritisnite dugme "Prosledi". Sada je zadatak označen kao dovršen.
Kako ćaskati sa aplikacijom Tracker sa Weba?
· Idite na https://mt24w.mobilesolutions.rs/ i prijavite se na nalog.
14 stranica
· Pritisnite ikonu za ćaskanje i izaberite uređaj sa kojem želite da ćaskate.
ILI
· Pritisnite tri tačke na uređaju i izaberite stavku Ćaskanje.
Kako ćaskati sa web platformom iz Tracker aplikacije?
· Otvorite aplikaciju za praćenje i prijavite se pomoću ID -a praćenja.
· Izaberite karticu za ćaskanje i počnite da ćaskate. Poruke poslate ovde biće odmah poslate web platformi.
15 stranica
· Kako promeniti frekvenciju praćenja?
· Otvorite aplikaciju za praćenje i prijavite se pomoću ID -a praćenja.
· Otvorite karticu Postavke.
· Dodirnite stavku Frekvencija praćenja i podesite željenu frekvenciju. (Preporučujemo da držite frekvenciju tragača iznad 180, radi većeg trajanja baterije)
16 stranica
PODEŠAVANJE
U instalacionom prozoru možete podesiti više postavki za sve GPS tragače, kreirati grupe, upravljačke programe, prilagođene događaje, sms mrežni prolaz, sms predloške, gprs predloške.
GLAVNI
Na glavnoj kartici možete definisati brzinu, kapacitet, merenje visine, kao i izabrati vremensku zonu za sve svoje GPS tragače. Na dnu se nalazi oblast servera i IP adresa na koju ste prijavljeni. Za letnje/zimsko računanje vremena (DST) uvek se preporučuje korišćenje opcije "Automatski" i izbor sopstvene zemlje.
17 stranica
GRUPE OBJEKATA
Na kartici "Grupe objekata" možete kreirati grupe za svoje GPS uređaje. Da biste dodelili uređaj kreiran oj grupi, idite na Object->Edit->Advanced->Group, izaberite kreiranu grupu i kliknite na dugme Sačuvaj .
VOZA Č I
Ovde  možete  kreirati  upravljačke  programe,  kliknite na  dugme  "Dodaj  upravljački  program" da  biste  ga  kreirali. Otkucajte bilo koje ime i izaberite svoj GPS uređaj. Ako vaš uređaj ima iButton ili RFID, ukucajte RFID/iButton broj u RFID polju. GPS server automatski identifikuje protokol GPS uređaja i dekodira RFID poruku. Nakon kreiranja novog upravljačkog programa, prevucite karticu/stavku preko RFID uređaja i trebalo bi da vidite ime upravljačkog programa na levoj donjoj tabli ili klikom na objekat.
18 stranica
DOGAĐAJI
Ovde možete definisati prilagođene događaje. Na primer, možete da definišete da ako je SOS dugme pritisnuto, ako je baterija uređaja na izmaku , itd... događaj će biti pokrenut.
Da biste znali koji protokol da izaberete, povežite GPS uređaj sa platformom i proverite detalje objekta:
19 stranica
Na slici iznad i u primeru ispod postoji protokol - "teltonika".
Pre detaljnijeg kreiranja događaja, pogledajte dole navedenu šemu radi boljeg razumevanja načina na koji podaci putuju od GPS uređaja do GPS servera i kako se on procesuira:
Once event is created, you can then create alerts for your created event.
Da biste proverili koje parametre šalje vaš GPS uređaj posetite lokaciju History->Select object->Show history->Data log
(Na vrhu postoje imena parametara i ispod - vrednosti parametara)
Postoji mnogo parametara kao što su "sat, adc1, io21..." Itd. Dakle, ako želite da kreirate događaj za parametar "sat", onda morate da unesete sat u polje imena parametra. Ovo će upariti događaj sa parametrom.
20 stranica
DOGAĐAJI
Napomena:  neki  GPS uređaji ,  kao  Coban  GPS 306  OBD,  šalju  imena  parametara  koja  su  lako  prepoznatljiva (odometar, gorivo, rpm itd.), ali drugi, kao š to je Teltonika, šalju ih kao ioXXX. Da biste znali značenje imena parametara kao što je ioXXX, potrebno je da proverite korisničko uputstvo/dokumentaciju proizvođača ili da ih identifikujete ručno, na primer, da pokrenete neke senzore i parametre monitora u isto vreme ka o što su otvorena vrata, nivo goriva itd...
Primer 1
Na slici iznad smo prikazali događaj za Teltonika GPS uređaj FM1010. Znamo da io66 parametar označava "spoljnu snagu" i takođe znamo da ako vrednost parametra padne ispod 1000 to znači da je motor isključen. Možemo da proverimo kasnije poruke i videćemo da će u evidenciji podataka ova vrednost parametra ići niže nakon isključivanja motora. Zato na kartici događaja treba da izaberemo protokol teltonika, unesemo io66 u polje imena parametra, izaberemo manje nego u sledećem odabranom polju i unesemo 1000 u  poslednje polje. U polju poruke u pišite tekst koji želite da vidite kada je događaj aktiviran.
Primer 2
Pretpostavimo da je ime parametra baterija i da želite da kreirate događaj "Baterija na izmaku". U prozoru Dodavanje događaja izaberite protokol uređaja, unesite bateriju imena parametra, izaberite manje od i unesite bilo koju vrednost koju želite, na primer 10 ili 15 . U polju poruke u pišite tekst koji želite. Sada kada se baterija uređaja spusti na 10 ili 15 , događaj će biti aktiviran.
Primer 3
Hajde da napravimo SOS doga đ aj. Na primer, Coban GPS uređaj , kada se pritisne sos dugme, šalje parametarski alarm: pomozite mi , onda samo treba da unesemo alarm u polje imena parametra, izaberemo jednako i u piše mo u pomoć u polju parametar.
Napomena: događaji će biti aktivirani ako se kreira obaveštenje za njega: Tools->Alerts->Add new
Setflag primer:
Na primer, uređaj šalje sledeći status:
00010 (pokret, sos alarm), 10010 (ne pomera se, sos alarm).
Četvrti broj znači ako se pošalje SOS. Drugi broj može da znači i druge statuse, tako da umesto da kreirate događaj za svaku moguću kombinaciju statusa, možete samo da koristite setflag da biste otkrili samo če tvrti broj.
SMS MREŽNI PROLAZ (XXX)
Ovde možete konfigurisati SMS mrežni prolaz. Potrebno je da imate sopstvenog dobavljača SMS mrežnog prolaza. Nakon omogućavanja SMS mrežnog prolaza, uređaji mogu da primaju obaveštenja o događajima putem SMS -a. Takođe možete slati SMS poruke na svoje uređaje putem Tools->Send komande
Nakon instaliranja ove aplikacije uverite se da postoji dozvola za slanje SMS poruka.
21 stranica
Ako koristite URL adresu (prosleđivanj e podataka putem URL-a), uverite se da ste izabrali GET kao metod zahteva.
SMS ŠABLONI
Kreirani šabloni se mogu koristiti u komandi Tools >Send . Dakle, nije potrebno da ovo kucate u istoj SMS poruci iznova (Parametar "Adapted" znači da izaberete za koje uređaje će se koristiti).
22 stranica
GPRS ŠABLONI
Kreirani šabloni se mogu koristiti u komandi Tools >Send , tako da ne morate ponovo da kucate komandu. Takođe, promenljiva [%IMEI%] će vam pomoći da ponovo koristite isti predložak za više GPS tragača (Parametar "Prilagođen" znači da izaberete za koje uređaje će se koristiti).
UPRAVLJANJE SENZORIMA
Da  biste  dodali  novi  senzor  (motor  on/off,  acc  on/off,  baterija,  rezervoar  za  gorivo,  odometar,  temperatura, otvorena/vrata, GSM signal, GPS signal, sateliti , tahometar itd.) za vaš objekat, idite na Object->Edit object->Sensors>Add novi senzor. Ali pre nego što to uradite, pogledajte do nju šemu, kako se parametri šalju sa GPS uređaja i kako ih je potrebno upariti sa senzorima.
23 stranica
Once event is created; you can then create alerts for your created event
Da biste proverili koje parametre šalje vaš GPS uređaj posetite lokaciju History->Select object->Show history->Data log
(Na vrhu postoje imena parametara i ispod - vrednosti parametara)
Postoji mnogo parametara kao što su "sat, adc1, io21..." Itd. Dakle, ako želite da kreirate događaj za parametar "sat", onda morate da unesete 'sat' u polju imena parametra. Ovo će upariti događaj sa parametrom.
24 stranica
UPRAVLJANJE SENZORIMA
Napomena:  neki  GPS uređaji ,  kao  Coban  GPS 306  OBD,  šalju  imena  parametara  koja  su  lako  prepoznatljiva (odometar, gorivo, rpm itd.), ali drugi, kao š to je Teltonika, šalju ih kao ioXXX. Da biste znali značenje imena parametara kao što je ioXXX, potrebno je da proverite korisničko uputstvo/dokumentaciju proizvođača ili da ih identifikujete ručno , na primer, da pokrenete neke senzore i parametre monitora u isto vreme kao što su otvorena vrata, nivo goriva itd...
ACC ON/OFF
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· ON vrednost -unesite vrednost parametra da biste identifikovali da je taj acc uključen. Na primer , ako je ime parametra alarm: acc on, ukucaj acc on
· OFF vrednost -molimo vas da unesete vrednost parametra da biste identifikovali da je acc isključen. Na primer, ako je ime parametra alarm: acc isključen, otkucajte acc off
25 stranica
· Setflag -koristi  se  za  otkrivanje  pojedinačnih  ili  nekoliko  znakova  vrednosti  parametra.  Primer:  12345  je vrednost parametra, a "34" je vrednost koju želite da koristite, tako da bi setflag bio: 3 (početni znak), 2 (količina znakova), 34 (vrednost parametra)".
BATERIJE
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite  odgovarajući  parametar  koji  odgovara  vašem  senzoru.  Primer:  baterija:  75  (vidljivo  u  evidenciji
26 stranica
podataka) mora biti izabrano kao baterija. U gorenavedenom primeru je izabran "sat" što znači da možete da koristite bilo koji tip senzora sa bilo kojom vrstom parametra.
BATERIJE
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· Prikaži vrednost po "Vrednost parametra" -biće prikazana vrednost parametra.
· Prikaži vrednost po "Min/Max vrednostima" - na primer, ako je puna vrednost baterije 5, minimalna 0, otkucajte 5 u polju maksimalne vrednosti i 0 u polju min vrednosti, tako da će je automatski konvertovati u procentualne vrednosti. Na primer, ako je vrednost 5 100 će biti prika zana, ako je vrednost 4 -75 će biti prikazana, ako je vrednost 0 0 će se videti.
· Prikaži vrednost po "Formula" -vrednost parametra se može poslati iz kodiranog GPS uređaja i morate koristiti formulu za izračunavanje vrednosti baterije. Na primer , ako je vrednost 2850, onda možete da upišete formulu kao "([vrednost] x 3,3)/4096", na primer: ([28501] x 3,3)/4096 = 22,96 %
· OFF value -unesite input parametar da biste identifikovali da je acc off . Na primer, ako je parametar alarm: acc off, unesite acc off.
VRATA OTVORENA/ZATVORENA
· Naziv senzora -u ovom polju možete pisati bilo ko ji ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
27 stranica
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· ON vrednost -unesite vrednost parametra da biste identifikovali da je taj acc uključen. Na primer , ako je ime parametra alarm: acc on, ukucaj acc on
· OFF vrednost -molimo vas da unesete vrednost parametra da biste identifikovali da je acc isključen. Na primer, ako je ime parameta r alarm: acc isključen, otkucajte acc off
MAŠINA JE U KLJUČENA/ISKLJUČENA
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS tragač povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· ON vrednost -unesite vrednost parametra da biste identifikovali da je taj acc uključen. Na prime r, ako je ime parametra alarm: acc on, ukucaj acc on
· OFF vrednost -molimo vas da unesete vrednost parametra da biste identifikovali da je acc isključen. Na primer, ako je ime parametra alarm: acc isključen, otkucajte acc off
28 stranica
RADNO VREME MOTORA
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
29 stranica
REZERVOAR ZA GORIVO
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· Ime rezervoara za gorivo - bilo koje ime kao Petrol, Diesel itd.
· Parametri -na  primer  ako  taker  šalje  gorivo  u  procentualn oj  vrednosti kao  100,  a  pun  rezervoar  vašeg automobila je 40 litara, onda ukucajte 40 sa leve strane (pun rezervoar) i 100 sa desne strane (vrednost parametra), pa kada tragač pošalje parametarsku vrednost 50, videćete da je rezervoar za gorivo vašeg automobila 20 litara ili galona.
30 stranica
REZERVOAR ZA GORIVO SA KALIBRACIJOM
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· Ime rezervoara za gorivo - bilo koje ime kao Petrol, Diesel itd.
· Kalibracija - GPS uređaji mogu da pošalju nivo goriva u naponima ili bilo kojim drugim vrednostima, stoga je potrebna kalibracija. Iznad je primer vrednosti parametra i odgovarajuće vrednosti litara/galona. Najbolje je da kalibraciju započnete punim rezervoarom i proverite vrednos t  parametra, a zatim da nastavite dalje sa praznim rezervoarom za gorivo i ponovo proverite vrednost parametra.
31 stranica
GSM
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· Prikaži vrednost po "Min/Max vrednostima" -na primer, ako je puna vrednost baterije 5, minimalna 0, otkucajte 5 u polju maksimalne vrednosti i 0 u polju min vrednosti, tako da će je automatski konvertovati u procentualne vrednosti. Na primer, ako je vrednost 5 100 će biti prika zano, ako je vrednost 4 -75 će biti prikazano, ako je vrednost 0 0 će se videti.
32 stranica
OŠTRA UBRZANJA I KOČENJ A
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Vrednost parametra -vrednost za otkrivanje oštrog ubrzanja ili kočenja. Kada konfigurišete vrednosti, tada možete generisati izveštaj o ponašanju upravljačkog programa: Tools->Reports->RAG
33 stranica
PALJENJE ON/OFF
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· ON vrednost -unesite vrednost parametra da biste identifikovali da je taj acc uključen. Na primer , ako je ime parametra alarm: acc on, ukucaj acc on
· OFF vrednost -molimo vas da unesete vrednost parametra da biste identifikovali da je acc isključen. Na primer, ako je ime parametra alarm: acc isključen, otkucajte acc off
34 stranica
ODOMETAR (POVEZAN I VIRTUELAN)
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
35 stranica
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -možete izabrati km ili milje .
· Odometar - ako ste izabrali povezani odometar, molimo vas da ga uparite sa parametrom koji je odgovoran za povezanu odometar vrednost, u suprotnom izaberite Virtual Odometer.
· Zamula -vrednost se može poslati u metru, kilometrima, kilometrima, stopama itd., tako da pomoću formule možete primeniti ispravna izračunavanja.
SATELITI
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS tragač povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
36 stranica
TAHOMETAR/RPM ILI TEMPERATURA
· Naziv senzora -u ovom polju možete pisati bilo ko je ime koje želite. Ovo ime će se pojaviti kao ime senzora u tabli sa detaljima objekta kada kliknete na objekat.
· Tip senzora -ovo je tip senzora, svaki tip senzora ima različite opcije unosa parametara i ponašanje.
· Ime parametra - imena parametara se automatski identifikuju kada je GPS uređaj povezan sa platformom, izaberite odgovarajući parametar koji odgovara vašem senzoru.
· Jedinica mere -ovaj tekst će biti prikazan blizu vrednosti, na primer, ako definišete senzor baterije, onda možete da ukucate % kao jedinicu merenja, onda ćete videti senzor baterije kao "baterija: 25%"
· Formula -korišćenjem formule možete primeniti ispravna izračunavanja.
37 stranica
ISKAČUĆI MENI OBJEKTA
Address:,  = Fast Frontage Road; Calabasas Santa Cruz County; Arlzona; 85621 , Unlted States of Amerlca. Address:,  = Fast Frontage Road; Calabasas Santa Cruz County; Arlzona; 85621 , Unlted States of Amerlca. Time:,  = 2016-09-23 09.40.07. Time:,  = . Stop duration:,  = Eh 42min 125. Stop duration:,  = . Odometer:,  = 252950.05 km. Odometer:,  = . GPS:,  = . GPS:,  = . Ignition:,  = Off. Ignition:,  = . Posicion:,  = . Posicion:,  = . Altitude:,  = . Altitude:,  = . Angle:,  = . Angle:,  = . Driver:,  = . Driver:,  = . Model:,  = . Model:,  = . Plate:,  = . Plate:,  = . Protocol:,  = teltonika. Protocol:,  = . Insurance:,  = Days Left (356). Insurance:,  = . Technical maintenance:,  = Days Left {239). Technical maintenance:,  = . ,  = Show less. ,  = 
U umanjenom iskačuć e m prozoru možete po gledati osnovne informacije i senzore. Kada kliknete na dugme "Prikaži više", videćete sve dostupne informacije za ovaj uređaj, uključujući senzore, usluge, dodatne podatke. Ako želite da proverite koje parametre uređaj šalje, posetite odeljak za upravljanje senzorima.
38 stranica
Takođe je moguće koristiti "street preview" tokom praćenja uređaja. Ovaj prozor će se automatski osvežiti kada se uređaj kreće, tako da možete da "pregledate ulicu" u realnom vremenu.
OBJEKAT, BRZE ALATKE
· Prikaži istoriju -ovo će odmah pokazati istoriju objekta za najčešći izabrani period.
· Pratite -pojaviće  se  novi  prozor  u  kome  ćete  moći  da  nadgledate  svaki  objekat  pojedinačno,  možete istovremeno da otvorite više prozora.
· Pošaljite komandu -brzi pristup slanju komande uređaju putem GPRS ili SMS-a.
· Edit -uredi ime uređaja, IMEI , tačnost, promeni ikonu, dodaj usluge i još mnogo toga.
39 stranica
UREDI - GLAVNO
Da biste dodali uređaj sve što je potrebno je ime i IMEI uređaja ili identifikator.
Tip ikone:
· Strelica -strelica  sa  smerom  i  bojom  (zelena,  žuta,  crvena)  biće  prikazana.  Ovo  je  podrazumevana  i preporučena selekcija , jer vam pruža najviše kontrole i informacija.
· Rotirajuća ikona -ikona vozila vidljiva sa vrha će biti pokazana, rotiraće se u skladu sa smerom.
· Ikona -jednostavna ikona će biti prikazana bez pravca i statusa.
40 stranica
Tip ikone - strelica. Postoje 4 stanja:
· Kretanje -kada je brzina uređaja veća od minimalne brzine definisane u Edit->Accuracy->min .  pokretnoj brzini
· Zaustavljeno -kada je brzina uređaja manja od minimalne brzine definisane u Edit->Accuracy->min . pokretnoj brzini
· Van mreže -ako uređaj ne šalje informacije serveru 5 ili više minuta ili je isključen sa GPS servera
· Motor u neaktivnom stanju -  da bi motor u stanju neaktivnosti bio aktivan, potrebno je dodati senzor za paljenje na/isključen ili motor upaljen/isključen, a zatim dodati da senzori u Edit->Accuracy->Engine satima (prebacite se sa GPS-a). U stanju neaktivnosti mašina je upaljena, ali se uređaj ne pomera.
UREDI VIŠE OPCIJA
41 stranica
U odeljku "Više opcija" možete popuniti opcionalne informacije, dodeliti uređaj grupi (da biste kreirali novu grupu idite na Setup->Groups->Add ).
· Prikažite  GPRS  šablone komande -ako  ga  otkucate,  onda  će  samo  prilagođene GPRS komande biti prikazane za vaš uređaj u komandi Tools->Send . GPRS šabloni se mogu kreirati u Setup->GPRS Templates
· Merenje goriva - ako nemate senzore goriva povezane sa vašim GPS uređajem, ovde možete ući u merenja tako da će odgovarati u istoriji i izveštajima.
· Napred -Platforma će kopirati i slati podatke sirovog uređaja datom IP -u i portu u UDP ili TCP vezi.
· Podešavanje vremena -ovo će ručno podesiti vreme pojedinačno za izabrani GPS uređaj. Koristi se samo u tim slučajevima, kada ne možete da podesite vremensku zonu na UTC 0 za uređaj.
EDIT - SENZORI
Molimo vas da za detaljnu dokumentaciju proverite stranicu za upravljanje senzorima.
UREDI - USLUGE
Usluge se koriste za praćenje osiguranja, tehničkog održavanja, promene ulja, amortizacije delova automobila itd.
42 stranica
EDIT TAČNOST
· Radno vreme motora - podrazumevana selekcija je GPS, ali ako imate senzor paljenja  ili motora povezan sa vašim GPS tragačem preporučljivo je da ga izaberete ovde. Kada budete izabra l i, ako je paljenje isključeno nećete videti nepotrebnu istoriju (kao što je lutanje), časovi motora, udaljenost, događaji kao što su geofence ili prezasićenost neće biti aktivirani, stoga ćete dobiti najpreciznije informacije uključujući izveštaje.
· Min. brzina kretanja -ako je brzina ispod min. brzine, kretanje neće biti registrovano.
· Min. razlika u gorivu za otkrivanje punjenja goriva -ako se vrednost senzora momentalno poveća za 10 jedinica ili više, biće otkriveno punjenje goriva.
· Min. razlika u gorivu za otkrivanje krađa goriva -  ako  se  vrednost  senzora  momentalno  smanji za  10 jedinica ili više, biće otkrivena krađa goriva.
Da bi se sprečilo da platforma registruje lažno kretanje prilikom boravka na jednoj lokaciji i GPS tačke nisu tačne "Min. Brzina kretanja" treba da bude povećana. Dodatno, ako uređaj ima senzor za paljenje -dodajući da će zaustaviti platformu registrujući lokacijske tačke kada je paljenje objekta isključeno.
43 stranica
UREDI - REP
· Boja repa - izaberite boju repa objekta (XXX)
· Dužina repa - koliko traje rep (XXX)
ALATKE: PREGLED
Alatke se koriste za kreiranje upozorenja/ obaveštenja, geofence, POI -ja, slanje komandi GPS uređajima , generisanje izveštaja i još mnogo toga.
44 stranica
ALATKE: UPOZORENJA
Da biste kreirali  upozorenje, u  meniju  "Alatke"  u  glavnom prozoru  mape  odaberite stavku  "Upozorenja"  i  pritisnite dugme "Dodaj upozorenje " (plava ikona simbola "+") na tabli sa obaveštenjima.
Biće otvoren novi prozor panela. Počnite da kreirate upozorenje popunjavanjem potrebnih informacija.
45 stranica
Izaberite tip obaveštenja sa liste. Postoji 7 tipova opisanih na sledeći način.
46 stranica
Prekoračenje - ovo upozorenje će generisati kada objekti prekorače vrednost koja je uneta.
Trajanje zaustavljanja - ovo upozorenje će generisati kada se objekat ne pomera za definisano vreme u minutima.
47 stranica
Promena upravljačkog programa - ovo upozorenje će se generisati kada se upravljački program na objektu promeni u odnosu na izabrane upravljačke programe na listi.
Neovlašćena promena upravljačkog programa - ovo upozorenje će biti generisano kada upravljački programi RFID -a neće biti pronađeni ili uređaj neće biti dodeljen tačnom upravljačkom programu.
Geofence In -ovo upozorenje će se generisati kada objekat putuje unutar geofence-a.
48 stranica
Geofence Out -ovo upozorenje će se generisati kada objekat putuje van geofence-a.
ALATKE: UPOZORENJA
Geofence In/Out -ovo upozorenje će se generisati kada objekat putuje unutar ili van geofence. Imajte na umu da će prilikom  izbora  stavki  upozorenja  "Geofence  In",  "Geofence  out"  ili  "Geofence  In/Out",  kartica  "Geofencing"  biti onemogućena.
49 stranica
Prilagođeni događaji - ovo upozorenje će se generisati kada se generišu prilagođeni ili sistemski događaji.
Custom events can be defined at Setup->Events tab.
GEOFENCING
Izaberite geofence koji će generisati upozorenje kada se objekat kre će unutar ili izvan geofence. Ovo će funkcionisati zajedno sa drugim vrstama upozorenja. Na primer, generisa će se upozorenje o prekoračenju brzine samo kada se kreće unutar ili izvan geofence .
RASPORED
Izaberite kada će obaveštenje biti aktivno. Pritisnite miš i boju u tabeli kalendara. Jedna stavka tabele je 15 minuta. Tačna vremenska oznaka može se videti tako što ćete mišem preći preko stavke.
50 stranica
Add new
Devices
Geofencing
Notifications
OBAVEŠTENJA
Izaberite obaveštenja koja će korisnik dobiti kada se obaveštenje generiše.
Postoji zvučno obaveštenje koje pravi zvuk u w eb pregledaču kada se obaveštenje generiše.
Push obaveštenja funkcionišu i na mobilnim aplikacijama.
Obaveštenje putem e -pošte će poslati e -poruku.
SMS obaveštenja će biti poslata na navedene brojeve. Usluga "SMS mrežni prolaz" mora biti omogućena da bi se prikažeo ovaj deo obaveštenja.
Webhook zahtev za obaveštenje je HTTP POST sa JSON telom. Napomena: Sa PHP POST telom možete dobiti ovako: $json = file_get_contents('php://input');
51 stranica
KOMANDA
Izaberite komandu koju želite da aktivirate kada se obaveštenje generiše. Komanda će biti poslata putem GPRS mrež e.
Pritiskom na dugme "Sačuvaj" završićete korake kreiranja upozorenja i zatvoriti prozor za kreiranje upozorenja.
52 stranica
KREIRANJE GEOFENCE
Da biste kreirali novi geofence, kliknite na Tools->Geofencing->Add geofence . Otkucajte ime geofence i izaberite boju, a zatim kliknite na mapu da biste počeli da crtate geofence. Kada završite sa geofence crtanjem, dvostruki klik na poslednju tačku i kliknite na dugme Sačuvaj.
Kada kreirate geofence, možete ih sve prikazati na listi i urediti u bilo kom trenutku.
53 stranica
UVOZ I IZVOZ
Da biste uvezli ili izvezli geofence kliknite na dugme pomoću ikone zupčanika:
Za izvoz pojedinačnih, po grupama, mogu se izabrati aktivni i neaktivni geofen si:
54 stranica
Izvoz se čuva u .gexp datoteci.
Za uvoz se može koristiti samo .gexp datoteka.
.GEXP STRUKTURA DATOTEKE
To je jednostavna tekstualna datoteka koja ima sledeću strukturu.
Primer (jednostruki):
{"groups":[],"geofences":[{"id":1130,"group_id":0,"name":"vn","coordinates":"[{lat\":48.108348176168,lng\":14.2849 73144531},{lat\":48.111099041065,lng\":14.403076171875},{lat\":48.035855735787,lng\":14.400329589844}]"," polygon_color":"#a34949"}}}
Format:
" grupe " -ime grupe geofence pripada. Emtpy [ ] znači razgrupisan.
" geofences " - lista geofences. Unutra je potrebno popuniti "id", "group_id", "ime" i "koordinate". "Koordinate" zahtevaju da se popuni lista koordinata "lat" i "lng".
" polygon_color " - boja u html heksax kodu.
55 stranica
GLAVNI
Da biste kreirali novi izveštaj ili ga isplanirali, kliknite na dugme "Tools>Reports"
Izveštaj
· Naslov -naslov izveštaja/ime
· Tip -izaberite tip izveštaja
o Opšte informacije -izveštaj prikazuje neke osnovne informacije: najveću brzinu, prosečnu brzinu, utrošeno gorivo, dužinu rute itd.
o Opšte informacije (objedinjene) -opšte informacije prikazane u redu.
o Pogoni i zaustavljanja -iste informacije kao opšti izveštaj ali se dodaju: objekti se zaustavljaju i informacije  o  vožnji,  kao  što  je  trajanje  intervala  između  stajališta,  adresa  na  kojoj  je  objekat zaustavljen.
o Putni list -prikazuje koordinate i adrese stajališta, potrošnju goriva, dužinu između stajališta.
o Prekoračenja brzine -slučajevi prebrze vožnje biće prikazani u izveštaju kao i dodatne informacije kao što su višak vremena, koliko je brzina premašena.
o Spora vožnja -ovi slučajevi biće prikazani u izveštaju.
o Geofence in/out - vreme ulaska/izlaska u svaku zonu i van zone, ostanak u zoni.
56 stranica
Izveštaj
o Događaji -informacije o događajima: koordinate imena događaja i adresa, vreme.
o Nivo goriva - informacije o promenama nivoa goriva.
o Punjenje goriva - predmetno gorivo ispunjava istoriju.
o Krađe goriva -istorija krađa goriva.
· Format -izaberite format koji će izveštaj generisati: PDF (za prikazivanje u Adobe Acrobat Reader), HTML (za prikazivanje u pregledaču), XLS (za prikazivanje i uređivanje u programu Microsoft Excel)
· Prikaži adrese -biće prikazane adrese bliskih lokacijama.
· Zone umesto adresa -umesto imena zona adresa biće prikazana imena zona.
· Zaustavljanja - podesite vreme zaustavljanja kako biste eliminisali zaustavljanja semafora.
· Ograničenje brzine (kph) -ograničenje brzine za Prekoračenje brzine ili Sporu vožnju u izveštaj ima.
Raspored
· Dnevno -izveštaji će se slati svakog dana za prethodni dan.
· Nedeljno -izveštaji će se slati jednom nedeljno, svakog ponedeljka za prethodnu nedelju.
· Pošaljite na e -mail - unesite eadrese razdvojene zarezom na koje ćete slati izveštaje.
Uređaji
Izaberite uređaje za kreiranje izveštaja.
Geofences
Ovo omogućava da izaberete zone čiji će detalji biti viđeni u izveštaju. Izbor zone je dostupan samo ako je Report type Zone in/out opcija izabrana.
Vremenski period
· Filter -jednostavan način za podešavanje vremenskog perioda.
· Vreme od/ vremena do -podešavanje vremenskog perioda izveštaja.
EVIDENCIJE PLANIRANIH IZVEŠTAJA
Svi planirani generisani izveštaji. U slučaju da ih niste primili putem e -pošte, ili nije potrebno, možete ih sve pregledati ovde.
57 stranica
ALATKE: KOMANDA POŠALJI
Komande se mogu slati putem GPRS-a ili SMSa (mora biti omogućen sms mrežni prolaz (Setup ->SMS )).
Tip ako izaberete prilagođenu komandu, moći ćete da pošaljete komandu RAW GPRS uređaju ili izaberete GPRS šablon koji ste kreirali u Setup->GPRS šablonima .
Ako želite da vidite navedene komande GPRSa samo za izabrani uređaj, idite samo na Objects->Edit->Advanced>Show GPRS templates .
58 stranica
Da biste poslali SMS komandu uređaju, mora biti omogućen SMS mrežni prolaz ( Setup->SMS ).
59 stranica
Globalne komande se mogu kreirati na admin panelu ( Content>Command templates ) i dodeliti uređajima (Funkcija "Adapted").
60 stranica
LENJIR
Da biste proverili rastojanje između dve ili više tačaka, kliknite na dugme >Ruler i počnite da klikćete na mapu.
POI
POI tačka od interesa. Ovo su ikone koje možete staviti bilo gde na mapu i kreirati oznaku za to. POI format datoteke za uvoz je .KML.
PRIKAŽI TAČKU
Pomoću ove alatke možete videti tačku na mapi unošenjem koordinata ili adrese.
PRIKAŽI ADRESU
Prikazuje adresu po koordinatama.
ALATKA "KAMERA/MEDIJI"
Pomoću ove alatke možete da snimite slike sa svakog GPS uređaja, koji ima prikačenu kameru. U prozoru možete videti sve uređaje kojima su kamere prikačene, takođe možete pogledati fotografije snimljene, izabrati fotoaparat preko njegovog  IDa,  ako  je  na  njega  prikačeno  više  od jedne  kamere,  pogledati  adresu  i  mapu  na  kojoj  je  fotografija snimljena.
Može se pronaći preko glavnog menija Alatke>Camera/Mediji .
61 stranica
ALATKA "KAMERA/DVR"
Ako GPS uređaj ne podržava kameru ili želite da povežete bilo koju drugu kameru u automobilu, bez obzira koji GPS uređaj koristite ova alatka može biti zgodna. Kada se IP kamera ili kamere povežu u  autu,  GPS koordinate ć e se podudarati sa kamerom najbliže dostupnim datumom i vremenom.
Da biste počeli, idite na Edit >Cameras->Add :
Otkucajte bilo koje ime koje želite i otkucajte "prikaži vidžet" ako želite da vidite sliku u realnom vremenu u meniju vidžeta.
Kada to uradite, FTP korisničko ime i lozinka će automatski biti generisani za fotoaparat. Koristite te akreditive da biste konfigurisali FTP postavke u IP kameri da bi mogao da počne da šalje slike GPS serveru:
62 stranica
Kada  se  postave  FTP  postavke  na  kamerama,  videćete  njihove  slike  u  realnom  vremenu.  Takođe,  možete  da pregledate istoriju i fotografije zajedno sa lokacijom uređaja:
Na administratoru možete da podesite koliko dana treba da zadržite slike kamere uređaja, u postavkama servera Administrator->Setup->Main .
ALATKE: ZADACI
Ova alatka vam omogućava da kreirate zadatke, kao što su isporuke koje se mogu dodeliti objektima koristeći samo mobilnu GPS aplikaciju za praćenje.
Da biste kreirali zadatak, dođite do stavke Tools -> Tasks
63 stranica
Pojaviće se novi prozor koji će od vas tražiti da popunite neophodne detalje zadatka, kao što su adrese za preuzimanje i isporuku, ime zadatka, prioritet, opis i objekat za zadatak koji će biti dodeljen.
64 stranica
Kada unesete sve informacije, izaberite opciju "Sačuvaj" i otvorite mobilnu GPS aplikaciju za praćenje. Od aplikacije dođite do alatke "Zadaci" i bićete dočekani sa zadacima dodeljenim objektu. Da biste prihvatili zadatak, pritisnite dugme "Prihvati".
Kada zadatak bude dovršen, moći ćete da ostavite potpis i potvrdite da je zadatak dovršen.
65 stranica
Da biste prikazali status svih kreiranih zadataka, izaberite opciju "Svi zadaci" iz funkcije "Zadatak" na web platformama. Takođe ćete moći da prikažete potpis dovršenih isporuka.
ALATI: ODRŽAVANJE
Pomoću alata za održavanje možete podesiti raspored održavanja vozila kako biste se podsetili na to kada treba da se završi sledeći servis vozila. Da biste otvorili alatku za održavanje, izaberite karticu "Usluge" u okviru detalja objekata ili tako što ćete omogućiti vidžet "Usluga" u Setup -> Widgets, koji se pojavljuju na dnu mape prilikom izbora i izbora ikone zupčanika.
Pristup alatki za održavanje putem detalja objekta:
66 stranica
Nakon otvaranja alatke za održavanje pojaviće se sledeći ekran na kojem će biti prikazani trenutni dodani rasporedi. Da biste kreirali novi raspored, izaberite opciju "Dodaj uslugu".
Kada budete izabral i, od vas će biti zatraženo da unesete sledeće informacije:
67 stranica
Ime : U ovo polje možete dodati ime za planiranu uslugu.
Rok važenja do -Ovo se koristi za podešavanje roka važenja kada vozilo dostigne određeni interval za jednu od sledećih opcija.
· Odometar
· Radno vreme motora
· Dani
Interval: Postavljanje  određenog  odometra,  časova  motora  ili  dnevnih  intervala  kada  vozilo  treba  da  se održi Poslednji servis: Koristi se za unos vrednosti kada je vozilo poslednji put servisirano (odometar, sat motora ili vrednost datuma)
ALATI: ODRŽAVANJE
Okidač događaja kada se to uradi: Vrednost koju treba uneti ako treba aktivirati obaveštenje kada je određeni iznos ostao pre servisa.
Obnovi nakon isteka roka važenja: Automatski obnavlja raspored servisa.
68 stranica
Opis firme : Kratak opis usluge.
Email/Phone broj : Potrebno ako je potrebno poslati obaveštenje pre usluge vozila.
Da biste prikazali sve kreirane rasporede održavanja, dođite do Tools -> Maintenance
ALATKE: KONTROLNA TABLA
Funkcije kontrolne table se koriste za prikazivanje korisnih informacija na sveobuhvatniji način. Može se koristiti za prikazivanje aktivnosti uređaja, događaja, broja uređaja (na mreži/van mreže), broja zadataka i napretka i udaljenosti koju uređaji pređu. Može da se otvori ručno ili podešavanjem da se kontrolna tabla otvara svaki put kada otvorite mapu.
Da biste omogućili automatsko otvaranje kontrolne table i omogućili prikazivanje informacija, dođite do kontrolne table Setup -> Dashboard
69 stranica
Da biste ručno otvorili kontrolnu tablu, dođite do kontrolne table Tools -> Dashboard
Pregled kontrolne table:
70 stranica
ALATKE: DELJENJE
Alatka "Deljenje" se koristi za kreiranje deljene veze za praćenje GPS objekata bez prijavljivanja na web platformu. Da biste pristupili meniju sa alatkama za deljenje, dođite do Tools -> Sharing .
71 stranica
Kada se otvori, dočekaće vas sledeći meni:
Da biste kreirali vezu koja se može deliti, izaberite uređaje sa liste koje želite da budu prikazani na mapi da bi ih drugi videli. Postoje tri opcije za trajanje:
Nijedan -Veza će trajati neograničeno dok se ne izbriše.
Trajanje -Link će biti dostup an na određeno trajanje, što je do 180 minuta.
Datum -Određeni datum se može postaviti dok veza za deljenje ne istekne.
· Izbriši nakon isteka roka važenja -ova opcija je dostupna kada je podešeno vreme/datum isteka veze da bi ga veza izbrisala kada mu istekne rok važenja.
Ispod uređaja postoji opcija da unesete e -poruke da biste poslali link čim se on kreira. Da biste prikazali, uredili i izbrisali kreirane veze za deljenje, krećite se do stavke " Sharing " sa vrha menija.
72 stranica
VIDŽETI
Pomoću instalacionog programa možete da uređujete koje vidžete biste želeli da vidite na glavnoj mapi.
Onemogućavanjem "Podrazumevanih vidžeta" možete da napravite dodatak ili da ih uklonite.
OBJEKAT
Vidžet objekta prikazuje informacije o uređajima, kao što su adresa, vreme, trajanje zaustavljanja i upravljački program koji zauzima vozilo.
73 stranica
SENZORI
Prikazuje sve dodatne senzore za vozilo nivo goriva, status paljenja, trenutnu brzinu. Još mnogo senzora se može podesiti i prikazati.
SLIKA UREĐAJA
Vidžet slike uređaja pruža mogućnost dodavanja slike vozila na glavnu mapu. Da biste otpremili sliku uređaja, izaberite dugme "upload" u gornjem desnom uglu vidžeta i otpremite sliku koju želite da prikažete.
USLUGE
Ovaj vidžet prikazuje sve usluge održavanja kreirane i krajnji rok/interval za objekat. Vodič je dostupan i koji objašnjava kako se kreiraju takve usluge na stranici "Tools: Maintenance ".
74 stranica
PRIKAZ ULICE
Vidžet Street view prikazuje objekte trenutne lokacije iz Google Street prikaza.
LOKACIJA
Prikazuje detaljnije informacije o lokaciji objekata, kao što su grad, ime puta, broj kuće ako je parkiran blizu i poštanski broj.
, 1 = Baku. Road:, 1 = Alovsat Guliyev. House-, 1 = 31. Zip:, 1 = 421001
KAMERA UREĐAJA
Prikazuje najnoviju fotografiju koju je snimio GPS uređaj sa ugrađenom ili povezanom IP kamerom.
GORIVO
Prikazuje
grafikon
nivoa
goriva.
Prikazani
podaci
se
prikupljaju
iz
senzora
za
gorivo.
75 stranica
DOGAĐAJI
Rezime svih aktiviranih događaja i obaveštenja .
76 stranica
VOŽNJE I ZAUSTAVLJANJA
, 1 = . , 2 = 2016-12-12 12 25 25. , 3 = . , 4 = . , 5 = . , 6 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = . , 6 = 016 Uren. , 1 = . , 2 = 2016-12-12 13 4200. , 3 = . , 4 = . , 5 = . , 6 = 016 Uren. Stocoeo, 1 = . Stocoeo, 2 = . Stocoeo, 3 = . Stocoeo, 4 = . Stocoeo, 5 = . Stocoeo, 6 = . Stocpoo, 1 = . Stocpoo, 2 = . Stocpoo, 3 = . Stocpoo, 4 = . Stocpoo, 5 = . Stocpoo, 6 = . , 1 = 2016121213 29 52. , 2 = 2016121220 25 53. , 3 = . , 4 = . , 5 = . , 6 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = on. , 6 = . , 1 = 201612-18 19 2227. , 2 = . , 3 = . , 4 = . , 5 = . , 6 = . , 1 = . , 2 = 2016128819 3450. , 3 = . , 4 = 0mn. , 5 = . , 6 = . Srocoeo, 1 = . Srocoeo, 2 = . Srocoeo, 3 = . Srocoeo, 4 = 0mn. Srocoeo, 5 = . Srocoeo, 6 = . , 1 = . , 2 = . , 3 = . , 4 = 56m. , 5 = . , 6 = . , 1 = . , 2 = 53.87 Km. , 3 = . , 4 = 56m. , 5 = . , 6 = . , 1 = . , 2 = . , 3 = EngineIdle. , 4 = 56m. , 5 = . , 6 = . , 1 = . , 2 = 167n Simin 485. , 3 = . , 4 = 56m. , 5 = . , 6 = 
VOŽNJE I ZAUSTAVLJANJA
Ovaj izveštaj prikazuje koliko puta se uređaj pomerao i zaustavljao. Trajanje svakog premeštanja/zaustavljanja, dužina usmeravanja i dodatne informacije.
Ako je senzor goriva konfigurisan, potrošnja goriva će se automatski izračunati u izveštaju po vrednostima senzora goriva.
Vo žnja i  zaustavljanje /  Upravljački  programi -  vo žnje i  zaustavljanja  su  sortirani od  strane  svakog  upravljačkog programa.
Vo žnja i zaustavljanje / Geofences - prikazuje vo žnje i zaustavljanja u geofencima.
RADNO VREME MOTORA DNEVNO
77 stranica
Ovaj izveštaj prikazuje ukupne sate motora za ceo dan.
NIVO GORIVA
Prikazuje nivo goriva za izabrani period. Senzor goriva mora biti konfigurisan pre korišćenja ovog izveštaja.
PUNJENJE GORIVA
Prikazuje plombe za gorivo za izabrani period. Senzor goriva mora biti konfigurisan pre korišćenja ovog izveštaja. Detekcija punjenja goriva može da se konfiguriše u Objects->Edit->Accuracy (isto za izveštaj o krađi goriva).
78 stranica
OPŠTE INFORMACIJE
Device:, 1 = Opel Astra. Device:, 2 = Fuel consumption (GPS):. Device:, 3 = 5.85 Liters. Route start, 1 = 2016-12-12 12.36.22. Route start, 2 = Engine work. Route start, 3 = 3h 38min 45. Route end:, 1 = 2016-12-18 16.46.48. Route end:, 2 = Engine idle:. Route end:, 3 = 4h 3omin 385. Route length:, 1 = 116.99 Km. Route length:, 2 = Odometer:. Route length:, 3 = 254308 km. Move duration:, 1 = 3h SImin 365. Move duration:, 2 = Engine hours:. Move duration:, 3 = . Stop duration:, 1 = 156h 12min 575. Stop duration:, 2 = 156h 12min 575. Stop duration:, 3 = 156h 12min 575. speed: Top, 1 = 92 kph. speed: Top, 2 = 92 kph. speed: Top, 3 = 92 kph. Average speed:, 1 = 35 kph. Average speed:, 2 = 35 kph. Average speed:, 3 = 35 kph. Overspeed count:, 1 = . Overspeed count:, 2 = . Overspeed count:, 3 = 
General information (2016-12-12 00.00 2016-12-19 23,45)
Device:, 1 = BMW 730D. Device:, 2 = Fuel consumption (GPS):. Device:, 3 = 3.76 Liters. Route start, 1 = 2016-12-12 12.08.19. Route start, 2 = Engine work. Route start, 3 = 3h somin 435. Route end:, 1 = . Route end:, 2 = Engine idle:. Route end:, 3 = 9min 595. Route length:, 1 = 41.73 Km. Route length:, 2 = Odometer:. Route length:, 3 = 364243 km. Move duration:, 1 = 3h zmin 375. Move duration:, 2 = Engine hours:. Move duration:, 3 = 4h 425. duration: Stop, 1 = 119h 36min 185. duration: Stop, 2 = . duration: Stop, 3 = . speed: Top, 1 = 81 kph. speed: Top, 2 = . speed: Top, 3 = . Average speed:, 1 = 33 kph. Average speed:, 2 = . Average speed:, 3 = . Overspeed count:, 1 = . Overspeed count:, 2 = . Overspeed count:, 3 = 
Rezime svih odabranih GPS uređaja o rutama, pređenom rastojanju, trajanju vožnje , prekoračenju brzne, potrošnji goriva, radnom vremenu motora, itd.
79 stranica
OPŠTE INFORMACIJE (OBJEDINJENE)
General information (merged), 1 = General information (merged). General information (merged), 2 = General information (merged). General information (merged), 3 = General information (merged). General information (merged), 4 = General information (merged). General information (merged), 5 = General information (merged). General information (merged), 6 = General information (merged). General information (merged), 7 = General information (merged). General information (merged), 8 = General information (merged). General information (merged), 9 = General information (merged). , 1 = . , 2 = Time period:. , 3 = Time period:. , 4 = Time period:. , 5 = Time period:. , 6 = Time period:. , 7 = Time period:. , 8 = Time period:. , 9 = Time period:. Device, 1 = Roure start. Device, 2 = Roure end. Device, 3 = Route length. Device, 4 = Move duration. Device, 5 = Stop duration. Device, 6 = speed Top. Device, 7 = Average speed. Device, 8 = Overspeed count. Device, 9 = Fuel consumption. Tony Marte, 1 = 2016-12-12 00.01.12. Tony Marte, 2 = 2016-12-18 17.47.42. Tony Marte, 3 = 865.79 Km. Tony Marte, 4 = . Tony Marte, 5 = . Tony Marte, 6 = . Tony Marte, 7 = . Tony Marte, 8 = . Tony Marte, 9 = 0.00 Liters. Tow Truck, 1 = 2016-12-12 00.00.01. Tow Truck, 2 = 2016-12-18 17.49.54. Tow Truck, 3 = 1533.48 Km. Tow Truck, 4 = 28h 27s. Tow Truck, 5 = . Tow Truck, 6 = . Tow Truck, 7 = 56 Kph. Tow Truck, 8 = . Tow Truck, 9 = 0.00 Liters. 15 - Joe Keller, 1 = 2016-12-12 00.02.26. 15 - Joe Keller, 2 = 2016-12-18 17.48.21. 15 - Joe Keller, 3 = 2680.02 Km. 15 - Joe Keller, 4 = . 15 - Joe Keller, 5
OPŠTE INFORMACIJE (OBJEDINJENE)
= . 15 - Joe Keller, 6 = 138 kph. 15 - Joe Keller, 7 = . 15 - Joe Keller, 8 = . 15 - Joe Keller, 9 = . , 1 = . , 2 = SR CELISM SAMSUNG Nothing has been found onyour request. , 3 = SR CELISM SAMSUNG Nothing has been found onyour request. , 4 = SR CELISM SAMSUNG Nothing has been found onyour request. , 5 = SR CELISM SAMSUNG Nothing has been found onyour request. , 6 = SR CELISM SAMSUNG Nothing has been found onyour request. , 7 = SR CELISM SAMSUNG Nothing has been found onyour request. , 8 = SR CELISM SAMSUNG Nothing has been found onyour request. , 9 = SR CELISM SAMSUNG Nothing has been found onyour request. 527 Worker, 1 = . 527 Worker, 2 = 2016-12-18 17.45.53. 527 Worker, 3 = 120.90 Km. 527 Worker, 4 = Zh 4Smin 195. 527 Worker, 5 = . 527 Worker, 6 = 96 kph. 527 Worker, 7 = . 527 Worker, 8 = . 527 Worker, 9 = 0.0O Liters. anud, 1 = 2016-12-1204.57.03. anud, 2 = 2016-12-18 17.06.12. anud, 3 = 187.93 Km. anud, 4 = . anud, 5 = 149h 38min I_s. anud, 6 = 76 kph. anud, 7 = 29 kph. anud, 8 = . anud, 9 = 0.00 Liters. , 1 = 2016-12-12 1040.34. , 2 = 2016-12-17 14.56.23. , 3 = 479.63 Km. , 4 = . , 5 = 13h 22min 355. , 6 = 115 kph. , 7 = 47 kph. , 8 = . , 9 = 0.0O Liters. , 1 = . , 2 = 2016-12-18 17.49,14. , 3 = 458.74 Km. , 4 = . , 5 = . , 6 = 134 kph. , 7 = 33 Kph. , 8 = . , 9 = 
OPŠTE INFORMACIJE (OBJEDINJENE)
Isto kao opšti izveštaj o informacijama, ali objedinjen u jednoj tabeli
80 stranica
OPŠTA INFORMACIJA (OBJEDINJENA) PRILAGOĐENA
General information (merged) custom Device: Tony, 1 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 2 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 3 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 4 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 5 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 6 = General information (merged) custom Device: Tony. General information (merged) custom Device: Tony, 7 = General information (merged) custom Device: Tony. , 1 = . , 2 = Marte. , 3 = Marte. , 4 = Marte. , 5 = Marte. , 6 = Marte. , 7 = Marte. , 1 = . , 2 = 2016-12-19 23.45. , 3 = 2016-12-19 23.45. , 4 = 2016-12-19 23.45. , 5 = 2016-12-19 23.45. , 6 = 2016-12-19 23.45. , 7 = 2016-12-19 23.45. , 1 = Stop durazion. , 2 = Idle durazion. , 3 = Engine hours. , 4 = . , 5 = . , 6 = Travel start tire. , 7 = Travel end tine. 2016-12-12, 1 = ZIh 3min 415. 2016-12-12, 2 = . 2016-12-12, 3 = . 2016-12-12, 4 = ZOh SSmin 225. 2016-12-12, 5 = . 2016-12-12, 6 = 2016-12-1203.20.40. 2016-12-12, 7 = 2016-12-12 23.57.19. 2016-12-13, 1 = . 2016-12-13, 2 = . 2016-12-13, 3 = Sh Z3min 25. 2016-12-13, 4 = . 2016-12-13, 5 = 10o.76 Km. 2016-12-13, 6 = 2016-12-1300.0237. 2016-12-13, 7 = 2016-12-13
OPŠTA INFORMACIJA (OBJEDINJENA) PRILAGOĐENA
23,02.19. 2016-12-14, 1 = . 2016-12-14, 2 = . 2016-12-14, 3 = ZOh S3min 355. 2016-12-14, 4 = ZOh S3min 355. 2016-12-14, 5 = . 2016-12-14, 6 = 2016-12-14 00.54.22. 2016-12-14, 7 = . 2016-12-15, 1 = . 2016-12-15, 2 = . 2016-12-15, 3 = . 2016-12-15, 4 = Ieh34min 245. 2016-12-15, 5 = 173,47 Km. 2016-12-15, 6 = 2016-12-1500.01.26. 2016-12-15, 7 = 2016-12-1521.29.57. 2016-12-16, 1 = . 2016-12-16, 2 = . 2016-12-16, 3 = . 2016-12-16, 4 = . 2016-12-16, 5 = 86.28 Km. 2016-12-16, 6 = . 2016-12-16, 7 = 2016-12-1623.03.05. 2016-12-17, 1 = ZIh Jmin 375. 2016-12-17, 2 = . 2016-12-17, 3 = . 2016-12-17, 4 = . 2016-12-17, 5 = 162.34 KM. 2016-12-17, 6 = 2016-12-17 03.58,15. 2016-12-17, 7 = 2016-12-17 22.39,49. 2016-12-15, 1 = . 2016-12-15, 2 = . 2016-12-15, 3 = Sh Bmin 41s. 2016-12-15, 4 = . 2016-12-15, 5 = 112.17 Km. 2016-12-15, 6 = 2016-12-1501.07.45. 2016-12-15, 7 = 2016-12-1817.14,10
General information (merged) cuscom
2016-12-12, Device:.Time period:.Stop duration = 17h17min 235. 2016-12-12, Tow Truck.2016-12-19 23.45.Idle duration = 16h 4Smin 455. 2016-12-12, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-12, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-12, Tow Truck.2016-12-19 23.45.Distance travelled = . 2016-12-12, Tow Truck.2016-12-19 23.45.Travel start tine = . 2016-12-12, Tow Truck.2016-12-19 23.45. = 2016-12-1223.54.19. 2016-12-13, Device:.Time period:.Stop duration = . 2016-12-13, Tow Truck.2016-12-19 23.45.Idle duration = 19h 37min 435. 2016-12-13, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-13, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-13, Tow Truck.2016-12-19 23.45.Distance travelled = 145.46 Km. 2016-12-13, Tow Truck.2016-12-19 23.45.Travel start tine = . 2016-12-13, Tow Truck.2016-12-19 23.45. = 2016-12-1322.41.12. 2016-12-14, Device:.Time period:.Stop duration = . 2016-12-14, Tow Truck.2016-12-19 23.45.Idle duration = . 2016-12-14, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-14, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-14, Tow Truck.2016-12-19 23.45.Distance travelled = . 2016-12-14, Tow Truck.2016-12-19 23.45.Travel start tine = 2016-12-14 00.43.15. 2016-12-14, Tow Truck.2016-12-19 23.45. = 2016-12-14
General information (merged) cuscom
23.39.19. 2016-12-15, Device:.Time period:.Stop duration = . 2016-12-15, Tow Truck.2016-12-19 23.45.Idle duration = 17h 42min 125. 2016-12-15, Tow Truck.2016-12-19 23.45.Travel tire = 6h 1Zmin 5s. 2016-12-15, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-15, Tow Truck.2016-12-19 23.45.Distance travelled = 262.60 Km. 2016-12-15, Tow Truck.2016-12-19 23.45.Travel start tine = . 2016-12-15, Tow Truck.2016-12-19 23.45. = 2016-12-1523.56.16. 2016-12-16, Device:.Time period:.Stop duration = 19h 4Emin 245. 2016-12-16, Tow Truck.2016-12-19 23.45.Idle duration = . 2016-12-16, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-16, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-16, Tow Truck.2016-12-19 23.45.Distance travelled = 156.83 Km. 2016-12-16, Tow Truck.2016-12-19 23.45.Travel start tine = 2016-12-16 00.09.26. 2016-12-16, Tow Truck.2016-12-19 23.45. = 2016-12-1606.12.20. 2016-12-17, Device:.Time period:.Stop duration = . 2016-12-17, Tow Truck.2016-12-19 23.45.Idle duration = 17n Z7min 225. 2016-12-17, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-17, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-17, Tow Truck.2016-12-19 23.45.Distance travelled = 360.79Km. 2016-12-17, Tow Truck.2016-12-19 23.45.Travel start tine = 2016-12-17
General information (merged) cuscom
00.41.32. 2016-12-17, Tow Truck.2016-12-19 23.45. = 2016-12-17 15.31245. 2016-12-18, Device:.Time period:.Stop duration = 15h 3Zmin &5. 2016-12-18, Tow Truck.2016-12-19 23.45.Idle duration = 15h IZmin 325. 2016-12-18, Tow Truck.2016-12-19 23.45.Travel tire = . 2016-12-18, Tow Truck.2016-12-19 23.45.Overspeed = . 2016-12-18, Tow Truck.2016-12-19 23.45.Distance travelled = 116.72 Rm. 2016-12-18, Tow Truck.2016-12-19 23.45.Travel start tine = 2016-12-18 00.00.1_. 2016-12-18, Tow Truck.2016-12-19 23.45. = 2016-12-1810.06.22
Isto kao opšti izveštaj o informacijama, ali je GPS uređaj podelio na više tabela.
OPŠTE INFORMACIJE (OBJEDINJENO) PRILAGOĐENO 2
Dence, 1 = . Dence, 2 = Stop count. Dence, 3 = spoed Top. Iveco, 1 = . Iveco, 2 = . Iveco, 3 = . , 1 = 042 87Km. , 2 = . , 3 = 
Raspored  je  sličan  objedinjenim  izveštajima  sa  dodatnim  dodatim  informacijama,  kao  što  su  trajanje premeštanja/zaustavljanja, prebrojavanje zaustavljanja, prekoračenje brzine itd.
81 stranica
OPŠTE INFORMACIJE (OBJEDINJENE) PRILAGOĐENE 3
Prikazuje iste informacije kao opšte informacije (objedinjene) prilagođene, ali su sve informacije o uređaju podeljene na različite kartice.
GEOFENCE IN/OUT
Geofence in'out, 1 = Geofence in'out. Geofence in'out, 2 = Geofence in'out. Geofence in'out, 3 = Geofence in'out. Geofence in'out, 4 = Geofence in'out. Device:, 1 = Mitsubishi Eclipse. Device:, 2 = Mitsubishi Eclipse. Device:, 3 = Mitsubishi Eclipse. Device:, 4 = Mitsubishi Eclipse. Time period: Zonein, 1 = Zone out. Time period: Zonein, 2 = 2016-12-19 23.45 Duration. Time period: Zonein, 3 = . Time period: Zonein, 4 = . 2016-12-12 00.42.15, 1 = 2016-12-1212.46.17. 2016-12-12 00.42.15, 2 = . 2016-12-12 00.42.15, 3 = Work. 2016-12-12 00.42.15, 4 = 251682335. 2016-12-1212.18.23, 1 = . 2016-12-1212.18.23, 2 = . 2016-12-1212.18.23, 3 = Work. 2016-12-1212.18.23, 4 = 547022175. 2016-12-1313.05.44, 1 = 2016-12-13 22.05.53. 2016-12-1313.05.44, 2 = . 2016-12-1313.05.44, 3 = Home. 2016-12-1313.05.44, 4 = 547121332 25270415 2. 2016-12-13 22.19.20, 1 = 2016-12-14|1.37.13. 2016-12-13 22.19.20, 2 = . 2016-12-13 22.19.20, 3 = Work. 2016-12-13 22.19.20, 4 = 54702262 25168296. 2016-12-1411.52.03, 1 = 2016-12-1419.04.10. 2016-12-1411.52.03, 2 = . 2016-12-1411.52.03, 3 = Home. 2016-12-1411.52.03, 4 = . , 1 = . , 2 =
GEOFENCE IN/OUT
. , 3 = Work. , 4 = 547022596. 2016-12-1511.01.06, 1 = 2016-12-1609.32.16. 2016-12-1511.01.06, 2 = . 2016-12-1511.01.06, 3 = Work. 2016-12-1511.01.06, 4 = 54701972 25169292. 2016-12-16 20.29.25, 1 = 2016-12-16 22.15.11. 2016-12-16 20.29.25, 2 = Ih 45min 465. 2016-12-16 20.29.25, 3 = Home. 2016-12-16 20.29.25, 4 = 25 2675116. 2016-12-1622.27.56, 1 = 2016-12-17 07.32.07. 2016-12-1622.27.56, 2 = . 2016-12-1622.27.56, 3 = Work. 2016-12-1622.27.56, 4 = 251694695. 2016-12-17 07.44,46, 1 = 2016-12-17 16.25.47. 2016-12-17 07.44,46, 2 = . 2016-12-17 07.44,46, 3 = Home. 2016-12-17 07.44,46, 4 = 527122801 2 25 2704844. 2016-12-17 16.40.41, 1 = 2016-12-1807.38.37. 2016-12-17 16.40.41, 2 = . 2016-12-17 16.40.41, 3 = Work. 2016-12-17 16.40.41, 4 = 547022162. 2016-12-1807.54,06, 1 = 2016-12-1216.01.33. 2016-12-1807.54,06, 2 = EhZmin 255. 2016-12-1807.54,06, 3 = Home. 2016-12-1807.54,06, 4 = 542121452 25270415. 2016-12-1216.44.54, 1 = 2016-12-19 21.47.02. 2016-12-1216.44.54, 2 = .
GEOFENCE IN/OUT
2016-12-1216.44.54, 3 = Work. 2016-12-1216.44.54, 4 = 251692825
Rezime izabranih geofence za izabrane uređaje.
82 stranica
Geofence in/out 24- časovni izveštaj režima:
Standardni izveštaj geofence:
In time
: 12.00 časova 21.1.2016
Out time: 8.00 časova 22.1.2016. - provedeno vreme 20 sati
24- časovni režim ( provedeno vreme se odvaja u ponoć )
In time
: 12,00 časova 21.1.2016
Out time: 0.00 časova 22.1.2016- provedeno vreme 12 sati
In time
: 0,00 časova 21.1.2016
Out time: 8.00 sati 22.1.2016. - provedeno vreme 8 sati
GEOFENCE IN/OUT (PALJENJE ON/OFF)
2020-031601 3442,  = . 2020-031601 3442,  = . 2020-031601 3442,  = . 2020-031601 3442,  = . ,  = . ,  = Smo 205. ,  = . ,  = . 2020-03-10 01-30 30,  = 2020-03-10 014340. 2020-03-10 01-30 30,  = . 2020-03-10 01-30 30,  = . 2020-03-10 01-30 30,  = . ,  = . ,  = 513. ,  = . ,  = . 2020-03-10 08 33 00,  = . 2020-03-10 08 33 00,  = . 2020-03-10 08 33 00,  = . 2020-03-10 08 33 00,  = . 2020-03-10 08 3300,  = . 2020-03-10 08 3300,  = . 2020-03-10 08 3300,  = . 2020-03-10 08 3300,  = 02 011733'. ,  = 2020-03-10 08 3710. ,  = . ,  = . ,  = . ,  = . ,  = . ,  = Hone 2. ,  = . 2020-03-10 1318 23,  = . 2020-03-10 1318 23,  = . 2020-03-10 1318 23,  = . 2020-03-10 1318 23,  = 11007'
Sličan
raspored
u
in/out
izveštaju,
ali
sa
dodatnom
kolonom,
navodeći
status
paljenja.
83 stranica
GEOFENCE (OBUHVATI SVE)
Ovaj tip izveštaja se generiše samo ako je uređaj ušao/izašao iz svih izabranih geofence tokom navedenog perioda.
PALJENJE ON/OFF
U ovom izveštaju se prikazuje kada je paljenje vozila bilo uključeno i isključeno. Takođe prikazuje kada se događaj dogodio,  prosečna  brzina  tokom  putovanja,  udaljenost  putovanja,  ukupno  radno  vreme  motora.  Kada  je  paljenje isključeno, ono takođe prikazuje vreme kada je isključeno i lokaciju.
84 stranica
PREKORAČENJE BRZINE
Device:,  = SUZUKI 581773. Device:,  = SUZUKI 581773. Device:,  = SUZUKI 581773. Device:,  = SUZUKI 581773. Device:,  = . Time period:,  = . Time period:,  = . Time period:,  = . Time period:,  = . Time period:,  = . ,  = . ,  = Duration. ,  = . ,  = . ,  = . 24-12-201607.46-54 AM,  = 24-12-2016 07.47-14 AM. 24-12-201607.46-54 AM,  = ZOs. 24-12-201607.46-54 AM,  = . 24-12-201607.46-54 AM,  = 53 Kph. 24-12-201607.46-54 AM,  = 35.629846666666666. 24-12-2016 07.47-20 AM,  = 24-12-2016 07.47-32 AM. 24-12-2016 07.47-20 AM,  = 125. 24-12-2016 07.47-20 AM,  = 52 Kph. 24-12-2016 07.47-20 AM,  = 52 Kph. 24-12-2016 07.47-20 AM,  = . 24-12-2016 07.48-30 AM,  = 24-12-2016 07.48-40 AM. 24-12-2016 07.48-30 AM,  = . 24-12-2016 07.48-30 AM,  = 56 Kph. 24-12-2016 07.48-30 AM,  = 56 Kph. 24-12-2016 07.48-30 AM,  = 32,877266666666664 25.62258166666667. 24-12-2016 07.49-02 AM,  = 24-12-2016 07.50-41 AM. 24-12-2016 07.49-02 AM,  = Imin 395. 24-12-2016 07.49-02 AM,  = 60 kph. 24-12-2016 07.49-02 AM,  = 56 kph. 24-12-2016 07.49-02 AM,  = 23.87556 35619188233323324. 24-12-2016 07.51.17 AM,
PREKORAČENJE BRZINE
= 24-12-2016 07.51-29 AM. 24-12-2016 07.51.17 AM,  = 125. 24-12-2016 07.51.17 AM,  = . 24-12-2016 07.51.17 AM,  = 53 kph. 24-12-2016 07.51.17 AM,  = . ,  = 24-12-201609.00-51 AM. ,  = 17s. ,  = 61 kph. ,  = . ,  = 35.607728233323324. 24-12-2016 09.04-06 AM,  = 24-12-2016 09.04-34 AM. 24-12-2016 09.04-06 AM,  = . 24-12-2016 09.04-06 AM,  = 57 Kph. 24-12-2016 09.04-06 AM,  = 54 Kph. 24-12-2016 09.04-06 AM,  = . 24-12-2016 09.09-05 AM,  = 24-12-2016 09.13.13 AM. 24-12-2016 09.09-05 AM,  = Amin 8s. 24-12-2016 09.09-05 AM,  = 113 kph. 24-12-2016 09.09-05 AM,  = 77 kph. 24-12-2016 09.09-05 AM,  = 35.61706. 24-12-2016 09.13.29 AM,  = . 24-12-2016 09.13.29 AM,  = . 24-12-2016 09.13.29 AM,  = . 24-12-2016 09.13.29 AM,  = 67 kph. 24-12-2016 09.13.29 AM,  = . 24-12-2016 09.13.52 AM,  = 24-12-2016 09.14.13 AM. 24-12-2016 09.13.52 AM,  = . 24-12-2016 09.13.52 AM,  = 67 Kph. 24-12-2016 09.13.52 AM,  = . 24-12-2016 09.13.52 AM,  = . ,  = . ,  = . ,  = 64 kph. ,  = 64 kph. ,  = . 24-12-2016 09.22-39 AM,  = . 24-12-2016 09.22-39 AM,
PREKORAČENJE BRZINE
= Os. 24-12-2016 09.22-39 AM,  = . 24-12-2016 09.22-39 AM,  = . 24-12-2016 09.22-39 AM,  = . 24-12-2016 10.45-2 AM,  = 24-12-2016 10.45.34 AM. 24-12-2016 10.45-2 AM,  = . 24-12-2016 10.45-2 AM,  = 51 kph. 24-12-2016 10.45-2 AM,  = 51 kph. 24-12-2016 10.45-2 AM,  = 23,901405. ,  = . ,  = . ,  = 60 kph. ,  = 58 kph. ,  = 23.900555. 24-12-2016 12-09-19 PM,  = . 24-12-2016 12-09-19 PM,  = . 24-12-2016 12-09-19 PM,  = 70kph. 24-12-2016 12-09-19 PM,  = 62 Kph. 24-12-2016 12-09-19 PM,  = 22,891262332333235 25632285. 24-12-2016 12-11-07 PM,  = . 24-12-2016 12-11-07 PM,  = Zmin 575. 24-12-2016 12-11-07 PM,  = 101 kph. 24-12-2016 12-11-07 PM,  = B0 kph. 24-12-2016 12-11-07 PM,  = . ,  = 24-12-2016 1214.12 PM. ,  = 2s. ,  = . ,  = 51 kph. ,  = 25601465. ,  = 24-12-2016 12-15.51 PM. ,  = Imin 355. ,  = 91 kph. ,  = 77 kph. ,  = . 24-12-2016 12-16.51 PM,  = 24-12-2016 12-17-29 PM. 24-12-2016 12-16.51 PM,  = 385. 24-12-2016 12-16.51 PM,  = 58 Kph. 24-12-2016 12-16.51 PM,  = . 24-12-2016 12-16.51 PM,
PREKORAČENJE BRZINE
= 2557300233233323. 24-12-2016 12-20-44 PM,  = . 24-12-2016 12-20-44 PM,  = Bmin 465. 24-12-2016 12-20-44 PM,  = 63 Kph. 24-12-2016 12-20-44 PM,  = 58 Kph. 24-12-2016 12-20-44 PM,  = 32,90537233233323 2557501166666667. 24-12-2016 12-5320 PM,  = . 24-12-2016 12-5320 PM,  = Os. 24-12-2016 12-5320 PM,  = 97 Kph. 24-12-2016 12-5320 PM,  = . 24-12-2016 12-5320 PM,  = . 24-12-2016 01-43-01 PM,  = 24-12-2016 01-43.33 PM. 24-12-2016 01-43-01 PM,  = 325. 24-12-2016 01-43-01 PM,  = 66 Kph. 24-12-2016 01-43-01 PM,  = 65 kph. 24-12-2016 01-43-01 PM,  = . ,  = . ,  = Os. ,  = 53 kph. ,  = 53 kph. ,  = 35.574888333233334
Pre generisanja ovog izveštaja, ograničenje brzine mora biti postavljeno. Brzina iznad će se računati kao prekoračena .
I zveštaj za sporu vožnju je skoro isti broji vrednosti ispod ograničenja brzine.
85 stranica
PREKORAČENJE BRZINE / GEOFENCES
, Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = Average speed. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 252. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = Zon. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 2020-0318 00 2341. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 2oh. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 2020-03-10 08 30 25. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = Zon. , Report type Overspeed / Geofences = 2020-03-10 1318 23. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 203. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 21oh. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type
PREKORAČENJE BRZINE / GEOFENCES
Overspeed / Geofences = . , Report type Overspeed / Geofences = 21 Koh. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 2020-03-16 13 2440. , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = . , Report type Overspeed / Geofences = 
Ovaj  izveštaj  prikazuje  informacije  o  prekoračenju  brzine u  izabranim  geofencima.  Izgled je  isti  kao  i  izveštaj  o prekoračenju brzine .
RAG (PERFORMANSE VOZAČA)
Prvo moraju da se konfigurišu senzori za kočenje i surovo ubrzanje, kako bi ovaj izveštaj bio generisan. Konačni rezultati se izračunavaju u Excel datoteci po formuli. Tu formulu možete da podesite u bilo kom trenutku.
86 stranica
TEMPERATURA
Mora  se  kreirati  najmanje  jedan  senzor  sa šablonom temperature.  Možete  kreirati  više  senzora  pomoću  šablona temperature i svi ti senzori će biti prikazani u izveštaju.
87 stranica
PUTNI LIST
, 1 = Tow Iruck. , 2 = Tow Iruck. , 3 = Tow Iruck. , 1 = . , 2 = . , 3 = Ouer. 2016-12-1200 1231, 1 = . 2016-12-1200 1231, 2 = . 2016-12-1200 1231, 3 = . , 1 = 5Os. , 2 = . , 3 = . 2016-12-1201 0231, 1 = 10s. 2016-12-1201 0231, 2 = . 2016-12-1201 0231, 3 = . 2016-12-12014210, 1 = . 2016-12-12014210, 2 = . 2016-12-12014210, 3 = . 2016-12-12015010, 1 = . 2016-12-12015010, 2 = . 2016-12-12015010, 3 = . 2016-12-1202 21 25, 1 = . 2016-12-1202 21 25, 2 = 760. 2016-12-1202 21 25, 3 = . , 1 = Zmina. , 2 = 55. , 3 = . 2016-12-12010217, 1 = . 2016-12-12010217, 2 = . 2016-12-12010217, 3 = . , 1 = . , 2 = 091. , 3 = . 2016*121203 542, 1 = . 2016*121203 542, 2 = . 2016*121203 542, 3 = . 2016-12-1202 0656, 1 = . 2016-12-1202 0656, 2 = . 2016-12-1202 0656, 3 = . 2016-12-1206 16 46, 1 = . 2016-12-1206 16 46, 2 = . 2016-12-1206 16 46, 3 = . 20161212052156, 1 = . 20161212052156, 2 = . 20161212052156, 3 = . 2016121211-1620, 1 = . 2016121211-1620, 2 = . 2016121211-1620, 3 = . 2016121211.19 23, 1 = . 2016121211.19 23, 2 = 35m. 2016121211.19 23, 3 = . 20161213010109, 1 = .
PUTNI LIST
20161213010109, 2 = . 20161213010109, 3 = 
Rezime svih putovanja uređaja za izabrani vremenski period. Klikom na koordinate bićete preusmereni na mapu. Takođe je moguće videti adresu umesto koordinata ako označite polje "prikazuje adrese" tokom generisanja izveštaja.
POSEBAN PUTNI LIST
, Reporttype; Travelsheet custom. = . ,  = . ,  = . ,  = Imn 1. ,  = . , Reporttype; Travelsheet custom. = . ,  = . ,  = . ,  = Zmir 353. ,  = . , Reporttype; Travelsheet custom. = . ,  = . ,  = . ,  = Imir 2. ,  = . , Reporttype; Travelsheet custom. = 187 KM. ,  = 51 428058'. ,  = 2020-0318 00 23 22. ,  = . ,  = 
Sličan raspored u izveštaju lista putovanja, ali sa dodatnim poljima sa informacijama.
88 stranica
RUTE
Izveštaj o rutama predstavlja prikaz cele rute koju je vozilo prešlo sa ugrađenom mapom. Takođe pruža relevantne informacije  kao  što  su  ukupna  pređena  razdaljina,  najveća  brzina,  prosečna  brzina,  broj  zaustavljanja.
POSLATE KOMANDE
Pomoću ovog izveštaja možete da generišete listu svi komandi koje su korisnici sa vaše platforme izvršil i i njihov status.
RADNO VREME DNEVNO
Osnovni izveštaj koji navodi vreme putovanja, početak i kraj i pređenu razdaljinu.
89 stranica
DODATNE KOMPONENTE (PLUGINS)
Dodatne  komponente  se  mogu  omogućiti  ili  onemogućiti  na  kontrolnoj  tabli  administratora  i  one  se  nalaze  u programima Administrator -> Setup-> Plugins . Ispod su liste dodatnih komponenti i opisi onoga što rade. Ova stranica se konstantno ažurira jer se u tom trenutku razvija više dodatnih komponenti.
LISTA OBJEKATA
Kada bude omogućena, dodatna ikona će se pojaviti na listi objekata. Ova ikona će otvoriti novi prozor sa dodatnim informacijama koje se mogu konfigurisati.
90 stranica
POSAO / PRIVATNA VOŽNJA
Ako je omogućeno, biće moguće dodati dodatne senzore za poslovne i privatne vožnje. Ako se ti senzori dodaju, moći ćete da vidite te vožnje u istoriji u različitim bojama, kao i da generišete disk jedinice i zaustavljate izveštaje koji će pokazati informacije samo o poslovnim i privatnim vožnjama .
BOJA USMERAVANJA
Kada bude omogućen, biće dostupan dodatni predložak senzora. Koristi se za prikazivanje druge boje u istoriji uređaja kada su ispunjeni određeni kriterijumi parametra. Na primer, ako parametar ON šalje postavljenu vrednost, boja rute će se promeniti u izab ranu.
Route color Color
Route color Color 2 #ffoooo
Route color Color 3
91 stranica
ANIMACIJA POMERANJA UREĐAJA
Ova dodatna komponenta omogućava animaciju pokreta strelice objekta na mapi, simulirajući kretanje u realnom vremenu.
PRIKAŽI IME UPOZORENJA U ODELJKU DOGAĐAJA
Prikaži ime obaveštenja u odeljku događaja prikazaće samo ime obaveštenja.
USPOSTAVI POČETNE VREDNOSTI UPRAVLJAČKOG PROGRAMA UREĐAJA NAKON ISKLJUČIVANJA SENZORA MOTORA
Više neće pokazivati ime vozača nakon prekida paljenja.
UKUPNO RASTOJANJE ( VIDŽET )
Prikazuje ukupnu udaljenost koju je uređaj prešao. Rastojanje izračunava softver između GPS tačaka koje uređaj šalje. Razdaljina se nalazi u senzorima vidžeta uređaja.
VIDŽET UREĐAJA PRIKAŽI PUNU ADRESU
U vidžetu "Objekat" prikazaće se puna adresa umesto skraćenog.
92 stranica
OBAVEŠTENJE O DELJENJU UPOZORENJA
Kada je dodatna komponenta omogućena, moći ćete da pošaljete obaveštenje putem veze putem e -pošte i SMS -a da biste videli lokaciju objekata i kretanje na mapi. Moguće je podesiti vreme isteka roka važenja za nekoliko minuta pre nego što veza postane neaktivna. Opcija "izbriši nakon isteka roka važenja" trajno briše vezu na kartici "Deljenje" alatke "Deljenje".
Duraticn
min
Delere after expiration
Na kartici "obaveštenja" biće dva dodatna reda za e-poruke i brojeve telefona koji bi trebalo da prime vezu za deljenje kada se aktivira obaveštenje
SMS notification with sharing link
ZAKLJUČAVANJE
Ova  dodatna  komponenta  dodaje  dodatni  vidžet  na  traku  sa  alatkama  mapa  koja  prikazuje  status  brave  koja  je ugrađena u GPS uređaj. U podešavanjima dodatne komponente navedite parametar koji šalje status zaključavanja, kao i parametre.
status
Value ON
Value OFF
false
Pregled vidžeta "Zaključavanje":
93 stranica
IZVEŠTAJ RUTE OFF
Izveštaj rutiranja će biti onemogućen u listi generatora izveštaja.
RADNJE POZIVA
Dodatna komponenta "Radnje poziva" dodaje mogućnost dodavanja dodatnog opisa svakom događaju. Zašto su se događaji desili.
KREIRANJE SAMO OBJEKATA KOJIMA JE ISTEKAO ROK VAŽENJA
Kreiranje samo objekata kojima je istekao rok važenja dodaće objekte po isteku.
BLOKIRANJE SIM KARTICE
Dodatna komponenta za blokiranje SIM kartice dodaje mogućnost upravljanja SIM karticama kojima je istekao rok trajanja i blokira ga na platformi dobavljača SIM kartica.
PRIKAŽI VELIČINU GEOFENCE
Dodatna komponenta veličine ekrana geofence dodaje mogućnost upravljanja veličinom geofence.
GEOFENCE KRETANJE PO UREĐAJU
Geofence potez pomoću dodatne komponente uređaja dodaje mogućnost kreiranja geofence oko pokretnog objekta i kreće se zajedno sa njim.
94 stranica
PRIKAŽI ADRESU U ODELJKU "ISTORIJA"
Dodatna komponenta odeljka "Prikaz" u odeljku istorije dodaje mogućnost da vidite adresu umesto koordinata u odeljku istorije objekta.
PRIKAŽI ADRESU U ODELJKU DOGAĐAJA
Dodatna komponenta odeljka "Prikaz" u odeljku događaja dodaje mogućnost da vidite adresu umesto koordinata u odeljku Događaj.
API KARTICA KORISNIKA
U administratoru na informacijama korisnika biće user_api_hash podataka.
POŠALJI OGRANIČENJE BRZINE KOMANDE
Ako objekat prekoračuje ograničenje brzine, onemogućava mogućnost slanja izabranih komandi.
OGRANIČENJE BRZINE GEOFENCE -A
Ova  dodatna  komponenta  omogućava  opciju  postavljanj a ograničenja  brzine  unutar  geofence  i  omogućava generisanje novog izveštaja pod nazivom "RAG | Geofences"
ADMIN PANEL: PREGLED
Ovo je admin panel kao što ga vidi korisnik kome je mesto u grupi korisnika administratora.
Gornji meni uključuje logotip za brendiranje preduzeća.
95 stranica
Mapa - otvara prozor glavne mape korisnika.
Korisnici - otvara panel za listu korisnika i odgovarajuće alate.
Objekti - otvara tablu za listu objekata i alatke za upravljanje objektima.
Događaji -
otvara meni za globalno kreiranje događaja.
Sadržaj -otvara meni za predloške e -pošte, SMS predloške, ikone mape i ikone objekata.
Instalacioni program - otvara meni za epoštu, postavke glavnog servera, upravljanje korisnicima, konfiguraciju porta, jezičke prevode, blokirane IP -ove, dodatne alatke, dodatne komponente i grupe senzora.
Evidencije -otvara  meni  za  evidencije  servera,  evidencije  neregistrovanih  uređaja  i  takođe  planiranu  evidenciju izveštaja.
Dugmad imena korisničkog naloga se sastoje od menija za ponovno pokretanje usluge i dugmeta za odjavljivanje korisnika.
Podnožje stranice pruža informacije o imenu platforme, IP adresi platforme, verziji  platforme i datumu poslednjeg ažuriranja.
Administrativna  tabla  za  korisnika  u  grupi  korisnika  menadžera  sastoji  se  od  različitih  opcija  menija. Korisnik menadžera ima opciju da ima sopstveno brendiranje u meniju " Logo ".
96 stranica
ADMIN PANEL: PODEŠAVANJE
Admin panel Instalacija ima meni za setup email, podešavanja servera itd.
EPOŠTA
Podešavanje e -pošte koristeći podrazumevanog dobavljača zahteva da popuni samo ova polja:
Ime poš iljaoca -unesite ime pošiljaoca
Nema e-adrese odgovora - unesite e-adresu koja odgovara eporuci pošiljaoca.
Potpis -unesite potpis koji će se videti u svakoj e -poruci u delu podnožja stranice.
Koristi SMTP server - ne.
97 stranica
Postoji ukupno četiri dobavljača e -pošte koje možete odabrati između -podrazumevanih (servera), Sendgrid, Žiga, e -pošte. (XXX)
POSTAVKE GLAVNOG SERVERA
Pogledajte zasebnu stranicu za "Postavke glavnog servera" >> postavke glavnog servera
KORISNIK
Panel "Korisnik" pruža mogućnost primene postavki na sve nove korisnike.
98 stranica
Permissions
Dozvoli registraciju Ako je omogućeno, novi korisnici mogu da se registruju sa ekrana za prijavljivanje na platformu.
· Omogući planove -Ova opcija omogućava planove za korisnike. Svaki plan može da se konfiguriše tako da dozvoli određene funkcije, ograničenje uređaja i period za određenu cenu.
Podrazumevana vremenska zona - Ova postavka primenjuje vremensku zonu na sve nove registrovane/kreirane korisnike.
Letnje/zimsko računanje vremena -Ako je primenljivo, podesite datum letnjeg/zimskog računanja vremena.
Ograničenje uređaja -postavljena količina uređaja koje korisnik može da kreira ili se može onemogućiti da dozvoli neograničen broj objekata. (Ova postavka se primenjuje samo ako planovi nisu omogućeni)
Rok važenja pretplate nakon dana -Određeno trajanje do isteka korisnika nakon prve registracije. Takođe se može onemogućiti. (Ova postavka se primenjuje samo ako planovi nisu omogućeni)
Dozvole -Ovo su dozvole za funkcije koje će svaki novi korisnik dobiti po registraciji. (Ova postavka se primenjuje samo ako planovi nisu omogućeni) Da biste korisnicima dodali plaćene planove, mora se proveriti opcija "Omogući planove". U desnom uglu kartice "Planovi" izaberite "+" da biste kreirali novi plan.
Permissions
Pojaviće se novi prozor koji će od vas uvesti da popunite naslov plana, cenu, ograničenje objekta i trajanje. Na kartici "Dozvole" možete da izaberete koje funkcije korisnik može da korisnički kreira za određene planove. Valuta se koristi na osnovu postavk i na kartici "Mrežni prolaz za naplatu".
99 stranica
MREŽNI PROLAZ ZA NAPLATU
Na ovoj kartici možete podesiti mrežne prolazi za plaćanje ako postoje kreirani i omogućeni planovi za plaćanje . Svaki mrežni prolaz za plaćanje će zahtevati skup ključeva i drugih popunjenih informacija da bi funkcionisao. Pogledajte dokumentaciju  koju  obezbeđuje  mrežni  prolaz  ili  se  obratite  njihovoj  podršci  za  pomoć  u  pribavlj anju  potrebnih informacija.
PORTOVI ZA PRAĆENJE
Ovo je lista svih portova za svaki integrisani protokol.
Sa ove kartice možete da omogućite/onemogućite, promenite broj porta za protokol i dodate dodatne parametre ako je potrebno.
100 stranica
JEZIK
Ovo je lista svih jezika koji su dostupni na platformi. Ako postoje netačni prevodi za vaš jezik, možete ih podesiti u jezičkim postavkama. Oni su lokacija desno od ekrana. U okviru "Radnje" izaberite stavku "Prevedi" da biste ispravili prevode. Ime i dostupnost jezika takođe se mogu promeniti pomoću opcije "Uredi".
BLOKIRANI IP
Pomoću ove alatke možete blokirati IP adresu da biste sprečili preplavlji vanje servera neželjenim porukama sa uređaja ili servera. Da biste blokirali IP adresu, izaberite ikonu "+" sa desne strane ekrana.
ALATKE
Na kartici "Alatke" postoje kontrole za pravljenje rezervnih kopija baze podataka i čišćenje.
101 stranica
REZERVNE KOPIJE BAZE PODATAKA
· Automatski - to sistem automatski radi spoljnim serverima ako je aktivan dnevni plan rezervnih kopija.
· Prilagođeno -omogućava otpremanje rezervnih kopija baze podataka na sopstveni spoljni server.
Period: Koliko često sistem treba da šalje rezervne kopije spoljnom serveru
Sat: Tokom kojeg sata bi trebalo zakazati pravljenje rezervnih kopija baze podataka. Vreme je oduzeto od trenutnog vremena servera.
ČIŠĆENJE BAZE PODATAKA ISTORIJE UREĐAJA
Sledeće opcije vam omogućavaju da kontrolišete koliko često bi baza podataka trebalo da bude očišćena. Ovo se koristi da bi se izbeglo prenaglašavanje baze podataka, što će dovesti do problema sa dostupnošću softvera.
Da bi sistem automatski očistio bazu podataka, trebalo bi omogućiti "Automatsko čišćenje podataka istorije". Sistem dozvoljava dva metoda čišćenja:
Vreme  servera -ova  opcija  čisti  bazu  podataka  svakih  30  dana  za  svaki  uređaj  od  prvog  početka  softvera. Poslednja  veza -ova  opcija čisti bazu  podataka  svakih  30  dana  od  prvog  povezivanja  uređaja. Trenutna veličina baze podataka -koliko baza podataka zauzima prostor na čvrstom disku.
102 stranica
DODATNE KOMPONENTE
Sa  ove  kartice  možete  da  omogućite  određene  alatke  i  funkcije  koje  nisu  podrazumevano  omogućene.
GRUPE SENZORA
Pomoću ove alatke možete da kreirate grupu senzora iz koje se istovremeno može primeniti više senzora na uređaj. Pomaže u izbegavanju ručnog procesa kreiranja istih senzora za svaki uređaj pojedinačno. Da biste kreirali grupu senzora, izaberite ikonu "+" u desnom uglu. Kada se meni pojavi, dodelite grupi senzora naslov i kliknite na dugme "Sačuvaj". Grupa senzora će se pojaviti na listi. Da biste dodali senzore grupi, u okviru radnji sa desne strane izaberite ikonu zupčanik i kliknite na dugme "Uredi".
Možete dodati onoliko senzora koliko je potrebno. Kada kreirate senzore, dođite do kartice senzora objekta i na dnu menija izaberite grupu senzora koju ste kreirali sa padajuće liste "Grupe senzora".
SMS MREŽNI PROLAZ
Ova alatka se koristi za prosleđivanje SMS poruke sa platforme na uređaj za praćenje ili mobilni telefon. Za automatsku konfiguraciju GPS uređaja za praćenje ili za primanje obaveštenja.
Uslugu SMS mrežnog prolaza je potrebno kupiti od spoljnog dobavljača. Imamo i aplikaciju SMS Gateway za Android uređaje, koja će proslediti SMS poruke drugim korisnicima, uređajima.
103 stranica
Omogući MREŽNI PROLAZ ZA SMS -omogućavanje ili onemogućavanje SMS mrežnog prolaza koji je konfigurisan u administratorski panel za druge korisnike. U tom slučaju, svaki korisnik će morati da potegne sopstveni SMS mrežni prolaz.
Koristite isti mrežni prolaz za sistemske poruke -Omogućava korisnicima da koriste konfigurisani mrežni prolaz u administratoru za sistemske poruke, na primer, aktiviranje GPS uređaja.
Metod zahteva Dostupni metodi su GET i POST. Pogledajte dokumentaciju dobavljača SMS mrežnog prolaza za ispravan metod.
Zaglavlja SMS mrežnog prolaza -
SMS URL adresa mrežnog prolaza -
Potrebna zaglavlja dobavljača SMS mrežnog prolaza. Kompletna URL niska koja će se koristiti za slanje SMS poruka.
ADMIN PANEL: SETUP - MAIN SERVER SETTINGS PREGLED
Postoji dva odeljka ove stranice menija: glavna tabla za konfiguraciju postavki servera i Logo tabla.
104 stranica
IME SERVERA
Tekst će ovde biti prikazan na naslovu kartice pregledača, kao i u delu stranice podnožja u admin panelu.
PODRAZUMEVANE MAPE
Svim  novim  korisnicima  podrazumevano  će  biti  odobren  pristup  izabranim  mapama.  Neće  promeniti  postojeće postavke korisnika. Na primer, ako postojeći korisnik ima omogućen Google Normal, onemogućavanje ovde ga neće promeniti na korisničkim podešavanjima.
Takođe, ključ je neophodan da bi mapa radila. Na primer, HERE mapa će zahtevati da unesete HERE.com aplikacije i HERE.com aplikacije.
Podrazumevane  koordinate  nivoa  zumiranja  i  centra  za  mape  mogu  da  se  konfigurišu  za  sve  korisnike.
Podrazumevani jezik -ove postavke se primenjuju na sve nove korisnike. Izabrani jezik će biti podrazumevan na celoj platformi.
Podrazumevani format datuma - podrazumevani format datuma koji se primenjuje na sve korisnike.
Podrazumevani format vremena - podrazumevani format vremena za sve korisnike.
105 stranica
Podrazumevana jedinica kapaciteta -primenjuje se na sve korisnike. Može da se postavi u litar galona.
Podrazumevana jedinica visine -može se postaviti u metrima ili stopalima.
Podrazumevano vremensko osmatračnicu objekta na mreži -koristi se za prekidanje sesije između uređaja i servera ako je uređaj za praćenje stacionaran nakon određenog vremena.
GEOKODER API
Postoje različiti geokoderski API izvori koji se mogu izabrati.
Geocoder API
Geocoder API
Geocoder API
Google API
Nominatim
Geocoder cache
API key
API url
http: yourdomain comnominatinreverse php
Geocoder cache days
Delete geocoder cache
Geocodjo API
Nominatim
Podrazumevano - MobTrack:24w servis geokodera koji koristi OpenStreetMap podatke.
Google API - Geocoder API iz Google-a. Potrebno je uneti AP I ključ geokodera da bi ovaj geokoder funkcionisao.
OpenStreet API - OpenStreetMap geokoder usluga obezbeđena besplatno.
Geocod.io API - zahteva ključ za rad.
LocationIQ API
- zahteva ključ za rad.
Nominatim - zahteva URL adresu za rad.
RAZNE POSTAVKE
Obaveštenje  o  isteku  pre dana  -  ovo  se  koristi  za  slanje  eporuke  pre  isteka  korisnika  ili  uređaja.
Obaveštenja o isteku ističu nakon nekoliko  dana  koriste  se  za  slanje  obaveštenja nakon  isteka  roka  važenja uređaja ili korisnika nakon određenog iznosa dana.
106 stranica
TABLA SA LOGOTIPOM
Logotip frontpagea ne bi trebalo da prelazi 60px u visini.
Veličina favicona mora biti veličine 16x16 piksela u . Format datoteke ICO.
Boja šablona može biti izabrana sa postojeće liste.
107 stranica
Template color
Light Blue
Light Blue
Light Green
Light Red
Light Orange
Light Pink
Light Win10 Blue
Light Black
Dark Blue
Dark Green
Dark Red
Dark Orange
Dark Pink
Dark Win10 Blue
GLOBALNI PARAMETRI
Globalni parametri se koriste u Portovima za praćenje > -> administrativnih tabli. Kliknite na dugme uredi blizu broja porta i imena ulaznog parametra i vrednosti ispod u odeljku "Dodatno".
Dostupni parametri:
· ignoreFixTime / true or false - mostly used for Queclink devices, if you experience "Jumps" in history, please set this value to false.
· proširen / istinito ili netačno - samo za xexun protokol
· može / tačno ili netačno - samo za aplicom protokol
· hbm / istinit ili lažan - suntech protokol
· includeAdc / true or false - suntech protocol
· tajmaut / 1-9999 vrednost vremenskog perioda veze za nekoliko sekundi. Pošto ponekad ne postoji način da se otkrije izgubljena TCP veza, stare veze ostaju u otvorenom stanju. Na većini sistema postoji ograničenje broja otvorenih veza, tako da to dovodi d o problema sa uspostavljanjem novih veza kada je broj uređaja visok ili kada su podaci o uređajima za povezivanje nestabilni.
· timeoverride / true or false jednom omogućeno, vreme GPS praćenja će biti dekodirano isto kao i vreme servera, ovo će rešiti problem ako tragač uvek šalje netačan datum i vreme.
108 stranica
www.mobilesolutions.rs
1
Mobile Solutions
MobTrack:24 W
Spisak izveštaja
Verzija aplikacije: v3.7.3
Datum: 25.3.2024.
Mobile Solutions
Sadržaj
www.mobilesolutions.rs
2
Mobile Solutions
www.mobilesolutions.rs
3
www.mobilesolutions.rs
4
Mobile Solutions
Tabela: Spisak izveštaja MobTrack:24 W
Mobile Solutions
Tabela: Spisak izveštaja MobTrack:24 W
1., Ime izveštaja = Opšte informacije. 1., Geofence = . 1., POI = . 1., Ograničenje brzine = Da. 1., Radno vreme = . 1., Vozač = Da. 1., Privatna / službena vožnja = . 1., Nivo goriva = . 1., Prosečna potrošnja goriva = . 1., Potrošnja goriva = Da. 2., Ime izveštaja = Opšte informacije (Smena vremena). 2., Geofence = . 2., POI = . 2., Ograničenje brzine = . 2., Radno vreme = Da. 2., Vozač = . 2., Privatna / službena vožnja = . 2., Nivo goriva = . 2., Prosečna potrošnja goriva = . 2., Potrošnja goriva = Da. 3., Ime izveštaja = Opšte informacije. 3., Geofence = . 3., POI = . 3., Ograničenje brzine = Da. 3., Radno vreme = . 3., Vozač = . 3., Privatna / službena vožnja = . 3., Nivo goriva = . 3., Prosečna potrošnja goriva = . 3., Potrošnja goriva = Da. 4., Ime izveštaja = Opšte informacije prilagođene. 4., Geofence = . 4., POI = . 4., Ograničenje brzine = Da. 4., Radno vreme = . 4., Vozač = . 4., Privatna / službena vožnja = . 4., Nivo goriva = . 4., Prosečna potrošnja goriva = . 4., Potrošnja goriva = . 5., Ime
Mobile Solutions
Tabela: Spisak izveštaja MobTrack:24 W
izveštaja = Opšte informacije (spojeno) prilagođeni 2. 5., Geofence = . 5., POI = . 5., Ograničenje brzine = Da. 5., Radno vreme = . 5., Vozač = . 5., Privatna / službena vožnja = . 5., Nivo goriva = . 5., Prosečna potrošnja goriva = . 5., Potrošnja goriva = . 6., Ime izveštaja = Opšte informacije (spojeno) prilagođeni 3. 6., Geofence = . 6., POI = . 6., Ograničenje brzine = Da. 6., Radno vreme = . 6., Vozač = . 6., Privatna / službena vožnja = . 6., Nivo goriva = Da. 6., Prosečna potrošnja goriva = Da. 6., Potrošnja goriva = Da
Mobile Solutions
www.mobilesolutions.rs
5
Mobile Solutions
Mobile Solutions
7., Ime izveštaja = Opšte informacije (spojeno) prilagođeni 4. 7., Geofence = . 7., POI = . 7., Ograničenje brzine = Da. 7., Radno vreme = . 7., Vozač = . 7., Privatna / službena vožnja = . 7., Nivo goriva = . 7., Prosečna potrošnja goriva = . 7., Potrošnja goriva = . 8., Ime izveštaja = Opšte informacije (objedinjene) prilagodjene 5. 8., Geofence = Da. 8., POI = . 8., Ograničenje brzine = Da. 8., Radno vreme = . 8., Vozač = . 8., Privatna / službena vožnja = . 8., Nivo goriva = . 8., Prosečna potrošnja goriva = . 8., Potrošnja goriva = . 9., Ime izveštaja = Vožnje i. 9., Geofence = . 9., POI = . 9., Ograničenje brzine = . 9., Radno vreme = . 9., Vozač = Da. 9., Privatna / službena vožnja = . 9., Nivo goriva = . 9., Prosečna potrošnja goriva = . 9., Potrošnja goriva = Da. 10., Ime izveštaja = Vožnje i zaustavljanja/ Geozone. 10., Geofence = Da. 10., POI = . 10., Ograničenje brzine = . 10., Radno vreme = . 10., Vozač = Da. 10., Privatna / službena vožnja = . 10., Nivo goriva = . 10., Prosečna potrošnja goriva = . 10., Potrošnja goriva = Da. 11., Ime
Mobile Solutions
izveštaja = Vožnje i zaustavljanja / Vozaci. 11., Geofence = Da. 11., POI = . 11., Ograničenje brzine = . 11., Radno vreme = . 11., Vozač = Da. 11., Privatna / službena vožnja = . 11., Nivo goriva = . 11., Prosečna potrošnja goriva = . 11., Potrošnja goriva = Da. 12., Ime izveštaja = Vožnje i zaustavljanja / Vozaci. 12., Geofence = Da. 12., POI = . 12., Ograničenje brzine = . 12., Radno vreme = . 12., Vozač = Da. 12., Privatna / službena vožnja = Da. 12., Nivo goriva = . 12., Prosečna potrošnja goriva = . 12., Potrošnja goriva = Da. 13., Ime izveštaja = Vožnje i. 13., Geofence = Da. 13., POI = . 13., Ograničenje brzine = . 13., Radno vreme = . 13., Vozač = Da. 13., Privatna / službena vožnja = Da. 13., Nivo goriva = . 13., Prosečna potrošnja goriva = . 13., Potrošnja goriva = Da
www.mobilesolutions.rs
6
Mobile Solutions
Mobile Solutions
, Ime izveštaja = zaustavljanja / Vozaci (Private). , Geofence = . , POI = . , Ograničenje brzine = . , Radno vreme = . , Vozač = . , Privatna / službena vožnja = . , Nivo goriva = . , Prosečna potrošnja goriva = . , Potrošnja goriva = . 14., Ime izveštaja = Pojednostavlje ni izveštaj Vozi i zaustavlja. 14., Geofence = . 14., POI = . 14., Ograničenje brzine = Da. 14., Radno vreme = . 14., Vozač = Da. 14., Privatna / službena vožnja = . 14., Nivo goriva = . 14., Prosečna potrošnja goriva = . 14., Potrošnja goriva = Da. 15., Ime izveštaja = Drive time. 15., Geofence = . 15., POI = . 15., Ograničenje brzine = . 15., Radno vreme = . 15., Vozač = Da. 15., Privatna / službena vožnja = . 15., Nivo goriva = . 15., Prosečna potrošnja goriva = . 15., Potrošnja goriva = . 16., Ime izveštaja = Zaustavljanja. 16., Geofence = . 16., POI = . 16., Ograničenje brzine = . 16., Radno vreme = . 16., Vozač = Da. 16., Privatna / službena vožnja = . 16., Nivo goriva = . 16., Prosečna potrošnja goriva = . 16., Potrošnja goriva = Da. 17., Ime izveštaja = Putni list. 17., Geofence = . 17., POI = . 17., Ograničenje brzine = .
Mobile Solutions
17., Radno vreme = . 17., Vozač = Da. 17., Privatna / službena vožnja = . 17., Nivo goriva = . 17., Prosečna potrošnja goriva = . 17., Potrošnja goriva = Da. 18., Ime izveštaja = Izveštaj o vožnji - prilagođeni. 18., Geofence = . 18., POI = . 18., Ograničenje brzine = . 18., Radno vreme = . 18., Vozač = . 18., Privatna / službena vožnja = . 18., Nivo goriva = . 18., Prosečna potrošnja goriva = . 18., Potrošnja goriva = Da. 19., Ime izveštaja = Putni list (Poslovno/Priva tno). 19., Geofence = Da. 19., POI = . 19., Ograničenje brzine = . 19., Radno vreme = . 19., Vozač = Da. 19., Privatna / službena vožnja = Da. 19., Nivo goriva = . 19., Prosečna potrošnja goriva = . 19., Potrošnja goriva = Da. 20., Ime izveštaja = Prekoračenja brzine. 20., Geofence = . 20., POI = . 20., Ograničenje brzine = Da. 20., Radno vreme = . 20., Vozač = . 20., Privatna / službena vožnja = . 20., Nivo goriva = . 20., Prosečna potrošnja goriva = . 20., Potrošnja goriva = . 21., Ime izveštaja = Prekoračenja brzine / Geozone. 21., Geofence = Da. 21., POI = . 21., Ograničenje brzine = Da. 21., Radno vreme = . 21.,
Mobile Solutions
Vozač = Da. 21., Privatna / službena vožnja = . 21., Nivo goriva = . 21., Prosečna potrošnja goriva = . 21., Potrošnja goriva = 
www.mobilesolutions.rs
7
Mobile Solutions
Mobile Solutions
22., Ime izveštaja = Prebrza vožnja - evidencija za određeno vozilo. 22., Geofence = . 22., POI = . 22., Ograničenje brzine = Da. 22., Radno vreme = . 22., Vozač = . 22., Privatna / službena vožnja = . 22., Nivo goriva = . 22., Prosečna potrošnja goriva = . 22., Potrošnja goriva = . 23., Ime izveštaja = Prekoračenje brzine - zbirni. 23., Geofence = . 23., POI = . 23., Ograničenje brzine = Da. 23., Radno vreme = . 23., Vozač = . 23., Privatna / službena vožnja = . 23., Nivo goriva = . 23., Prosečna potrošnja goriva = . 23., Potrošnja goriva = . 24., Ime izveštaja = Prekoračena. 24., Geofence = . 24., POI = . 24., Ograničenje brzine = Da. 24., Radno vreme = . 24., Vozač = . 24., Privatna / službena vožnja = . 24., Nivo goriva = . 24., Prosečna potrošnja goriva = . 24., Potrošnja goriva = . 25., Ime izveštaja = Brzi izveštaj za poređenje. 25., Geofence = . 25., POI = . 25., Ograničenje brzine = Da. 25., Radno vreme = . 25., Vozač = . 25., Privatna / službena vožnja = . 25., Nivo goriva = . 25., Prosečna potrošnja goriva = . 25., Potrošnja goriva = . 26., Ime izveštaja = Izveštaj o
Mobile Solutions
brzini. 26., Geofence = . 26., POI = . 26., Ograničenje brzine = Da. 26., Radno vreme = . 26., Vozač = Da. 26., Privatna / službena vožnja = . 26., Nivo goriva = . 26., Prosečna potrošnja goriva = . 26., Potrošnja goriva = . 27., Ime izveštaja = Brzine ispod granice. 27., Geofence = . 27., POI = . 27., Ograničenje brzine = Da. 27., Radno vreme = . 27., Vozač = . 27., Privatna / službena vožnja = . 27., Nivo goriva = . 27., Prosečna potrošnja goriva = . 27., Potrošnja goriva = . 28., Ime izveštaja = Geozone. 28., Geofence = Da. 28., POI = . 28., Ograničenje brzine = . 28., Radno vreme = . 28., Vozač = . 28., Privatna / službena vožnja = . 28., Nivo goriva = . 28., Prosečna potrošnja goriva = . 28., Potrošnja goriva = . 29., Ime izveštaja = Geozona ulaz/izlaz. 29., Geofence = Da. 29., POI = . 29., Ograničenje brzine = . 29., Radno vreme = . 29., Vozač = . 29., Privatna / službena vožnja = . 29., Nivo goriva = . 29., Prosečna potrošnja goriva = . 29., Potrošnja goriva = . 30., Ime izveštaja = Geofence in/out. 30., Geofence = Da. 30., POI = . 30., Ograničenje brzine = . 30., Radno vreme = .
Mobile Solutions
30., Vozač = . 30., Privatna / službena vožnja = . 30., Nivo goriva = . 30., Prosečna potrošnja goriva = . 30., Potrošnja goriva = 
www.mobilesolutions.rs
8
Mobile Solutions
Mobile Solutions
, Ime izveštaja = merged. , Geofence = . , POI = . , Ograničenje brzine = . , Radno vreme = . , Vozač = . , Privatna / službena vožnja = . , Nivo goriva = . , Prosečna potrošnja goriva = . , Potrošnja goriva = . 31., Ime izveštaja = Geozone ulaz/izlaz mod 24 sata. 31., Geofence = Da. 31., POI = . 31., Ograničenje brzine = . 31., Radno vreme = . 31., Vozač = . 31., Privatna / službena vožnja = . 31., Nivo goriva = . 31., Prosečna potrošnja goriva = . 31., Potrošnja goriva = . 32., Ime izveštaja = Geozona ulaz/izlaz (Uklj. / isključ. kontakta). 32., Geofence = Da. 32., POI = . 32., Ograničenje brzine = . 32., Radno vreme = . 32., Vozač = . 32., Privatna / službena vožnja = . 32., Nivo goriva = . 32., Prosečna potrošnja goriva = . 32., Potrošnja goriva = . 33., Ime izveštaja = Geozona ulaz/izlaz. 33., Geofence = Da. 33., POI = . 33., Ograničenje brzine = . 33., Radno vreme = Da. 33., Vozač = . 33., Privatna / službena vožnja = . 33., Nivo goriva = . 33., Prosečna potrošnja goriva = . 33., Potrošnja goriva = . 34., Ime izveštaja = Geozona (dodirni sve). 34., Geofence = Da. 34.,
Mobile Solutions
POI = . 34., Ograničenje brzine = . 34., Radno vreme = . 34., Vozač = . 34., Privatna / službena vožnja = . 34., Nivo goriva = . 34., Prosečna potrošnja goriva = . 34., Potrošnja goriva = . 35., Ime izveštaja = Geozona (dodirni sve) 2. 35., Geofence = Da. 35., POI = . 35., Ograničenje brzine = . 35., Radno vreme = . 35., Vozač = . 35., Privatna / službena vožnja = . 35., Nivo goriva = . 35., Prosečna potrošnja goriva = . 35., Potrošnja goriva = . 36., Ime izveštaja = U geozoni (grupisano). 36., Geofence = Da. 36., POI = . 36., Ograničenje brzine = . 36., Radno vreme = . 36., Vozač = . 36., Privatna / službena vožnja = . 36., Nivo goriva = . 36., Prosečna potrošnja goriva = . 36., Potrošnja goriva = . 37., Ime izveštaja = Devices in geofences. 37., Geofence = Da. 37., POI = . 37., Ograničenje brzine = . 37., Radno vreme = . 37., Vozač = . 37., Privatna / službena vožnja = . 37., Nivo goriva = . 37., Prosečna potrošnja goriva = . 37., Potrošnja goriva = 
www.mobilesolutions.rs
9
Mobile Solutions
Mobile Solutions
38., Ime izveštaja = Dogadjaji. 38., Geofence = . 38., POI = . 38., Ograničenje brzine = . 38., Radno vreme = . 38., Vozač = . 38., Privatna / službena vožnja = . 38., Nivo goriva = . 38., Prosečna potrošnja goriva = . 38., Potrošnja goriva = . 39., Ime izveštaja = Nivo goriva. 39., Geofence = . 39., POI = . 39., Ograničenje brzine = . 39., Radno vreme = . 39., Vozač = . 39., Privatna / službena vožnja = . 39., Nivo goriva = Da. 39., Prosečna potrošnja goriva = . 39., Potrošnja goriva = Da. 40., Ime izveštaja = Punjenje goriva. 40., Geofence = . 40., POI = . 40., Ograničenje brzine = . 40., Radno vreme = . 40., Vozač = . 40., Privatna / službena vožnja = . 40., Nivo goriva = Da. 40., Prosečna potrošnja goriva = . 40., Potrošnja goriva = . 41., Ime izveštaja = Nagli pad nivoa goriva. 41., Geofence = . 41., POI = . 41., Ograničenje brzine = . 41., Radno vreme = . 41., Vozač = . 41., Privatna / službena vožnja = . 41., Nivo goriva = Da. 41., Prosečna potrošnja goriva = . 41., Potrošnja goriva = . 42., Ime izveštaja = Temperatura. 42., Geofence = . 42., POI = . 42., Ograničenje brzine = .
Mobile Solutions
42., Radno vreme = . 42., Vozač = . 42., Privatna / službena vožnja = . 42., Nivo goriva = . 42., Prosečna potrošnja goriva = . 42., Potrošnja goriva = . 43., Ime izveštaja = Temperature with summary. 43., Geofence = . 43., POI = . 43., Ograničenje brzine = . 43., Radno vreme = . 43., Vozač = . 43., Privatna / službena vožnja = . 43., Nivo goriva = . 43., Prosečna potrošnja goriva = . 43., Potrošnja goriva = . 44., Ime izveštaja = Green driving RAG. 44., Geofence = . 44., POI = . 44., Ograničenje brzine = . 44., Radno vreme = . 44., Vozač = . 44., Privatna / službena vožnja = . 44., Nivo goriva = . 44., Prosečna potrošnja goriva = . 44., Potrošnja goriva = . 45., Ime izveštaja = Green driving RAG 2. 45., Geofence = . 45., POI = . 45., Ograničenje brzine = . 45., Radno vreme = . 45., Vozač = . 45., Privatna / službena vožnja = . 45., Nivo goriva = . 45., Prosečna potrošnja goriva = . 45., Potrošnja goriva = . 46., Ime izveštaja = Green driving RAG/Sigurnosn i pojas. 46., Geofence = . 46., POI = . 46., Ograničenje brzine = . 46., Radno vreme = . 46., Vozač = . 46., Privatna / službena vožnja = . 46., Nivo goriva = . 46.,
Mobile Solutions
Prosečna potrošnja goriva = . 46., Potrošnja goriva = . 47., Ime izveštaja = RAG/Geofence. 47., Geofence = . 47., POI = . 47., Ograničenje brzine = . 47., Radno vreme = . 47., Vozač = . 47., Privatna / službena vožnja = . 47., Nivo goriva = . 47., Prosečna potrošnja goriva = . 47., Potrošnja goriva = 
www.mobilesolutions.rs
10
Mobile Solutions
Mobile Solutions
, Ime izveštaja = s. , Geofence = . , POI = . , Ograničenje brzine = . , Radno vreme = . , Vozač = . , Privatna / službena vožnja = . , Nivo goriva = . , Prosečna potrošnja goriva = . , Potrošnja goriva = . 48., Ime izveštaja = Istorija objekta (vozila). 48., Geofence = Da. 48., POI = . 48., Ograničenje brzine = . 48., Radno vreme = . 48., Vozač = . 48., Privatna / službena vožnja = . 48., Nivo goriva = Da. 48., Prosečna potrošnja goriva = . 48., Potrošnja goriva = . 49., Ime izveštaja = Odometar. 49., Geofence = . 49., POI = . 49., Ograničenje brzine = . 49., Radno vreme = . 49., Vozač = . 49., Privatna / službena vožnja = . 49., Nivo goriva = . 49., Prosečna potrošnja goriva = . 49., Potrošnja goriva = . 50., Ime izveštaja = Odometer daily. 50., Geofence = . 50., POI = . 50., Ograničenje brzine = . 50., Radno vreme = . 50., Vozač = . 50., Privatna / službena vožnja = . 50., Nivo goriva = . 50., Prosečna potrošnja goriva = . 50., Potrošnja goriva = . 51., Ime izveštaja = Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno. 51., Geofence = . 51., POI = . 51., Ograničenje brzine = .
Mobile Solutions
51., Radno vreme = . 51., Vozač = . 51., Privatna / službena vožnja = . 51., Nivo goriva = . 51., Prosečna potrošnja goriva = . 51., Potrošnja goriva = . 52., Ime izveštaja = Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno Grafikon. 52., Geofence = . 52., POI = . 52., Ograničenje brzine = . 52., Radno vreme = . 52., Vozač = . 52., Privatna / službena vožnja = . 52., Nivo goriva = . 52., Prosečna potrošnja goriva = . 52., Potrošnja goriva = . 53., Ime izveštaja = Dnevni izveštaj o kretanju. 53., Geofence = . 53., POI = . 53., Ograničenje brzine = . 53., Radno vreme = . 53., Vozač = . 53., Privatna / službena vožnja = . 53., Nivo goriva = . 53., Prosečna potrošnja goriva = . 53., Potrošnja goriva = 
www.mobilesolutions.rs
11
Mobile Solutions
A
Mobile Solutions
55., Ime izveštaja = Poslate komande. 55., Geofence = . 55., POI = . 55., Ograničenje brzine = . 55., Radno vreme = . 55., Vozač = . 55., Privatna / službena vožnja = . 55., Nivo goriva = . 55., Prosečna potrošnja goriva = . 55., Potrošnja goriva = . 56., Ime izveštaja = Instalacija objekata. 56., Geofence = . 56., POI = . 56., Ograničenje brzine = . 56., Radno vreme = . 56., Vozač = . 56., Privatna / službena vožnja = . 56., Nivo goriva = . 56., Prosečna potrošnja goriva = . 56., Potrošnja goriva = . 57., Ime izveštaja = Instalacija offline objekata. 57., Geofence = . 57., POI = . 57., Ograničenje brzine = . 57., Radno vreme = . 57., Vozač = . 57., Privatna / službena vožnja = . 57., Nivo goriva = . 57., Prosečna potrošnja goriva = . 57., Potrošnja goriva = . 58., Ime izveštaja = Offline objekti. 58., Geofence = . 58., POI = . 58., Ograničenje brzine = . 58., Radno vreme = . 58., Vozač = . 58., Privatna / službena vožnja = . 58., Nivo goriva = . 58., Prosečna potrošnja goriva = . 58., Potrošnja goriva = . 59., Ime izveštaja = Utovar/istovar. 59., Geofence = . 59., POI = . 59., Ograničenje brzine
Mobile Solutions
= . 59., Radno vreme = . 59., Vozač = . 59., Privatna / službena vožnja = . 59., Nivo goriva = . 59., Prosečna potrošnja goriva = . 59., Potrošnja goriva = . 60., Ime izveštaja = Geofence stop count. 60., Geofence = Da. 60., POI = . 60., Ograničenje brzine = . 60., Radno vreme = . 60., Vozač = . 60., Privatna / službena vožnja = . 60., Nivo goriva = . 60., Prosečna potrošnja goriva = . 60., Potrošnja goriva = . 61., Ime izveštaja = Broj zaustavljanja geografske zone (smena). 61., Geofence = Da. 61., POI = . 61., Ograničenje brzine = . 61., Radno vreme = Da. 61., Vozač = . 61., Privatna / službena vožnja = . 61., Nivo goriva = . 61., Prosečna potrošnja goriva = . 61., Potrošnja goriva = . 62., Ime izveštaja = Putevi Srbije - 1 (rute). 62., Geofence = . 62., POI = . 62., Ograničenje brzine = Da. 62., Radno vreme = . 62., Vozač = Da. 62., Privatna / službena vožnja = . 62., Nivo goriva = Da. 62., Prosečna potrošnja goriva = . 62., Potrošnja goriva = . 63., Ime izveštaja = Putevi Srbije - 2 (rute. 63., Geofence = . 63., POI = . 63., Ograničenje brzine = Da. 63., Radno vreme = . 63., Vozač
Mobile Solutions
= . 63., Privatna / službena vožnja = . 63., Nivo goriva = . 63., Prosečna potrošnja goriva = . 63., Potrošnja goriva = 
www.mobilesolutions.rs
12
Mobile Solutions
4
Mobile Solutions
, Ime izveštaja = sumarno). , Geofence = . , POI = . , Ograničenje brzine = . , Radno vreme = . , Vozač = . , Privatna / službena vožnja = . , Nivo goriva = . , Prosečna potrošnja goriva = . , Potrošnja goriva = . 64., Ime izveštaja = Birla Prilagođeno. 64., Geofence = Da. 64., POI = . 64., Ograničenje brzine = . 64., Radno vreme = . 64., Vozač = . 64., Privatna / službena vožnja = . 64., Nivo goriva = . 64., Prosečna potrošnja goriva = . 64., Potrošnja goriva = . 65., Ime izveštaja = Automon Prilagođeno. 65., Geofence = Da. 65., POI = . 65., Ograničenje brzine = . 65., Radno vreme = . 65., Vozač = . 65., Privatna / službena vožnja = . 65., Nivo goriva = . 65., Prosečna potrošnja goriva = . 65., Potrošnja goriva = . 66., Ime izveštaja = Troškovi. 66., Geofence = . 66., POI = . 66., Ograničenje brzine = . 66., Radno vreme = . 66., Vozač = . 66., Privatna / službena vožnja = . 66., Nivo goriva = . 66., Prosečna potrošnja goriva = . 66., Potrošnja goriva = . 67., Ime izveštaja = POI - Trajanje zaustavljanja. 67., Geofence = . 67., POI = Da. 67., Ograničenje brzine = . 67., Radno vreme = . 67.,
Mobile Solutions
Vozač = . 67., Privatna / službena vožnja = . 67., Nivo goriva = . 67., Prosečna potrošnja goriva = . 67., Potrošnja goriva = . 68., Ime izveštaja = POI - trajanje praznog hoda. 68., Geofence = . 68., POI = Da. 68., Ograničenje brzine = . 68., Radno vreme = . 68., Vozač = . 68., Privatna / službena vožnja = . 68., Nivo goriva = . 68., Prosečna potrošnja goriva = . 68., Potrošnja goriva = . 69., Ime izveštaja = Čišćenje kolica svakodnevno. 69., Geofence = Da. 69., POI = . 69., Ograničenje brzine = . 69., Radno vreme = . 69., Vozač = . 69., Privatna / službena vožnja = . 69., Nivo goriva = . 69., Prosečna potrošnja goriva = . 69., Potrošnja goriva = . 70., Ime izveštaja = Dnevni pređeni put po vozaču. 70., Geofence = . 70., POI = . 70., Ograničenje brzine = . 70., Radno vreme = . 70., Vozač = Da. 70., Privatna / službena vožnja = Da. 70., Nivo goriva = . 70., Prosečna potrošnja goriva = . 70., Potrošnja goriva = 
www.mobilesolutions.rs
13
Mobile Solutions
1 Opšte informacije
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju vozila,po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Ruti kretanja,
● Brzini,
● Gorivu,
● Efektivnom radu motora,
● Očitanoj kilometraži sa odometra,
● Vozaču koji je upravljao vozilom
www.mobilesolutions.rs
14
Mobile Solutions
1 Opšte informacije
Ruta kretanja (pocetak rute):,  = 2023-11-09 00.09.20. Ruta kretanja (pocetak rute):,  = Potrošnja goriva (GPS):. Ruta kretanja (pocetak rute):,  = 3.38 L. Ruta kretanja (kraj rute):,  = 2023-11-09 13.33.21. Ruta kretanja (kraj rute):,  = Potrošnja goriva (Fuel Level (L)):. Ruta kretanja (kraj rute):,  = . Predeni put (dužina rute):,  = 43.99 km. Predeni put (dužina rute):,  = Potrošnja goriva (Fuel Level (%)):. Predeni put (dužina rute):,  = 6 %. Trajanje pomeranja:,  = 52min 7s. Trajanje pomeranja:,  = Potrošnja goriva (Harsh graph): turing. Trajanje pomeranja:,  = . Mirovanje sredstva za rad (trajanje zaustavljanja):,  = 12h 31min 4s. Mirovanje sredstva za rad (trajanje zaustavljanja):,  = Cena goriva (GPS):. Mirovanje sredstva za rad (trajanje zaustavljanja):,  = 625.87. Maksimalna brzina:,  = 92 kmhh. Maksimalna brzina:,  = Cena goriva (Fuel Level (L)):. Maksimalna brzina:,  = . Prosecna brzina:,  = 46 kmhh. Prosecna brzina:,  = Cena goriva (Fuel Level (%)):. Prosecna brzina:,  = 1110. Brojanje prekoracenja brzine:,  = 13. Brojanje prekoracenja brzine:,
1 Opšte informacije
= Cena (Harsh turing graph): goriva. Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = Efektivni rad (sati motora):. Brojanje prekoracenja brzine:,  = 49min 12s. Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = Efektivni rad (rad motora opterecenjem): pod. Brojanje prekoracenja brzine:,  = 48min 41s. Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = Efektivni rad (motor u praznom hodu rad u mestu):. Brojanje prekoracenja brzine:,  = 9s. Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = Odometar:. Brojanje prekoracenja brzine:,  = 254721.33 km. Brojanje prekoracenja brzine:,  = . Brojanje prekoracenja brzine:,  = Vozaci:. Brojanje prekoracenja brzine:,  = Test vozac 3 (2C000001763C6C01)
www.mobilesolutions.rs
15
Mobile Solutions
2 Opšte informacije (Smena vremena)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju vozila, po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod (izabrana je pomerena smena od 08:00 do 12:00). Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Rastojanju,
● Trajanju pomeranja,
● Trajanju zaustavljanja,
● Efektivnom radu motora,
● Maksimalnoj brzini
● Potrošnji goriva,
izveštaja: Opšte informacije (Smena vremena) Tip
2024-03-25 00.00.00 2024-03-26 00.00.00 (UTC +1)
Smena vremena: 08.00 12.00
izveštaja: Opšte informacije (Smena vremena) Tip
BG 1193-DT, Rastojanje = 10.64 km. BG 1193-DT, Trajanje pomeranja = 21min 55s. BG 1193-DT, Mirovanje sredstva za rad (trajanje zaustavljanja) = 3h 32min 5s. BG 1193-DT, Putevi Srbije 3 (Efektivni rad (sati motora)) = 19min 335. BG 1193-DT, Maksimalna brzina = 59 kmlh. BG 1193-DT, Potrošnja goriva = 0.6 L. BG 1705-UZ, Rastojanje = 10.82 km. BG 1705-UZ, Trajanje pomeranja = 21min 2s. BG 1705-UZ, Mirovanje sredstva za rad (trajanje zaustavljanja) = 3h 31min 49s. BG 1705-UZ, Putevi Srbije 3 (Efektivni rad (sati motora)) = 16min 2s. BG 1705-UZ, Maksimalna brzina = 62 kmlh. BG 1705-UZ, Potrošnja goriva = 0.7L. Caddy BG 1168-MU, Rastojanje = 0 km. Caddy BG 1168-MU, Trajanje pomeranja = Os. Caddy BG 1168-MU, Mirovanje sredstva za rad (trajanje zaustavljanja) = 4h Os. Caddy BG 1168-MU, Putevi Srbije 3 (Efektivni rad (sati motora)) = Os. Caddy BG 1168-MU, Maksimalna brzina = 0 kmhh. Caddy BG 1168-MU, Potrošnja goriva = . Mitshubishi L200 BG 2257-PX, Rastojanje = 1-25 km. Mitshubishi L200 BG 2257-PX, Trajanje pomeranja =
izveštaja: Opšte informacije (Smena vremena) Tip
Smin 55s. Mitshubishi L200 BG 2257-PX, Mirovanje sredstva za rad (trajanje zaustavljanja) = 3h 9min 55s. Mitshubishi L200 BG 2257-PX, Putevi Srbije 3 (Efektivni rad (sati motora)) = 2min 46s. Mitshubishi L200 BG 2257-PX, Maksimalna brzina = 40 kmlh. Mitshubishi L200 BG 2257-PX, Potrošnja goriva = 
www.mobilesolutions.rs
16
Mobile Solutions
3 Opšte informacije (objedinjeno)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila zbirno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
3 Opšte informacije (objedinjeno)
BG 1193-DT, rute) = 2023-11-09 00.05.06. BG 1193-DT, rute) = 2023-11-09 14.16.37. BG 1193-DT, rute) = km. BG 1193-DT, pomeranja = Os. BG 1193-DT, zaustavljanja) = 14h 11min 31s. BG 1193-DT, brzina = 0 kmhh. BG 1193-DT, brzina = 0 kmh. BG 1193-DT, Brojac prekoracenja brzine = . BG 1193-DT, Potrošnja goriva = 0 L. BG 1193-DT, Cena goriva = . BG 1193 -, rute) = 2023-11-09 00-01.21. BG 1193 -, rute) = 2023-11-09 14-20.23. BG 1193 -, rute) = Km. BG 1193 -, pomeranja = Us. BG 1193 -, zaustavljanja) = 14h 19min 2s. BG 1193 -, brzina = kmlh. BG 1193 -, brzina = knh. BG 1193 -, Brojac prekoracenja brzine = . BG 1193 -, Potrošnja goriva = . BG 1193 -, Cena goriva = . DT ext BG 1705-UZ, rute) = 2023-11-09 00.09.20. DT ext BG 1705-UZ, rute) = 2023-11-09 14.24.35. DT ext BG 1705-UZ, rute) = 43.99 km. DT ext BG 1705-UZ, pomeranja = 59min 8s. DT ext BG 1705-UZ, zaustavljanja) = 13h 15min 17s. DT ext BG 1705-UZ, brzina = . DT ext BG 1705-UZ, brzina = 46 kmvh. DT ext BG
3 Opšte informacije (objedinjeno)
1705-UZ, Brojac prekoracenja brzine = 13. DT ext BG 1705-UZ, Potrošnja goriva = . DT ext BG 1705-UZ, Cena goriva = 1110
www.mobilesolutions.rs
17
Mobile Solutions
4 Opšte informacije prilagođene (objedinjeno)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod.Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Zaustavljanju vozila,
● Praznom hodu rada,
● Efektivnom radu,
● Kretanju vozila
● Prekoračenju brzine u toku kretanja.
www.mobilesolutions.rs
18
Mobile Solutions
www.mobilesolutions.rs
19
Mobile Solutions
5 Opšte informacije (spojeno) prilagođeni 2
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila zbirno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Ruti kretanja,
● Zaustavljanjima vozila,
● Brzini kretanja,
● Očitanoj kilometraži sa odometra u vozilu
2023-11-09 00.00.00 2023-11-10 00.00.00 (UTC +1)
BG 1193-DT, rute) = 2023-11-09 00.05.06. BG 1193-DT, rute) = 2023-11-09 23.57.40. BG 1193-DT, rute) = 0 km. BG 1193-DT, pomeranja = Os. BG 1193-DT, zaustavljanja) = 23h 52min 34s. BG 1193-DT, zaustavanja = . BG 1193-DT, brzina = 0 kmh. BG 1193-DT, brzina = kmlh. BG 1193-DT, Brojac prekoracenja brzine = . BG 1193-DT, Odometar = 294829 km. BG 1193 -, rute) = 2023-11-09 00.01.21. BG 1193 -, rute) = 2023-11-09 23.51.28. BG 1193 -, rute) = 0 km. BG 1193 -, pomeranja = Os. BG 1193 -, zaustavljanja) = 23h 5Omin 7s. BG 1193 -, zaustavanja = . BG 1193 -, brzina = kmh. BG 1193 -, brzina = kmlh. BG 1193 -, Brojac prekoracenja brzine = . BG 1193 -, Odometar = . BG 1705-UZ, rute) = 2023-11-09 00.09.20. BG 1705-UZ, rute) = 2023-11-09 23-58.33. BG 1705-UZ, rute) = 87.79 km. BG 1705-UZ, pomeranja = Ih 44min 15s. BG 1705-UZ, zaustavljanja) = 22h 4min 8s. BG 1705-UZ, zaustavanja = . BG 1705-UZ, brzina = 92 kmhh. BG 1705-UZ, brzina = 47 kmlh.
2023-11-09 00.00.00 2023-11-10 00.00.00 (UTC +1)
BG 1705-UZ, Brojac prekoracenja brzine = 29. BG 1705-UZ, Odometar = 254765.31. , rute) = . , rute) = . , rute) = 87.79 km. , pomeranja = Ih 44min 15s. , zaustavljanja) = 69h 46min 49s. , zaustavanja = . , brzina = . , brzina = . , Brojac prekoracenja brzine = 29. , Odometar = 
www.mobilesolutions.rs
20
Mobile Solutions
6 Opšte informacije (spojeno) prilagođeni 3
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod.Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Zaustavljanju vozila,
● Praznom hodu rada,
● Efektivnom radu motora,
● Kretanju,
● Prekoračenju brzine
● Gorivu.
www.mobilesolutions.rs
21
Mobile Solutions
6 Opšte informacije (spojeno) prilagođeni 3
Datum 2023 - 10-30, BG 1705-UZ.Mirovanie sredstva Za rad (trajanje zaustavljanja) = 18h 57min. Datum 2023 - 10-30, Trajanje praznog hoda = . Datum 2023 - 10-30, Efektivni rad (rad motora pod opterecenjem) = 4h S4min 41s. Datum 2023 - 10-30, Putevi Srbije _ (Efektivni rad (sati motora)) = . Datum 2023 - 10-30, Preko Vreme dozvoljene putovanja 4h 58min = brzine 32s. Datum 2023 - 10-30, Vreme Predena razdaljina = 395.54 km 30. Datum 2023 - 10-30, pocetka putovanja = 2023-10 - 30 06.37.11. Datum 2023 - 10-30, Vreme Završetka putovanja = 2023-10- 18.00-11. Datum 2023 - 10-30, Gorivo na pocetku (Fuel Level (9/)) = 49 %. Datum 2023 - 10-30, Gorivo na pocetku kraju (Harsh (Fuel turing Level graph) (L)) = . Datum 2023 - 10-30, Gorivo Gorivo kraju (Fuel Level = 71 %. Datum 2023 - 10-30, Gorivo kraju (Harsh Potrošnja turing goriva = graph) (GPS) 30,42 L. Datum 2023 - 10-30, Potrosnja Potrošnia goriva (Fuel Level Level (L)) (%)) = 39 %. Datum 2023 - 10-30, Potrošnja Prosek goriva = (GPS) 7.69. Datum 2023 - 10-30, Prosek (Fuel Level (%)) goriva = 9.86. Datum 2023 - 10-30, Prosek (Harsh turing goriva = graph). 2023- 10-31, BG
6 Opšte informacije (spojeno) prilagođeni 3
1705-UZ.Mirovanie sredstva Za rad (trajanje zaustavljanja) = ZOh 16min. 2023- 10-31, Trajanje praznog hoda = 14s. 2023- 10-31, Efektivni rad (rad motora pod opterecenjem) = 3h 17min 55s. 2023- 10-31, Putevi Srbije _ (Efektivni rad (sati motora)) = 3h 18min 33s. 2023- 10-31, Preko Vreme dozvoljene putovanja 4h 58min = 3h 42min 25. 2023- 10-31, Vreme Predena razdaljina = 235.22 km 31. 2023- 10-31, pocetka putovanja = 2023-10 - 2023-10 - 31 07.31.23 17.57-56. 2023- 10-31, Vreme Završetka putovanja = . 2023- 10-31, Gorivo na pocetku (Fuel Level (9/)) = 71 %. 2023- 10-31, Gorivo na pocetku kraju (Harsh (Fuel turing Level graph) (L)) = . 2023- 10-31, Gorivo Gorivo kraju (Fuel Level = 38 %. 2023- 10-31, Gorivo kraju (Harsh Potrošnja turing goriva = 18.09 L. 2023- 10-31, Potrosnja Potrošnia goriva (Fuel Level Level (L)) (%)) = 33 %. 2023- 10-31, Potrošnja Prosek goriva = 7.69 UOOkm. 2023- 10-31, Prosek (Fuel Level (%)) goriva = 14.03. 2023- 10-31, Prosek (Harsh turing goriva = . 2023- 11-01, BG 1705-UZ.Mirovanie sredstva Za rad (trajanje zaustavljanja) = 15h 42min 23s. 2023-
6 Opšte informacije (spojeno) prilagođeni 3
11-01, Trajanje praznog hoda = 3min 25s. 2023- 11-01, Efektivni rad (rad motora pod opterecenjem) = 8h Imin 21s. 2023- 11-01, Putevi Srbije _ (Efektivni rad (sati motora)) = 8h Amin 48s. 2023- 11-01, Preko Vreme dozvoljene putovanja 4h 58min = 8h 16min 135 36s. 2023- 11-01, Vreme Predena razdaljina = 578.4 km 2023-11 - 01 06.29-49. 2023- 11-01, pocetka putovanja = 01. 2023- 11-01, Vreme Završetka putovanja = 21.30.24. 2023- 11-01, Gorivo na pocetku (Fuel Level (9/)) = 38 %. 2023- 11-01, Gorivo na pocetku kraju (Harsh (Fuel turing Level graph) (L)) = . 2023- 11-01, Gorivo Gorivo kraju (Fuel Level = 42 %. 2023- 11-01, Gorivo kraju (Harsh Potrošnja turing goriva = . 2023- 11-01, Potrosnja Potrošnia goriva (Fuel Level Level (L)) (%)) = . 2023- 11-01, Potrošnja Prosek goriva = 7.69. 2023- 11-01, Prosek (Fuel Level (%)) goriva = 11.76. 2023- 11-01, Prosek (Harsh turing goriva = . 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, BG 1705-UZ.Mirovanie sredstva Za rad (trajanje zaustavljanja) = 18h 51min 365 17h 24min 49s 23h 55min 46s 23h 44min 13s 138h 53min. 2023 - 11-02 2023- 11-03 2023 -
6 Opšte informacije (spojeno) prilagođeni 3
11-04 11-05, Trajanje praznog hoda = 3min Zmin 285 9min. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Efektivni rad (rad motora pod opterecenjem) = 4h 41min 47s 6h 16min 53s 3min 42s Smin 255 27h 23min 17s. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Putevi Srbije _ (Efektivni rad (sati motora)) = 4h 45min 255 6h 19min Amin 4s Smin 26s 27h. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Preko Vreme dozvoljene putovanja 4h 58min = Sh 8min 10s 6h 35min 7s 4min 7s Smin 41s 28h 323. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Vreme Predena razdaljina = 14 km 02 434.71 2023-11- km 03 06.31.10 2.35 km 2023-11 - 04 07-17-33 4.08 km 2023-11 - 05 1925.44 275. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, pocetka putovanja = 2023-11 - 2023-11- 02 08.13.31 19.02-45 03 04 05. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Vreme Završetka putovanja = 2023-11- 19.31.01 2023-11- 07.4415 2023-11- 20.05.32. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Gorivo na pocetku (Fuel Level (9/)) = 42 % 98 % 44 % 42 % 49 %. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05,
6 Opšte informacije (spojeno) prilagođeni 3
Gorivo na pocetku kraju (Harsh (Fuel turing Level graph) (L)) = . 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Gorivo Gorivo kraju (Fuel Level = 98 % 44% 42 % 42 % 42 %. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Gorivo kraju (Harsh Potrošnja turing goriva = 21,16 L 33.43 L 0.18 L 0.31 L 148.07 L. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Potrosnja Potrošnia goriva (Fuel Level Level (L)) (%)) = 30 % 55 % 2 % 227 %. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Potrošnja Prosek goriva = 7.69 7.69 7.69 UOOkm 7.69 7.69. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Prosek (Fuel Level (%)) goriva = 10.9 12.65 85.18 LOOkm 11.79. 2023 - 11-02 2023- 11-03 2023 - 11-04 11-05, Prosek (Harsh turing goriva = 
www.mobilesolutions.rs
22
Mobile Solutions
7 Opšte informacije (spojeno) prilagođeni 4
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila zbirno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Ruti kretanja vozila,
● Zaustavljanjima vozila,
● Efektivnom radu motora,
● Praznom hodu rada motora.
2023-11-09 00.00.00 2023-11-10 00.00.00 (UTC +1)
BG 1193-DT, rute) = 0 km. BG 1193-DT, zaustavanja = . BG 1193-DT, rute) = 2023-11-09 00.05.06. BG 1193-DT, rute) = 2023-11-09 23.5740. BG 1193-DT, Efektivni rad (rad motora pod.opterecenjem) = Os. BG 1193-DT, Trajanje praznog.hoda = Os. BG 1193-DT, Mirovanje sredstva za rad (trajanje.zaustavljanja) = 23h S2min 34s. BG 1193-DT, Putevi Srbije 3 (Efektivni rad (sati.motora)) = Os. BG 1193 -, rute) = km. BG 1193 -, zaustavanja = . BG 1193 -, rute) = 2023-11-09 00.01.21. BG 1193 -, rute) = 2023-11-09 23.51.28. BG 1193 -, Efektivni rad (rad motora pod.opterecenjem) = Os. BG 1193 -, Trajanje praznog.hoda = Os. BG 1193 -, Mirovanje sredstva za rad (trajanje.zaustavljanja) = 23h SOmin 7s. BG 1193 -, Putevi Srbije 3 (Efektivni rad (sati.motora)) = Os. DT_ext, rute) = . DT_ext, zaustavanja = . DT_ext, rute) = . DT_ext, rute) = . DT_ext, Efektivni rad (rad motora pod.opterecenjem) = . DT_ext, Trajanje praznog.hoda = . DT_ext, Mirovanje sredstva za rad
2023-11-09 00.00.00 2023-11-10 00.00.00 (UTC +1)
(trajanje.zaustavljanja) = . DT_ext, Putevi Srbije 3 (Efektivni rad (sati.motora)) = . BG 1705-UZ, rute) = 87.79 km. BG 1705-UZ, zaustavanja = . BG 1705-UZ, rute) = 2023-11-09 00.09.20. BG 1705-UZ, rute) = 2023-11-09 23.58.33. BG 1705-UZ, Efektivni rad (rad motora pod.opterecenjem) = Ih 38min 16s. BG 1705-UZ, Trajanje praznog.hoda = 17s. BG 1705-UZ, Mirovanje sredstva za rad (trajanje.zaustavljanja) = . BG 1705-UZ, Putevi Srbije 3 (Efektivni rad (sati.motora)) = Ih 38min 55s. , rute) = 87.79 km. , zaustavanja = . , rute) = . , rute) = . , Efektivni rad (rad motora pod.opterecenjem) = 1h 38min 165. , Trajanje praznog.hoda = 17s. , Mirovanje sredstva za rad (trajanje.zaustavljanja) = 69h 46min 495. , Putevi Srbije 3 (Efektivni rad (sati.motora)) = Ih 38min 55s
www.mobilesolutions.rs
23
Mobile Solutions
8 Opšte informacije (objedinjene) prilagodene 5
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila zbirno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Kretanju vozila,
● Zustavljanju vozila,
● Efektivnom radu vozila,
● Napuštanju geozone,
● Očitavanju podataka sa odometra iz vozila
Za početnu i krajnju tačku vožene rute u toku odabranog vremenskog perioda, definisana je precizna koordinata lokacije i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa.
8 Opšte informacije (objedinjene) prilagodene 5
BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Predeni put (dužina rute) = 1379.93 km. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Broj zaustavanja = . BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetak = 2023-10-30 00-09.31. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetna pozicija = 44.643462 20.911205. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Kraj = 2023-11-05 23-54-47. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Krajnji položaj = 44.643517, 20.911132. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5
8 Opšte informacije (objedinjene) prilagodene 5
2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Efektivni rad (rad motora opterecenjem) pod = 19h 46min 21s. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Geofence out count = . BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Mirovanje sredstva za rad (trajanje zaustavljanja) = 146h 30min 49s. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Putevi Srbije 3 (Efektivni rad (sati motora)) = 19h 46min 28s. BG 1193- DT, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Odometar = 294725 km. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Predeni put (dužina rute) = 1386.42 km. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30
8 Opšte informacije (objedinjene) prilagodene 5
00.00.00 2023-11-06 00.00.00 (UTC +1).Broj zaustavanja = . BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetak = 2023-10-30 00-07.36. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetna pozicija = 44.643508 20.911243. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Kraj = 2023-11-05 23.50-15. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Krajnji položaj = 44643538 20.911263. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Efektivni rad (rad motora opterecenjem) pod = . BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06
8 Opšte informacije (objedinjene) prilagodene 5
00.00.00 (UTC +1).Geofence out count = . BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Mirovanje sredstva za rad (trajanje zaustavljanja) = 147h 18min 52s. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Putevi Srbije 3 (Efektivni rad (sati motora)) = 19h 2Omin 47s. BG 1193 - DT_ext, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Odometar = . BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Predeni put (dužina rute) = 1925.44 km. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Broj zaustavanja = 95. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetak = 2023-10-30
8 Opšte informacije (objedinjene) prilagodene 5
00.03.30. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetna pozicija = 44.64155, 20.93875. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Kraj = 2023-11-05 23.50.20. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Krajnji položaj = 44.643545 20.911313. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Efektivni rad (rad motora opterecenjem) pod = 27h 23min 17s. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Geofence out count = . BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Mirovanje sredstva za rad (trajanje zaustavljanja) = 138h 53min 19s. BG 1705 - UZ, Tip
8 Opšte informacije (objedinjene) prilagodene 5
izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Putevi Srbije 3 (Efektivni rad (sati motora)) = 27h 33min 14s. BG 1705 - UZ, Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Odometar = 254346.11 km. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Predeni put (dužina rute) = 4691.79 km. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Broj zaustavanja = 246. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetak = . , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Pocetna pozicija = . , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Kraj = . , Tip izveštaja: Opšte informacije (objedinjene)
8 Opšte informacije (objedinjene) prilagodene 5
prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Krajnji položaj = . , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Efektivni rad (rad motora opterecenjem) pod = 66h 21min 21s. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Geofence out count = . , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Mirovanje sredstva za rad (trajanje zaustavljanja) = 432h 43min Os. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Putevi Srbije 3 (Efektivni rad (sati motora)) = 66h 4Omin 29s. , Tip izveštaja: Opšte informacije (objedinjene) prilagodene 5 2023-10-30 00.00.00 2023-11-06 00.00.00 (UTC +1).Odometar = 
www.mobilesolutions.rs
24
Mobile Solutions
9 Vožnje i zaustavljanja
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, za definisani vremenski interval.
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Zatim je prikazan podatak o vozaču koji je upravljao vozilom, pređeni putu između zaustavljanja, maksimalna brzina, prosečna brzina i protošnja goriva u toku kretanja.
Drugi deo izveštaja daje sumarni prikaz prethodnih podataka za definisani vremenski interval i to podatke o:
9 Vožnje i zaustavljanja
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
25
Mobile Solutions
9 Vožnje i zaustavljanja
Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 00-00-21. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06. Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = 10h 35min 21s. Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 44.64354520.911313. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 10-35-42. Kretanje, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 10-47-09. Kretanje, Voziloz: BG 1705-UZ..Trajanje = . Kretanje, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ..Predeni put (dužina rute) =
9 Vožnje i zaustavljanja
. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 42 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna.brzina = 23 knh. Kretanje, Voziloz: BG 1705-UZ..Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 10-47-09. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 10-49.45. Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = Zmin 36s. Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3 (2C000001763C6C01). Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 10-49-45. Kretanje, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 10-49.53. Kretanje, Voziloz: BG
9 Vožnje i zaustavljanja
1705-UZ..Trajanje = . Kretanje, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = 0-01 km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 7kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna.brzina = knh. Kretanje, Voziloz: BG 1705-UZ..Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 10-49-53. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 12-09-53. Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = Ih 2Omin Os. Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3 (2c000001763C6C01). Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 887377. Zaustavljeno, Voziloz: BG
9 Vožnje i zaustavljanja
1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06. Kretanje, Voziloz: BG 1705-UZ..Kraj = 2023-11-06. Kretanje, Voziloz: BG 1705-UZ..Trajanje = 125. Kretanje, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = 0.02 km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 10 kmhh. Kretanje, Voziloz: BG 1705-UZ.Prosecna.brzina = . Kretanje, Voziloz: BG 1705-UZ..Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 12-10-05. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 12-14-12. Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = Amin 7s. Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3.
9 Vožnje i zaustavljanja
Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 44.6571,20.887547. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06. Kretanje, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 12-22.10. Kretanje, Voziloz: BG 1705-UZ..Trajanje = . Kretanje, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ..Vozac = Test vozac. Kretanje, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 44 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna.brzina = 24 knvh. Kretanje, Voziloz: BG 1705-UZ..Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 12-22-10. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 12-24-19.
9 Vožnje i zaustavljanja
Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = . Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 20.916235. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06. Kretanje, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 12-28.06. Kretanje, Voziloz: BG 1705-UZ..Trajanje = Bmin 47s. Kretanje, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = 1.73 km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 48 kmhh. Kretanje, Voziloz: BG 1705-UZ.Prosecna.brzina = 17 knh.
9 Vožnje i zaustavljanja
Kretanje, Voziloz: BG 1705-UZ..Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ..Pocetak = 2023-11-06 12-28-06. Zaustavljeno, Voziloz: BG 1705-UZ..Kraj = 2023-11-06 23-49-14. Zaustavljeno, Voziloz: BG 1705-UZ..Trajanje = 11h 21min 85. Zaustavljeno, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ..Vozac = Test vozac 3. Zaustavljeno, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 44-643487 20.911192. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna.brzina = . Zaustavljeno, Voziloz: BG 1705-UZ..Potrosnja goriva = . Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Pocetak = Predeni put (duzina rute):. Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Kraj = Predeni put (duzina rute):. Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Trajanje = Predeni put (duzina rute):. Predeni put (duzina rute):, Voziloz: BG
9 Vožnje i zaustavljanja
1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Predeni put (duzina rute):. Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Vozac = 11.03 km Potrošnja goriva (GPS):. Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = 0.85 L. Predeni put (duzina rute):, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = 0.85 L. Predeni put (duzina rute):, Voziloz: BG 1705-UZ.Prosecna.brzina = . Predeni put (duzina rute):, Voziloz: BG 1705-UZ..Potrosnja goriva = . Trajanje pomeranja:, Voziloz: BG 1705-UZ..Pocetak = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ..Kraj = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ..Trajanje = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ..Vozac = 23min 545. Trajanje pomeranja:, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:,
9 Vožnje i zaustavljanja
Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Prosecna.brzina = . Trajanje pomeranja:, Voziloz: BG 1705-UZ..Potrosnja goriva = . Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Pocetak = Mirovanje sredstva Za rad (trajanje zaustavljanja):. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Kraj = Mirovanje sredstva Za rad (trajanje zaustavljanja):. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Trajanje = Mirovanje sredstva Za rad (trajanje zaustavljanja):. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Mirovanje sredstva Za rad (trajanje zaustavljanja):. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Vozac = 23h 24min 51s. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Potrošnja goriva (Fuel Level (%)):.
9 Vožnje i zaustavljanja
Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Potrošnja goriva (Fuel Level (%)):. Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Prosecna.brzina = . Mirovanje sredstva Za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ..Potrosnja goriva = . Maksimalna brzina:, Voziloz: BG 1705-UZ..Pocetak = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ..Kraj = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ..Trajanje = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ..Vozac = Potrosnja goriva (Harsh. Maksimalna brzina:, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = graph): turing. Maksimalna brzina:, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = graph): turing. Maksimalna brzina:, Voziloz: BG 1705-UZ.Prosecna.brzina = . Maksimalna brzina:, Voziloz: BG
9 Vožnje i zaustavljanja
1705-UZ..Potrosnja goriva = . Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Pocetak = Prosecna brzina: 21 kmh. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Kraj = Prosecna brzina: 21 kmh. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Trajanje = Prosecna brzina: 21 kmh. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Prosecna brzina: 21 kmh. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Vozac = Cena goriva (GPS): 156.9. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Cena goriva (GPS): 156.9. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Cena goriva (GPS): 156.9. Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ.Prosecna.brzina = . Prosecna brzina: 21 kmh, Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz:
9 Vožnje i zaustavljanja
BG 1705-UZ..Vozac = Cena goriva (Fuel Level (%)): 185. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Cena goriva (Fuel Level (%)): 185. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Cena goriva (Fuel Level (%)): 185. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Cena goriva (Harsh turing graph):. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Cena goriva (Harsh turing graph):. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Cena goriva (Harsh turing graph):. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad
9 Vožnje i zaustavljanja
mestu) = . , Voziloz: BG 1705-UZ..Vozac = Efektivni rad (sati motora): 23min 385 Efektivni rad (rad motora pod opterecenjem): 23min 95. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Efektivni rad (sati motora): 23min 385 Efektivni rad (rad motora pod opterecenjem): 23min 95. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Efektivni rad (sati motora): 23min 385 Efektivni rad (rad motora pod opterecenjem): 23min 95. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Efektivni rad (motor u praznom hodu radu mestu): 255. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Efektivni rad (motor u praznom hodu radu mestu): 255. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Efektivni rad (motor u praznom hodu radu mestu): 255. ,
9 Vožnje i zaustavljanja
Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . Total Odometer:, Voziloz: BG 1705-UZ..Pocetak = Total Odometer:. Total Odometer:, Voziloz: BG 1705-UZ..Kraj = Total Odometer:. Total Odometer:, Voziloz: BG 1705-UZ..Trajanje = Total Odometer:. Total Odometer:, Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = Total Odometer:. Total Odometer:, Voziloz: BG 1705-UZ..Vozac = . Total Odometer:, Voziloz: BG 1705-UZ..Predeni put (dužina rute) = . Total Odometer:, Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = . Total Odometer:, Voziloz: BG 1705-UZ.Prosecna.brzina = 11-11 km. Total Odometer:, Voziloz: BG 1705-UZ..Potrosnja goriva = 11-11 km. , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Total Mileage: 11 km. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Total Mileage: 11 km. , Voziloz: BG
9 Vožnje i zaustavljanja
1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Total Mileage: 11 km. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Trip odometer: 0m. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Trip odometer: 0m. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Trip odometer: 0m. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Odometar Pocetak: 254346.11 km. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Odometar Pocetak: 254346.11 km. , Voziloz: BG 1705-UZ.Polozaj
9 Vožnje i zaustavljanja
zaustavljanja.Maksimalna brzina = Odometar Pocetak: 254346.11 km. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = . , Voziloz: BG 1705-UZ..Pocetak = . , Voziloz: BG 1705-UZ..Kraj = . , Voziloz: BG 1705-UZ..Trajanje = . , Voziloz: BG 1705-UZ..Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ..Vozac = Odometar Kraj: 254357.22 km. , Voziloz: BG 1705-UZ..Predeni put (dužina rute) = Odometar Kraj: 254357.22 km. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja.Maksimalna brzina = Odometar Kraj: 254357.22 km. , Voziloz: BG 1705-UZ.Prosecna.brzina = . , Voziloz: BG 1705-UZ..Potrosnja goriva = 
www.mobilesolutions.rs
26
Mobile Solutions
10 Vožnje i zaustavljanja / Geozone
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, za definisani vremenski interval.
10 Vožnje i zaustavljanja / Geozone
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Ukoliko se vozilo zaustavilo unutar geozone, umesto koordinata biće prikazan naziv geozone koji je takođe klikabilan. Zatim je prikazan podatak o vozaču koji je upravljao vozilom, pređeni putu između zaustavljanja, maksimalna brzina, prosečna brzina i protošnja goriva u toku kretanja.
Drugi deo izveštaja daje sumarni prikaz prethodnih podataka za definisani vremenski interval i to podatke o:
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
27
Mobile Solutions
Status Kretanje, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-00-15. Status Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 16-02-12. Status Kretanje, Voziloz: BG 1705-UZ.Trajanje = . Status Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Status Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac 3 (2c000001763C6C01). Status Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = 04km. Status Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 15 kmfh. Status Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = Kmh. Status Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-02-12. Zaustavljeno, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 16-04-40. Zaustavljeno, Voziloz: BG 1705-UZ.Trajanje = Zmin 285. Zaustavljeno, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = Imin 285. Zaustavljeno, Voziloz: BG 1705-UZ.Vozac = Test vozac. Zaustavljeno, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = .
Mobile Solutions
Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 44-78930320 480983. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-04-40. Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 16-09-24. Kretanje, Voziloz: BG 1705-UZ.Trajanje = Amin 44s. Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac 3 (2c000001763C6C01). Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = 0.48 km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = . Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = . U zoni, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-08-07. U zoni, Voziloz: BG 1705-UZ.Kraj = . U zoni, Voziloz: BG 1705-UZ.Trajanje = . U zoni, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = .
Mobile Solutions
U zoni, Voziloz: BG 1705-UZ.Vozac = . U zoni, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . U zoni, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = Mapsoft. U zoni, Voziloz: BG 1705-UZ.Prosecna brzina = . U zoni, Voziloz: BG 1705-UZ.Potrosnja goriva = . Izvan zone, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-09-13. Izvan zone, Voziloz: BG 1705-UZ.Kraj = . Izvan zone, Voziloz: BG 1705-UZ.Trajanje = . Izvan zone, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Izvan zone, Voziloz: BG 1705-UZ.Vozac = . Izvan zone, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Izvan zone, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = Mapsoft. Izvan zone, Voziloz: BG 1705-UZ.Prosecna brzina = . Izvan zone, Voziloz: BG 1705-UZ.Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07. Zaustavljeno, Voziloz: BG 1705-UZ.Kraj = . Zaustavljeno, Voziloz: BG 1705-UZ.Trajanje = . Zaustavljeno, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad
Mobile Solutions
mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ.Vozac = . Zaustavljeno, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = 16-09-24. , Voziloz: BG 1705-UZ.Kraj = 2023-11-07. , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Test vozac 3. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 478532 20 480902. , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-33.51. Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 16.45.44. Kretanje, Voziloz: BG 1705-UZ.Trajanje = . Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad
Mobile Solutions
mestu) = . Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac 3 (2C000001763C6C01). Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 128 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = 61 kmh. Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = 3 L. Zaustavljeno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 16-45.44. Zaustavljeno, Voziloz: BG 1705-UZ.Kraj = 2023-11-07. Zaustavljeno, Voziloz: BG 1705-UZ.Trajanje = 6min 51s. Zaustavljeno, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ.Vozac = Test vozac (2C000001763C6C01). Zaustavljeno, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 44 707505 20.56781. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ.Pocetak =
Mobile Solutions
2023-11-07 16-52-35. Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 17-36-58. Kretanje, Voziloz: BG 1705-UZ.Trajanje = Amin 23s. Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac. Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 145 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = kmh. Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 17-36-58. Zaustavljeno, Voziloz: BG 1705-UZ.Kraj = 2023-11-07. Zaustavljeno, Voziloz: BG 1705-UZ.Trajanje = 42min 5s. Zaustavljeno, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ.Vozac = Test vozac 3. Zaustavljeno, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 665087, 20.923957. Zaustavljeno,
Mobile Solutions
Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07. Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 18.24.26. Kretanje, Voziloz: BG 1705-UZ.Trajanje = Smin 235. Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = 2 7km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 43 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = . Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = . Zaustavljeno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 18-24.26. Zaustavljeno, Voziloz: BG 1705-UZ.Kraj = 2023-11-07. Zaustavljeno, Voziloz: BG 1705-UZ.Trajanje = . Zaustavljeno, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Zaustavljeno, Voziloz: BG 1705-UZ.Vozac = Test vozac. Zaustavljeno, Voziloz: BG 1705-UZ.Predeni (duzina
Mobile Solutions
rute) put = . Zaustavljeno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 44.643533 20.911177. Zaustavljeno, Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavljeno, Voziloz: BG 1705-UZ.Potrosnja goriva = . Kretanje, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 18.33.27. Kretanje, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 18.33.31. Kretanje, Voziloz: BG 1705-UZ.Trajanje = . Kretanje, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Kretanje, Voziloz: BG 1705-UZ.Vozac = Test vozac 3. Kretanje, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = km. Kretanje, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 9 kmh. Kretanje, Voziloz: BG 1705-UZ.Prosecna brzina = 8 kmh. Kretanje, Voziloz: BG 1705-UZ.Potrosnja goriva = . Zaustavlieno, Voziloz: BG 1705-UZ.Pocetak = 2023-11-07 18.33.31. Zaustavlieno, Voziloz: BG 1705-UZ.Kraj = 2023-11-07 23.35.56. Zaustavlieno, Voziloz: BG 1705-UZ.Trajanje = Sh 2min. Zaustavlieno, Voziloz: BG 1705-UZ.Efektivni rad (motor
Mobile Solutions
praznom hodu rad mestu) = 27s. Zaustavlieno, Voziloz: BG 1705-UZ.Vozac = Test vozac. Zaustavlieno, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Zaustavlieno, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 44.643593 20-911148. Zaustavlieno, Voziloz: BG 1705-UZ.Prosecna brzina = . Zaustavlieno, Voziloz: BG 1705-UZ.Potrosnja goriva = . Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Pocetak = Predeni put (dužina rute):. Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Kraj = Predeni put (dužina rute):. Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Trajanje = . Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Vozac = 68.19 km Potrošnja goriva (GPS):. Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 5-24 L. Predeni put (dužina rute):, Voziloz: BG 1705-UZ.Prosecna brzina = . Predeni put (dužina
Mobile Solutions
rute):, Voziloz: BG 1705-UZ.Potrosnja goriva = . Trajanje pomeranja:, Voziloz: BG 1705-UZ.Pocetak = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Kraj = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Trajanje = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = Trajanje pomeranja:. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Vozac = Ih 6min 31s Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Trajanje pomeranja:, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . Trajanje pomeranja:, Voziloz: BG 1705-UZ.Prosecna brzina = . Trajanje pomeranja:, Voziloz: BG 1705-UZ.Potrosnja goriva = . Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Pocetak = Mirovanje sredstva za rad (trajanje zaustavljanja):. Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Kraj = Mirovanje sredstva za rad (trajanje zaustavljanja):. Mirovanje sredstva za rad (trajanje
Mobile Solutions
zaustavljanja):, Voziloz: BG 1705-UZ.Trajanje = Mirovanje sredstva za rad (trajanje zaustavljanja):. Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = Mirovanje sredstva za rad (trajanje zaustavljanja):. Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Vozac = Potrošnja goriva (Fuel Level (%)):. Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 3 %. Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Prosecna brzina = . Mirovanje sredstva za rad (trajanje zaustavljanja):, Voziloz: BG 1705-UZ.Potrosnja goriva = . Maksimalna brzina:, Voziloz: BG 1705-UZ.Pocetak = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ.Kraj = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ.Trajanje = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG
Mobile Solutions
1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = Maksimalna brzina:. Maksimalna brzina:, Voziloz: BG 1705-UZ.Vozac = 145 knh Potrošnja goriva (Harsh turing graph):. Maksimalna brzina:, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Maksimalna brzina:, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . Maksimalna brzina:, Voziloz: BG 1705-UZ.Prosecna brzina = . Maksimalna brzina:, Voziloz: BG 1705-UZ.Potrosnja goriva = . Prosecna brzina:, Voziloz: BG 1705-UZ.Pocetak = Prosecna brzina:. Prosecna brzina:, Voziloz: BG 1705-UZ.Kraj = Prosecna brzina:. Prosecna brzina:, Voziloz: BG 1705-UZ.Trajanje = Prosecna brzina:. Prosecna brzina:, Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = Prosecna brzina:. Prosecna brzina:, Voziloz: BG 1705-UZ.Vozac = 54 kmh Cena goriva (GPS):. Prosecna brzina:, Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . Prosecna brzina:, Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 970.15. Prosecna brzina:, Voziloz: BG 1705-UZ.Prosecna brzina = . Prosecna
Mobile Solutions
brzina:, Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Cena goriva (Fuel Level (L)):. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Cena goriva (Fuel Level (%)):. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 555. , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . ,
Mobile Solutions
Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Cena goriva (Harsh turing graph):. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Efektivni rad (sati motora):. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG
Mobile Solutions
1705-UZ.Vozac = Efektivni rad (rad motora pod. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = opterecenjem):. , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = Ih Amin 35s. , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = . , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = 2min 165. , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Efektivni rad (motor praznom hodu. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = rad mestu):. , Voziloz:
Mobile Solutions
BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = . , Voziloz: BG 1705-UZ.Pocetak = . , Voziloz: BG 1705-UZ.Kraj = . , Voziloz: BG 1705-UZ.Trajanje = . , Voziloz: BG 1705-UZ.Efektivni rad (motor praznom hodu rad mestu) = . , Voziloz: BG 1705-UZ.Vozac = Mileage: Trip odometer:. , Voziloz: BG 1705-UZ.Predeni (duzina rute) put = . , Voziloz: BG 1705-UZ.Polozaj zaustavljanja Maksimalna brzina = . , Voziloz: BG 1705-UZ.Prosecna brzina = . , Voziloz: BG 1705-UZ.Potrosnja goriva = 
www.mobilesolutions.rs
28
Mobile Solutions
11 Vožnje i zaustavljanja / Vozaci
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, po vozaču za definisani vremenski interval.
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima, definisano po vozaču koji je upravljao vozilom/a u zadatom vremenskom okviru. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Zatim je prikazan podatak o pređeni putu i protošnji goriva u toku kretanja.
11 Vožnje i zaustavljanja / Vozaci
Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, po vozaču za definisani vremenski interval i to podatke o:
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
29
Mobile Solutions
2023-11-06 00-00-21, Kraj. = 2023-11-06 10-3542. 2023-11-06 00-00-21, Kraj.Trajanje = 10h 35min 21s. 2023-11-06 00-00-21, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.643545 20.911313. 2023-11-06 00-00-21, Kraj.Potrosnja goriva = . 2023-11-06 00-00-21, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 00-00-21, Kraj.Zaustavljeno = Kretanje. 2023-11-06 10-35-42, Kraj. = 2023-11-06 10-47-09. 2023-11-06 10-35-42, Kraj.Trajanje = . 2023-11-06 10-35-42, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 5.42 km. 2023-11-06 10-35-42, Kraj.Potrosnja goriva = . 2023-11-06 10-35-42, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 10-35-42, Kraj.Zaustavljeno = Zaustavljeno. 2023-11-06 10-47-09, Kraj. = 2023-11-06 10-49.45. 2023-11-06 10-47-09, Kraj.Trajanje = Zmin 365. 2023-11-06 10-47-09, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44-657003. 2023-11-06 10-47-09, Kraj.Potrosnja goriva = . 2023-11-06 10-47-09, Kraj.BG 1705-UZ = . 2023-11-06 10-47-09,
Mobile Solutions
Kraj.Zaustavljeno = . 2023-11-06 10-49.45, Kraj. = 2023-11-06 10-49-53. 2023-11-06 10-49.45, Kraj.Trajanje = . 2023-11-06 10-49.45, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 0.01 km. 2023-11-06 10-49.45, Kraj.Potrosnja goriva = . 2023-11-06 10-49.45, Kraj.BG 1705-UZ = BG 1705 UZ. 2023-11-06 10-49.45, Kraj.Zaustavljeno = Kretanje. , Kraj. = . , Kraj.Trajanje = . , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = . , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = BG 1705-UZ. , Kraj.Zaustavljeno = Zaustavlieno. 2023-11-06 10-49-53, Kraj. = 2023-11-06 12-09-53. 2023-11-06 10-49-53, Kraj.Trajanje = Ih 2Omin Os. 2023-11-06 10-49-53, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.657137, 20.887377. 2023-11-06 10-49-53, Kraj.Potrosnja goriva = . 2023-11-06 10-49-53, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 10-49-53, Kraj.Zaustavljeno = Kretanje. 2023-11-06 12-09-53, Kraj. = 2023-11-06 12-10-05. 2023-11-06 12-09-53, Kraj.Trajanje = 125. 2023-11-06
Mobile Solutions
12-09-53, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 0-.02 km. 2023-11-06 12-09-53, Kraj.Potrosnja goriva = . 2023-11-06 12-09-53, Kraj.BG 1705-UZ = BG 1705 UZ. 2023-11-06 12-09-53, Kraj.Zaustavljeno = Zaustavljeno. 202311-06 12-10.05, Kraj. = 2023-11-06 12.1412. 202311-06 12-10.05, Kraj.Trajanje = Amin 7s. 202311-06 12-10.05, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.657120 887547. 202311-06 12-10.05, Kraj.Potrosnja goriva = 0 L. 202311-06 12-10.05, Kraj.BG 1705-UZ = BG 1705-UZ. 202311-06 12-10.05, Kraj.Zaustavljeno = Kretanje. 2023-11-06 12-14-12, Kraj. = 2023-11-06 12-22-10. 2023-11-06 12-14-12, Kraj.Trajanje = Zmin 585. 2023-11-06 12-14-12, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 3.74 km. 2023-11-06 12-14-12, Kraj.Potrosnja goriva = . 2023-11-06 12-14-12, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 12-14-12, Kraj.Zaustavljeno = Zaustavljeno. 2023-11-06 12-22-10, Kraj. = 2023-11-06 12-24-19. 2023-11-06 12-22-10, Kraj.Trajanje
Mobile Solutions
= . 2023-11-06 12-22-10, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.657353,20-916235. 2023-11-06 12-22-10, Kraj.Potrosnja goriva = . 2023-11-06 12-22-10, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 12-22-10, Kraj.Zaustavljeno = Kretanje. 2023-11-06 12-24-19, Kraj. = 2023-11-06 12-28-06. 2023-11-06 12-24-19, Kraj.Trajanje = . 2023-11-06 12-24-19, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 1-73 km. 2023-11-06 12-24-19, Kraj.Potrosnja goriva = . 2023-11-06 12-24-19, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-06 12-24-19, Kraj.Zaustavljeno = Zaustavljeno. , Kraj. = 2023-11-07 07-49.36. , Kraj.Trajanje = . , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.64348720.911192. , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = BG 1705-UZ. , Kraj.Zaustavljeno = Kretanje. 2023-11-07 07-49-36, Kraj. = 2023-11-07 07-54-16. 2023-11-07 07-49-36, Kraj.Trajanje = Amin 40s. 2023-11-07 07-49-36, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 216 km. 2023-11-07
Mobile Solutions
07-49-36, Kraj.Potrosnja goriva = 3L. 2023-11-07 07-49-36, Kraj.BG 1705-UZ = . 2023-11-07 07-49-36, Kraj.Zaustavljeno = Zaustavljeno. 2023-11-07 07-54-16, Kraj. = 2023-11-07 07-56-10. 2023-11-07 07-54-16, Kraj.Trajanje = Imin 545. 2023-11-07 07-54-16, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.64219, 20-897618. 2023-11-07 07-54-16, Kraj.Potrosnja goriva = . 2023-11-07 07-54-16, Kraj.BG 1705-UZ = BG 1705 UZ. 2023-11-07 07-54-16, Kraj.Zaustavljeno = Kretanje. , Kraj. = . , Kraj.Trajanje = 2Smin 53s. , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 35 km. , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = BG 1705-UZ. , Kraj.Zaustavljeno = Zaustavljeno. 2023-11-07 08-22-03, Kraj. = 2023-11-07 08-27-04. 2023-11-07 08-22-03, Kraj.Trajanje = Smin Is. 2023-11-07 08-22-03, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.6659620.611642. 2023-11-07 08-22-03, Kraj.Potrosnja goriva = . 2023-11-07 08-22-03, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-07
Mobile Solutions
08-22-03, Kraj.Zaustavljeno = Kretanje. 2023-11-07 08-27-04, Kraj. = . 2023-11-07 08-27-04, Kraj.Trajanje = 12min 6s. 2023-11-07 08-27-04, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 16-61 km. 2023-11-07 08-27-04, Kraj.Potrosnja goriva = . 2023-11-07 08-27-04, Kraj.BG 1705-UZ = BG 1705-UZ. 2023-11-07 08-27-04, Kraj.Zaustavljeno = Zaustavljeno. , Kraj. = 2023-11-07 08.41-53. , Kraj.Trajanje = Zmin 435. , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44 780083 20-504838. , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = BG 1705-UZ. , Kraj.Zaustavljeno = Kretanje. , Kraj. = . , Kraj.Trajanje = 13s. , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = . , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = BG 1705-UZ. , Kraj.Zaustavljeno = Zaustavljeno. 2023-11-07 08-42-06, Kraj. = 2023-11-07 08.43-19. 2023-11-07 08-42-06, Kraj.Trajanje = Imin 13s. 2023-11-07 08-42-06, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44.780373 20.503547. 2023-11-07 08-42-06, Kraj.Potrosnja goriva
Mobile Solutions
= 0 L. 2023-11-07 08-42-06, Kraj.BG 1705-UZ = BG 1705-UZ BG 1705-UZ. 2023-11-07 08-42-06, Kraj.Zaustavljeno = Kretanje. 2023-11-07 08.43-19, Kraj. = 2023-11-07 08.44-20. 2023-11-07 08.43-19, Kraj.Trajanje = . 2023-11-07 08.43-19, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 0-01 km. 2023-11-07 08.43-19, Kraj.Potrosnja goriva = 2 L. 2023-11-07 08.43-19, Kraj.BG 1705-UZ = BG 1705 UZ. 2023-11-07 08.43-19, Kraj.Zaustavljeno = Zaustavljeno Kretanje. 2023-11-07 08.44.20, Kraj. = 2023-11-07 08.45.23. 2023-11-07 08.44.20, Kraj.Trajanje = Imin 35. 2023-11-07 08.44.20, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 44 780447 20.50315. 2023-11-07 08.44.20, Kraj.Potrosnja goriva = . 2023-11-07 08.44.20, Kraj.BG 1705-UZ = . 2023-11-07 08.44.20, Kraj.Zaustavljeno = . 2023-11-07 08-45.23, Kraj. = 2023-11-07 08-57-24 417-.02 km. 2023-11-07 08-45.23, Kraj.Trajanje = 12min. 2023-11-07 08-45.23, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = . 2023-11-07
Mobile Solutions
08-45.23, Kraj.Potrosnja goriva = . 2023-11-07 08-45.23, Kraj.BG 1705-UZ = Predeni put (dužina rute):. 2023-11-07 08-45.23, Kraj.Zaustavljeno = Potrošnja goriva (GPS): 3207 L. Trajanje pomeranja:, Kraj. = Trajanje pomeranja:. Trajanje pomeranja:, Kraj.Trajanje = Trajanje pomeranja:. Trajanje pomeranja:, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = Trajanje pomeranja:. Trajanje pomeranja:, Kraj.Potrosnja goriva = Trajanje pomeranja:. Trajanje pomeranja:, Kraj.BG 1705-UZ = Trajanje pomeranja:. Trajanje pomeranja:, Kraj.Zaustavljeno = Trajanje pomeranja:. Potrošnja goriva (Fuel Level (L)):, Kraj. = 183h 1Omin 8s 145 kmh. Potrošnja goriva (Fuel Level (L)):, Kraj.Trajanje = Potrošnja goriva (Fuel Level (L)):. Potrošnja goriva (Fuel Level (L)):, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = Mirovanje sredstva Za fad (trajanje Zaustavljanja):. Potrošnja goriva (Fuel Level (L)):, Kraj.Potrosnja goriva = Potrošnja goriva (Fuel Level (%)): 51 %. Potrošnja goriva (Fuel Level (L)):, Kraj.BG 1705-UZ = Potrošnja goriva (Fuel Level (%)): 51 %. Potrošnja goriva (Fuel Level (L)):,
Mobile Solutions
Kraj.Zaustavljeno = Maksimalna brzina:. Potrošnja goriva (Harsh turing graph):, Kraj. = Potrošnja goriva (Harsh turing graph):. Potrošnja goriva (Harsh turing graph):, Kraj.Trajanje = Potrošnja goriva (Harsh turing graph):. Potrošnja goriva (Harsh turing graph):, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = Prosecna brzina:. Potrošnja goriva (Harsh turing graph):, Kraj.Potrosnja goriva = Cena goriva (GPS): 593278. Potrošnja goriva (Harsh turing graph):, Kraj.BG 1705-UZ = Cena goriva (GPS): 593278. Potrošnja goriva (Harsh turing graph):, Kraj.Zaustavljeno = 18 kmh. , Kraj. = . , Kraj.Trajanje = Cena goriva (Fuel Level (%)): Cena goriva (Harsh turing graph): Efektivni rad (sati motora):. , Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = 9435. , Kraj.Potrosnja goriva = . , Kraj.BG 1705-UZ = . , Kraj.Zaustavljeno = 7h 28min 265. 7h 13min 135, Kraj. = 7h 13min 135. 7h 13min 135, Kraj.Trajanje = Efektivni rad (motor Odometar: Vozaci:. 7h 13min 135, Kraj.Polozaj zaustavljanja Predeni (duzina rute) put = rad mestu):. 7h 13min 135, Kraj.Potrosnja goriva = 254765.31 km. 7h 13min 135, Kraj.BG 1705-UZ = 254765.31 km. 7h 13min 135, Kraj.Zaustavljeno =
Mobile Solutions
praznom hodu Test vozac 3 (2C000001763C6C01)
www.mobilesolutions.rs
30
Mobile Solutions
12 Vožnje i zaustavljanja / Vozaci (Poslovno)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, po vozaču za definisani vremenski interval.
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima, definisano po vozaču koji je upravljao vozilom/a u zadatom vremenskom okviru, kada je vožnja po tipu bila definisana kao poslovna. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Zatim je prikazan podatak o pređeni putu i protošnji goriva u toku kretanja.
12 Vožnje i zaustavljanja / Vozaci (Poslovno)
Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, po vozaču za definisani vremenski interval i to podatke o:
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
31
Mobile Solutions
Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 07-29-49. Kretanje, 2023-11-06 07-29-49. = 2023-11-06 08-18-43. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = 48min 54s. Kretanje, 2023-11-06 07-29-49. = 53.93 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 08.18.43. Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-06 08.20-44. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = 2min Is. Zaustavljeno, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Zaustavljeno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 08-20-44. Kretanje, 2023-11-06 07-29-49. = 2023-11-06 08-25-30. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = Amin 46s. Kretanje, 2023-11-06 07-29-49. = 0.35 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = . Kretanje, 2023-11-06
Mobile Solutions
07-29-49. = . , 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 08.25.30. , 2023-11-06 07-29-49. = . , 2023-11-06 07-29-49.7h 25min 25 = Smin Is. , 2023-11-06 07-29-49. = 417809120.500348. , 2023-11-06 07-29-49.BG 1193-DT = BG 1193 DT. , 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = BG 1193-DT Kretanje 2023-11-06 08.30-31. Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-06 08.30-31. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = . Zaustavljeno, 2023-11-06 07-29-49. = 1.3 km. Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Zaustavljeno, 2023-11-06 07-29-49. = . Zaustavlieno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 08.38-.28. Zaustavlieno, 2023-11-06 07-29-49. = 2023-11-06 08.38-28. Zaustavlieno, 2023-11-06 07-29-49.7h 25min 25 = 7h Smin 85. Zaustavlieno, 2023-11-06 07-29-49. = 44 78440520.481858. Zaustavlieno, 2023-11-06 07-29-49.BG 1193-DT = 2023-11-06 15.43-36.
Mobile Solutions
Zaustavlieno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-06 15.43.36. Kretanje, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 07-29-49.7h 25min 25 = Imin 7s. Kretanje, 2023-11-06 07-29-49. = 0.05 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . , 2023-11-06 00-04-47.2023-11-06 00-04-47 = BG 1193-DT Zaustavljeno 2023-11-06 15.44-43. , 2023-11-06 07-29-49. = 2023-11-06 15,44-43. , 2023-11-06 07-29-49.7h 25min 25 = 45h S9min 565. , 2023-11-06 07-29-49. = . , 2023-11-06 07-29-49.BG 1193-DT = 2023-11-08 13.44-39 BG 1193 DT. , 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 13.44.39. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 13.53-08. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = . Kretanje, 2023-11-06 07-29-49. = 2.06 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06
Mobile Solutions
07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 13-53-08. Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-08 13-54-09. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = Imin Is. Zaustavljeno, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Zaustavljeno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 13-54-09. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 14.23-49. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = 29min 40s. Kretanje, 2023-11-06 07-29-49. = 21.46 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = . Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-08 14.40-26. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = 16min 37s. Zaustavljeno, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT.
Mobile Solutions
Zaustavljeno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 14-40-26. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 14-44-37. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = Amin 11s. Kretanje, 2023-11-06 07-29-49. = 0.27 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = . Kretanje, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 14.4437. Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-08 14.47-08. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = Zmin 31s. Zaustavljeno, 2023-11-06 07-29-49. = 44.892687 20 672248. Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Zaustavljeno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 14.47-08. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 15.17-52. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = . Kretanje, 2023-11-06 07-29-49. = 20-39 km. Kretanje, 2023-11-06
Mobile Solutions
07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . Zaustavlieno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 15.17-52. Zaustavlieno, 2023-11-06 07-29-49. = . Zaustavlieno, 2023-11-06 07-29-49.7h 25min 25 = Imin Is. Zaustavlieno, 2023-11-06 07-29-49. = 44.80510820.477467. Zaustavlieno, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Zaustavlieno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 15.18.53. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 15.22-01. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = Bmin 85. Kretanje, 2023-11-06 07-29-49. = 0.64 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . Zaustavlieno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = . Zaustavlieno, 2023-11-06 07-29-49. = 2023-11-08 15-22-07. Zaustavlieno, 2023-11-06 07-29-49.7h 25min 25 = . Zaustavlieno, 2023-11-06 07-29-49. = 44.80235820.47143. Zaustavlieno,
Mobile Solutions
2023-11-06 07-29-49.BG 1193-DT = BG 1193 DT. Zaustavlieno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 15.22-07. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 15.28-50. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = . Kretanje, 2023-11-06 07-29-49. = 1.05 km. Kretanje, 2023-11-06 07-29-49.BG 1193-DT = BG 1193-DT. Kretanje, 2023-11-06 07-29-49. = . Zaustavljeno, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 15.28-50. Zaustavljeno, 2023-11-06 07-29-49. = 2023-11-08 15.29-43. Zaustavljeno, 2023-11-06 07-29-49.7h 25min 25 = 535. Zaustavljeno, 2023-11-06 07-29-49. = 44-791892. Zaustavljeno, 2023-11-06 07-29-49.BG 1193-DT = . Zaustavljeno, 2023-11-06 07-29-49. = . Kretanje, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2023-11-08 15.29.43. Kretanje, 2023-11-06 07-29-49. = 2023-11-08 15.32-43. Kretanje, 2023-11-06 07-29-49.7h 25min 25 = Bmin Os. Kretanje, 2023-11-06 07-29-49. = .
Mobile Solutions
Kretanje, 2023-11-06 07-29-49.BG 1193-DT = . Kretanje, 2023-11-06 07-29-49. = . Potrošnja goriva (GPS): 10-99 L, 2023-11-06 00-04-47.2023-11-06 00-04-47 = Predeni (duzina rute): Trajanje pomeranja: put. Potrošnja goriva (GPS): 10-99 L, 2023-11-06 07-29-49. = Potrošnja goriva (Fuel Level (%)): 15 %. Potrošnja goriva (GPS): 10-99 L, 2023-11-06 07-29-49.7h 25min 25 = Mirovanje sredstva za rad (trajanje zaustavljanja): Maksimalna brzina:. Potrošnja goriva (GPS): 10-99 L, 2023-11-06 07-29-49. = Potrošnja goriva (Fuel Consumed): 0/. Potrošnja goriva (GPS): 10-99 L, 2023-11-06 07-29-49.BG 1193-DT = 109.87 km 2h 36min 525 123 kmh Cena goriva (GPS): 1648. Potrošnja goriva (GPS): 10-99 L, 2023-11-06 07-29-49. = . Prosecna brzina:, 2023-11-06 00-04-47.2023-11-06 00-04-47 = Prosecna brzina:. Prosecna brzina:, 2023-11-06 07-29-49. = Prosecna brzina:. Prosecna brzina:, 2023-11-06 07-29-49.7h 25min 25 = Prosecna brzina:. Prosecna brzina:, 2023-11-06 07-29-49. = Prosecna brzina:. Prosecna brzina:, 2023-11-06 07-29-49.BG 1193-DT =
Mobile Solutions
Prosecna brzina:. Prosecna brzina:, 2023-11-06 07-29-49. = Prosecna brzina:. Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 00-04-47.2023-11-06 00-04-47 = Cena (Fuel Level (%)): 2250 goriva. Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 07-29-49. = Cena (Fuel Level (%)): 2250 goriva. Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 07-29-49.7h 25min 25 = Cena goriva (Fuel Consumed):. Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 07-29-49. = . Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 07-29-49.BG 1193-DT = . Cena (Fuel Level (%)): 2250 goriva, 2023-11-06 07-29-49. = . 2h 8min 585, 2023-11-06 00-04-47.2023-11-06 00-04-47 = 2h 8min 585. 2h 8min 585, 2023-11-06 07-29-49. = 2h 8min 585. 2h 8min 585, 2023-11-06 07-29-49.7h 25min 25 = Efektivni rad (rad motora pod opterecenjem): Efektivni rad (motoru praznom hodu. 2h 8min 585, 2023-11-06 07-29-49. = radu mestu): Sloba (0100550087E0456E). 2h 8min 585, 2023-11-06 07-29-49.BG 1193-DT = radu mestu): Sloba (0100550087E0456E). 2h 8min 585,
Mobile Solutions
2023-11-06 07-29-49. = 
www.mobilesolutions.rs
32
Mobile Solutions
13 Vožnje i zaustavljanja / Vozaci (Private)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, po vozaču za definisani vremenski interval.
13 Vožnje i zaustavljanja / Vozaci (Private)
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima, definisano po vozaču koji je upravljao vozilom/a u zadatom vremenskom okviru a kada je vožnja po tipu bila definisana kaoprivatna. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Zatim je prikazan podatak o pređeni putu i protošnji goriva u toku kretanja.
Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, po vozaču za definisani vremenski interval i to podatke o:
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini, potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
33
Mobile Solutions
14 Pojednostavljeni izveštaj Vozi i zaustavlja
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo.
Prvi deo izveštaja daje detaljan prikaz zaustavljanja i kretanja, po segmentima. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Zatim je prikazan podatak o maksimalnoj brzini u datom segmentu kretanja i vozaču koji je upravljao vozilom u zadatom vremenskom okviru. Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, za definisani vremenski interval i to podatke o:
14 Pojednostavljeni izveštaj Vozi i zaustavlja
● Pređenom putu,
● Kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Ubrzanju,
● Kočenju,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su upravljali vozilom u zadatom vremenskom intervalu.
www.mobilesolutions.rs
34
Mobile Solutions
2023-11-20 00.00.00 (UTC +1), 1 = 2023-11-20 00.00.00 (UTC +1). 2023-11-20 00.00.00 (UTC +1), 2 = 2023-11-20 00.00.00 (UTC +1). 2023-11-20 00.00.00 (UTC +1), 3 = 2023-11-20 00.00.00 (UTC +1). 2023-11-20 00.00.00 (UTC +1), 4 = 2023-11-20 00.00.00 (UTC +1). 2023-11-20 00.00.00 (UTC +1), 5 = 2023-11-20 00.00.00 (UTC +1). 2023-11-20 00.00.00 (UTC +1), 6 = 2023-11-20 00.00.00 (UTC +1). Voziloz:, 1 = . Voziloz:, 2 = BG 1705-UZ. Voziloz:, 3 = BG 1705-UZ. Voziloz:, 4 = . Voziloz:, 5 = . Voziloz:, 6 = . Status, 1 = Pocetak. Status, 2 = Kraj. Status, 3 = Trajanje. Status, 4 = Maksimalna brzina. Status, 5 = Polozaj zaustavljanja. Status, 6 = Vozac. Zaustavljeno, 1 = 2023-11-13 00.07.44. Zaustavljeno, 2 = 2023-11-17 07.29.33. Zaustavljeno, 3 = . Zaustavljeno, 4 = . Zaustavljeno, 5 = 44.64134520.938692. Zaustavljeno, 6 = . Kretanje, 1 = 2023-11-17 07-29.33. Kretanje, 2 = 2023-11-17 07-29-50. Kretanje, 3 = 17s. Kretanje, 4 = 16 kmh. Kretanje, 5 = . Kretanje, 6 = Test
Mobile Solutions
vozac 3 (2C000001763C6C01). Zaustavljeno, 1 = 2023-11-17 07-29-50. Zaustavljeno, 2 = 2023-11-17 07-33-54. Zaustavljeno, 3 = Amin 4s. Zaustavljeno, 4 = . Zaustavljeno, 5 = 44-64137 20-938867. Zaustavljeno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 07.33.54. Kretanje, 2 = 2023-11-17 07.3453. Kretanje, 3 = 59s. Kretanje, 4 = . Kretanje, 5 = . Kretanje, 6 = . Zaustavljeno, 1 = 2023-11-17 07-34-53. Zaustavljeno, 2 = 2023-11-17 07-37-54. Zaustavljeno, 3 = . Zaustavljeno, 4 = . Zaustavljeno, 5 = 44-6415, 20-938672. Zaustavljeno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 07-37-54. Kretanje, 2 = 2023-11-17 07-45-45. Kretanje, 3 = Zmin 51s. Kretanje, 4 = . Kretanje, 5 = . Kretanje, 6 = . Zaustavljeno, 1 = . Zaustavljeno, 2 = 2023-11-17 07-49-00. Zaustavljeno, 3 = . Zaustavljeno, 4 = . Zaustavljeno, 5 = 20-930048. Zaustavljeno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 07-49-00. Kretanje,
Mobile Solutions
2 = 2023-11-17 08-48-24. Kretanje, 3 = . Kretanje, 4 = 130 kmh. Kretanje, 5 = . Kretanje, 6 = . Zaustavljeno, 1 = 2023-11-17 08.48.24. Zaustavljeno, 2 = 2023-11-17 18.32.42. Zaustavljeno, 3 = 9h Amin 185. Zaustavljeno, 4 = . Zaustavljeno, 5 = 4478568220 48053. Zaustavljeno, 6 = . Kretanje, 1 = 2023-11-17 18.32.42. Kretanje, 2 = 2023-11-17 18-49-20. Kretanje, 3 = 16min 385. Kretanje, 4 = 41 kmh. Kretanje, 5 = . Kretanje, 6 = Test vozac 3 (2C000001763C6C01). Zaustavljeno, 1 = 2023-11-17 18.49.20. Zaustavljeno, 2 = . Zaustavljeno, 3 = emin 9s. Zaustavljeno, 4 = . Zaustavljeno, 5 = 4481415820.483693. Zaustavljeno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 18.57.29. Kretanje, 2 = 2023-11-17 19.06.07. Kretanje, 3 = Smin 385. Kretanje, 4 = 38 kmh. Kretanje, 5 = . Kretanje, 6 = Test vozac. Zaustavljeno, 1 = 2023-11-17 19-06-07. Zaustavljeno, 2 = 2023-11-17 19-10-38. Zaustavljeno, 3 = Amin 31s. Zaustavljeno, 4 = . Zaustavljeno, 5 = 44-804127 20-499062.
Mobile Solutions
Zaustavljeno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 19-10.38. Kretanje, 2 = . Kretanje, 3 = 8min 39s. Kretanje, 4 = . Kretanje, 5 = . Kretanje, 6 = . Zaustavlieno, 1 = . Zaustavlieno, 2 = 2023-11-17 19-20-02. Zaustavlieno, 3 = 455. Zaustavlieno, 4 = . Zaustavlieno, 5 = . Zaustavlieno, 6 = Test vozac 3 (2C000001763C6C01). Kretanje, 1 = 2023-11-17 19.20-02. Kretanje, 2 = 2023-11-17 19-25-56. Kretanje, 3 = Smin 545. Kretanje, 4 = 45 kmh. Kretanje, 5 = . Kretanje, 6 = Test vozac 3 (2C000001763C6C01). Zaustavljeno, 1 = 2023-11-17 19.25.56. Zaustavljeno, 2 = 2023-11-17 19.26.41. Zaustavljeno, 3 = 45s. Zaustavljeno, 4 = . Zaustavljeno, 5 = 44.78383220 501152. Zaustavljeno, 6 = . Kretanje, 1 = 2023-11-17 19.26.41. Kretanje, 2 = 2023-11-17 20-10-25. Kretanje, 3 = 43min 44s. Kretanje, 4 = . Kretanje, 5 = . Kretanje, 6 = Test vozac 3 (2C000001763C6C01). Zaustavljeno, 1 = 2023-11-17 20.10.25. Zaustavljeno, 2 = . Zaustavljeno, 3 = 2min 49s.
Mobile Solutions
Zaustavljeno, 4 = . Zaustavljeno, 5 = 44.64203 20.914038. Zaustavljeno, 6 = . Kretanje, 1 = . Kretanje, 2 = 2023-11-17 20-17-00. Kretanje, 3 = Bmin 465. Kretanje, 4 = 37 kmh. Kretanje, 5 = . Kretanje, 6 = Test vozac 3 (2C000001763C6C01). Zaustavljeno, 1 = 2023-11-17 20-17-00. Zaustavljeno, 2 = 2023-11-17 20-21-15. Zaustavljeno, 3 = Amin 155. Zaustavljeno, 4 = . Zaustavljeno, 5 = 44-64362220-911017. Zaustavljeno, 6 = Test vozac 3 (2c000001763C6C01). Kretanje, 1 = . Kretanje, 2 = 2023-11-17 20.21.16. Kretanje, 3 = . Kretanje, 4 = . Kretanje, 5 = . Kretanje, 6 = . Zaustavlieno, 1 = . Zaustavlieno, 2 = 2023-11-19 23-53-06. Zaustavlieno, 3 = . Zaustavlieno, 4 = . Zaustavlieno, 5 = 44-643707,20-911062. Zaustavlieno, 6 = Test vozac 3 (2C000001763C6C01). , 1 = 2023-11-17 20.21.16. , 2 = . , 3 = . , 4 = . , 5 = . , 6 = . Predeni (dužina rute): put, 1 = Predeni (dužina rute): put. Predeni (dužina rute): put, 2 = Predeni (dužina rute): put. Predeni (dužina rute): put, 3 = 130.73 km. Predeni
Mobile Solutions
(dužina rute): put, 4 = Potrošnja goriva (GPS):. Predeni (dužina rute): put, 5 = Potrošnja goriva (GPS):. Predeni (dužina rute): put, 6 = 10.05 L. Trajanje pomeranja:, 1 = Trajanje pomeranja:. Trajanje pomeranja:, 2 = Trajanje pomeranja:. Trajanje pomeranja:, 3 = 2h 31min 155. Trajanje pomeranja:, 4 = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:, 5 = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:, 6 = . Mirovanje sredstva za rad (trajanje Zaustavljanja):, 1 = Mirovanje sredstva za rad (trajanje Zaustavljanja):. Mirovanje sredstva za rad (trajanje Zaustavljanja):, 2 = Mirovanje sredstva za rad (trajanje Zaustavljanja):. Mirovanje sredstva za rad (trajanje Zaustavljanja):, 3 = 165h 13min 565. Mirovanje sredstva za rad (trajanje Zaustavljanja):, 4 = Potrošnja goriva (Fuel Level (%)):. Mirovanje sredstva za rad (trajanje Zaustavljanja):, 5 = Potrošnja goriva (Fuel Level (%)):. Mirovanje sredstva za rad (trajanje Zaustavljanja):, 6 = 21 %. Maksimalna brzina:, 1 = Maksimalna brzina:. Maksimalna brzina:, 2 = Maksimalna brzina:. Maksimalna brzina:, 3 = 130 kmh. Maksimalna brzina:,
Mobile Solutions
4 = Potrošnja goriva (Harsh graph): turing. Maksimalna brzina:, 5 = Potrošnja goriva (Harsh graph): turing. Maksimalna brzina:, 6 = . Prosecna brzina:, 1 = Prosecna brzina:. Prosecna brzina:, 2 = Prosecna brzina:. Prosecna brzina:, 3 = 54 knvh. Prosecna brzina:, 4 = Cena goriva (GPS):. Prosecna brzina:, 5 = . Prosecna brzina:, 6 = 1859.81. Brojanje prekoracenja brzine:, 1 = Brojanje prekoracenja brzine:. Brojanje prekoracenja brzine:, 2 = Brojanje prekoracenja brzine:. Brojanje prekoracenja brzine:, 3 = . Brojanje prekoracenja brzine:, 4 = Cena goriva (Fuel Level (L)):. Brojanje prekoracenja brzine:, 5 = Cena goriva (Fuel Level (L)):. Brojanje prekoracenja brzine:, 6 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = . , 6 = 3885. Brojanje oštrog ubrzanja:, 1 = Brojanje oštrog ubrzanja:. Brojanje oštrog ubrzanja:, 2 = Brojanje oštrog ubrzanja:. Brojanje oštrog ubrzanja:, 3 = . Brojanje oštrog ubrzanja:, 4 = Cena goriva (Fuel Level (%)): Cena goriva (Harsh turing graph):. Brojanje oštrog ubrzanja:, 5 = Cena goriva (Fuel Level (%)): Cena goriva (Harsh turing graph):. Brojanje oštrog ubrzanja:, 6 = . Brojanje oštrog kocenja:, 1 = Brojanje oštrog kocenja:. Brojanje oštrog kocenja:,
Mobile Solutions
2 = Brojanje oštrog kocenja:. Brojanje oštrog kocenja:, 3 = . Brojanje oštrog kocenja:, 4 = . Brojanje oštrog kocenja:, 5 = . Brojanje oštrog kocenja:, 6 = . , 1 = . , 2 = . , 3 = . , 4 = Efektivni rad (sati motora):. , 5 = Efektivni rad (rad motora pod opterecenjem):. , 6 = 2h 8min 435. , 1 = . , 2 = . , 3 = . , 4 = Efektivni rad (motor praznom hodu mestu):. , 5 = Efektivni rad (motor praznom hodu mestu):. , 6 = 52s. , 1 = . , 2 = . , 3 = . , 4 = Total Odometer:. , 5 = Total Odometer:. , 6 = 131.46 km. Trip odometer:, 1 = Trip odometer:. Trip odometer:, 2 = Trip odometer:. Trip odometer:, 3 = Trip odometer:. Trip odometer:, 4 = Total Mileage:. Trip odometer:, 5 = . Trip odometer:, 6 = 130 km
www.mobilesolutions.rs
35
Mobile Solutions
15 Drive time
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila zbirno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
www.mobilesolutions.rs
36
Mobile Solutions
16 Zaustavljanja
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, u formi koja je prikazana na slici ispod.
Prvi deo izveštaja daje detaljnu listu zaustavljanja, po segmentima. Za svako zaustavljanje definisana je precizna koordinata lokacije na kojoj se vozilo zaustavilo i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Prikazan je podatak o početku i kraju vremenskog intervala u kom je vozilo bilo zaustavljeno, trajanje tog intervala, efektivni rad motora u toku mirovanja vozila kao i podatak o prijavljenom vozaču. Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, za definisani vremenski interval i to podatke o:
16 Zaustavljanja
● Pređenom putu, kretanju vozila,
● Mirovanju vozila,
● Brzini,
● Potrošnji goriva,
● Efektivnim satima rada motora,
● Očitavanjima kilometraže sa odometra
● Vozaču odnosno vozačima koji su bili prijavljeni na vozilu u zadatom vremenskom intervalu.
www.mobilesolutions.rs
37
Mobile Solutions
Tip, 1 = Tip. Tip, 2 = Tip. Tip, 3 = Tip. Tip, 4 = Tip. Tip, 5 = Tip. Vozilo?:, 1 = . Vozilo?:, 2 = . Vozilo?:, 3 = . Vozilo?:, 4 = . Vozilo?:, 5 = . Pocetak, 1 = Kraj. Pocetak, 2 = Trajanje. Pocetak, 3 = Efektivni rad (motoru praznom hodu. Pocetak, 4 = Vozac. Pocetak, 5 = Polozaj Zaustavljanja. 2023-11-21 00-07-16, 1 = . 2023-11-21 00-07-16, 2 = . 2023-11-21 00-07-16, 3 = . 2023-11-21 00-07-16, 4 = Sloba (0100550087E0456E). 2023-11-21 00-07-16, 5 = 44.66524820-924145. 2023-11-21 09.30-00, 1 = 2023-11-21 09-35.39. 2023-11-21 09.30-00, 2 = Smin 395. 2023-11-21 09.30-00, 3 = . 2023-11-21 09.30-00, 4 = Sloba (0100550087E0456E). 2023-11-21 09.30-00, 5 = 44.86310820.367922. 2023-11-21 09.35.58, 1 = 2023-11-21 11-06.24. 2023-11-21 09.35.58, 2 = . 2023-11-21 09.35.58, 3 = . 2023-11-21 09.35.58, 4 = Sloba (0100550087E0456E). 2023-11-21 09.35.58, 5 = . 2023-11-21 11-13.42, 1 = 2023-11-21 11-15.31. 2023-11-21 11-13.42, 2 = Imin
Mobile Solutions
49s. 2023-11-21 11-13.42, 3 = . 2023-11-21 11-13.42, 4 = Sloba (0100550087E0456E). 2023-11-21 11-13.42, 5 = 44.873377 20-345175. , 1 = 2023-11-21 11-27.01. , 2 = Smin 41s. , 3 = . , 4 = Sloba (0100550087E0456E). , 5 = 44 872108,20.3358. 2023-11-21 11-27-22, 1 = 2023-11-21 11-42.41. 2023-11-21 11-27-22, 2 = 15min 195. 2023-11-21 11-27-22, 3 = . 2023-11-21 11-27-22, 4 = Sloba (0100550087E0456E). 2023-11-21 11-27-22, 5 = 44.871975,20-336185. 2023-11-21 11.56.47, 1 = 2023-11-21 12-54.58. 2023-11-21 11.56.47, 2 = . 2023-11-21 11.56.47, 3 = . 2023-11-21 11.56.47, 4 = Sloba (0100550087F0456E). 2023-11-21 11.56.47, 5 = 44.94066220.28259. 2023-11-21 13-34-59, 1 = 2023-11-21 13.41.33. 2023-11-21 13-34-59, 2 = 6min 345. 2023-11-21 13-34-59, 3 = . 2023-11-21 13-34-59, 4 = Sloba (0100550087E0456E). 2023-11-21 13-34-59, 5 = 45.309685, 19.825805. 2023-11-21 13.42-03, 1 = . 2023-11-21 13.42-03, 2 =
Mobile Solutions
. 2023-11-21 13.42-03, 3 = . 2023-11-21 13.42-03, 4 = Sloba (0100550087E0456E). 2023-11-21 13.42-03, 5 = 45.309282,19.826012. Predeni put (duzina rute):, 1 = Predeni put (duzina rute):. Predeni put (duzina rute):, 2 = . Predeni put (duzina rute):, 3 = 155.74 km Potrošnja goriva (GPS):. Predeni put (duzina rute):, 4 = . Predeni put (duzina rute):, 5 = . Trajanje pomeranja:, 1 = Trajanje pomeranja:. Trajanje pomeranja:, 2 = . Trajanje pomeranja:, 3 = 2h 3Omin 165 Potrošnja goriva (Fuel Level (%)):. Trajanje pomeranja:, 4 = . Trajanje pomeranja:, 5 = 10 %. Mirovanje sredstva za rad (trajanje zaustavljanja):, 1 = Mirovanje sredstva za rad (trajanje zaustavljanja):. Mirovanje sredstva za rad (trajanje zaustavljanja):, 2 = . Mirovanje sredstva za rad (trajanje zaustavljanja):, 3 = Potrošnja goriva (Fuel Consumed):. Mirovanje sredstva za rad (trajanje zaustavljanja):, 4 = . Mirovanje sredstva za rad (trajanje zaustavljanja):, 5 = . Maksimalna brzina:, 1 = Maksimalna brzina:. Maksimalna brzina:, 2 = . Maksimalna brzina:, 3 = 128 kmh Cena goriva (GPS):. Maksimalna
Mobile Solutions
brzina:, 4 = . Maksimalna brzina:, 5 = 2336.06. Prosecna brzina:, 1 = . Prosecna brzina:, 2 = . Prosecna brzina:, 3 = 60 knh Cena goriva (Fuel Level (%)):. Prosecna brzina:, 4 = . Prosecna brzina:, 5 = 1500. , 1 = . , 2 = . , 3 = Cena goriva (Fuel Consumed):. , 4 = . , 5 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = 2h 21min 485. , 1 = . , 2 = . , 3 = Efektivni rad (sati motora):. , 4 = Efektivni rad (rad motora pod opterecenjem):. , 5 = 2h 21min 41s. , 1 = . , 2 = . , 3 = Efektivni rad (motor u praznom hodu rad. , 4 = mestu):. , 5 = Os. , 1 = . , 2 = . , 3 = Total Mileage:. , 4 = . , 5 = 155 km. , 1 = . , 2 = . , 3 = Trip Odometer:. , 4 = . , 5 = . , 1 = . , 2 = . , 3 = Total Odometer:. , 4 = . , 5 = 156.05 Km. , 1 = . , 2 = . , 3 = Vozaci:. , 4 = . , 5 = Sloba (0100550087E0456E)
www.mobilesolutions.rs
38
Mobile Solutions
17 Putni list
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, u formi koja je prikazana na slici ispod.
Prvi deo izveštaja daje detaljnu listu kretanja, po segmentima. Za svako kretanje, tj.predjenu rutu izmedju dva zaustavljanja, definisana je precizna koordinata početne i krajnje tačke rute i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa. Prikazan je podatak o trajanju tog intervala u kom se vozilo kretalo, pređeni put, podatak o prijavljenom vozaču i detaljni podaci o potrošnji goriva. Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, za definisani vremenski interval i to podatke o:
17 Putni list
● Pređenom putu,
● Vozaču,
● Kretanju vozila,
● Potrošnji goriva.
www.mobilesolutions.rs
39
Mobile Solutions
17 Putni list
Ih 25min, BG 1193-DT. = Pozicija A 44.665072. Ih 25min, BG 1193-DT.Pozicija B = 44.863108 20-367922. Ih 25min, BG 1193-DT.Predeni (duzina rute) put = 79.99 km. Ih 25min, BG 1193-DT.Vozac = Sloba (0100550087E0456E). Ih 25min, BG 1193-DT.Potrosnja goriva (GPS) = 8 L. Ih 25min, BG 1193-DT. = . Ih 25min, BG 1193-DT.Cena goriva (GPS) = 1199.91. Ih 25min, BG 1193-DT.Cena goriva (Fuel Level (%)) = . Ih 25min, BG 1193-DT.Datum 2023-11-21 08-04-25 = Potrosnja goriva Potrosnja goriva (Fuel Cena goriva (Fuel (Fuel Level (%)) Consumed) Consumed) 2023-11-21. Ih 25min, BG 1193-DT. = . 19s, BG 1193-DT. = 20.367965. 19s, BG 1193-DT.Pozicija B = 44-862832 20.36807. 19s, BG 1193-DT.Predeni (duzina rute) put = . 19s, BG 1193-DT.Vozac = Sloba (0100550087E0456E). 19s, BG 1193-DT.Potrosnja goriva (GPS) = . 19s, BG 1193-DT. = . 19s, BG 1193-DT.Cena goriva (GPS) = 0-39. 19s, BG 1193-DT.Cena goriva (Fuel Level (%)) = . 19s, BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21 11-06-.24. 19s,
17 Putni list
BG 1193-DT. = . , BG 1193-DT. = 44 862878 20-367803. , BG 1193-DT.Pozicija B = 44 873377 20-345175. , BG 1193-DT.Predeni (duzina rute) put = 2-27 km. , BG 1193-DT.Vozac = Sloba (0100550087E0456E). , BG 1193-DT.Potrosnja goriva (GPS) = 0.23 L. , BG 1193-DT. = . , BG 1193-DT.Cena goriva (GPS) = . , BG 1193-DT.Cena goriva (Fuel Level (%)) = 900. , BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21 11-15.31. , BG 1193-DT. = . Imin 49s, BG 1193-DT. = 20-341167. Imin 49s, BG 1193-DT.Pozicija B = 20-3358. Imin 49s, BG 1193-DT.Predeni (duzina rute) put = 0.57 km. Imin 49s, BG 1193-DT.Vozac = Sloba (0100550087E0456E). Imin 49s, BG 1193-DT.Potrosnja goriva (GPS) = 0.06 L. Imin 49s, BG 1193-DT. = . Imin 49s, BG 1193-DT.Cena goriva (GPS) = . Imin 49s, BG 1193-DT.Cena goriva (Fuel Level (%)) = . Imin 49s, BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21. Imin 49s, BG 1193-DT. = . 21s, BG 1193-DT. = 44.872003 20.335772. 21s, BG 1193-DT.Pozicija B = .
17 Putni list
21s, BG 1193-DT.Predeni (duzina rute) put = km. 21s, BG 1193-DT.Vozac = Sloba (0100550087E0456E). 21s, BG 1193-DT.Potrosnja goriva (GPS) = . 21s, BG 1193-DT. = . 21s, BG 1193-DT.Cena goriva (GPS) = 0.04. 21s, BG 1193-DT.Cena goriva (Fuel Level (%)) = . 21s, BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21 11-4241. 21s, BG 1193-DT. = . , BG 1193-DT. = 44-871945 20-336342. , BG 1193-DT.Pozicija B = 44-940662 20.28259. , BG 1193-DT.Predeni (duzina rute) put = 11-2 km. , BG 1193-DT.Vozac = Sloba. , BG 1193-DT.Potrosnja goriva (GPS) = 1.12 L. , BG 1193-DT. = . , BG 1193-DT.Cena goriva (GPS) = 167-99. , BG 1193-DT.Cena goriva (Fuel Level (%)) = . , BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21 12-54-58. , BG 1193-DT. = . , BG 1193-DT. = 44 940685 20-282628. , BG 1193-DT.Pozicija B = 45.309685 19.825805. , BG 1193-DT.Predeni (duzina rute) put = 61-03 km. , BG 1193-DT.Vozac = (0100550087E0456E) Sloba (0100550087E0456E). , BG
17 Putni list
1193-DT.Potrosnja goriva (GPS) = . , BG 1193-DT. = . , BG 1193-DT.Cena goriva (GPS) = 915.38. , BG 1193-DT.Cena goriva (Fuel Level (%)) = . , BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21. , BG 1193-DT. = . 30s, BG 1193-DT. = 45.309678 19.825978. 30s, BG 1193-DT.Pozicija B = 45.309282 19.826012. 30s, BG 1193-DT.Predeni (duzina rute) put = 0.08 km. 30s, BG 1193-DT.Vozac = Sloba (0100550087E0456E). 30s, BG 1193-DT.Potrosnja goriva (GPS) = 0.01 L. 30s, BG 1193-DT. = . 30s, BG 1193-DT.Cena goriva (GPS) = 1-26. 30s, BG 1193-DT.Cena goriva (Fuel Level (%)) = . 30s, BG 1193-DT.Datum 2023-11-21 08-04-25 = 2023-11-21 14-48.30. 30s, BG 1193-DT. = . 265, BG 1193-DT. = 45-30915 19.82628. 265, BG 1193-DT.Pozicija B = 45.309607 19.826197. 265, BG 1193-DT.Predeni (duzina rute) put = . 265, BG 1193-DT.Vozac = Sloba (010055008720456E). 265, BG 1193-DT.Potrosnja goriva (GPS) = 01 L. 265, BG 1193-DT. = . 265, BG 1193-DT.Cena goriva (GPS) = . 265, BG
17 Putni list
1193-DT.Cena goriva (Fuel Level (%)) = . 265, BG 1193-DT.Datum 2023-11-21 08-04-25 = Predeni put (dužina rute): 155 17 km Potrošnja goriva (GPS): 15.58 L. 265, BG 1193-DT. = . Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT. = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Pozicija B = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Predeni (duzina rute) put = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Vozac = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Potrosnja goriva (GPS) = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT. = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Cena goriva (GPS) = Trajanje pomeranja: Potrošnja goriva (Fuel Level
17 Putni list
(%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Cena goriva (Fuel Level (%)) = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT.Datum 2023-11-21 08-04-25 = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :, BG 1193-DT. = Trajanje pomeranja: Potrošnja goriva (Fuel Level (%)) :. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT. = Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Pozicija B = Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Predeni (duzina rute) put = Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Vozac = Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Potrosnja goriva (GPS) = Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):. Potrošnja goriva (Fuel Consumed): Cena goriva
17 Putni list
(GPS):, BG 1193-DT. = 2337 28. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Cena goriva (GPS) = 2337 28. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Cena goriva (Fuel Level (%)) = 2337 28. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT.Datum 2023-11-21 08-04-25 = Cena goriva (Fuel Level (%)): 1500. Potrošnja goriva (Fuel Consumed): Cena goriva (GPS):, BG 1193-DT. = 
www.mobilesolutions.rs
40
7
Mobile Solutions
18 Izveštaj o vožnji - prilagođeni
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo. Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, zasebno za svako vozilo, u formi koja je prikazana na slici ispod.
18 Izveštaj o vožnji - prilagođeni
Prvi deo izveštaja daje detaljnu listu kretanja, po segmentima. Polje Pozicija A označava lokaciju gde je ruta započeta. Zatim polje Lepo se odnosi na trenutak kada je ruta započeta. U polju Trajanje obračunato je ukupno trajanje vožnje do prvog zaustavljanja , čija je lokacija prestavljena u polju Pozicija B. Polje Pređeni put (dužina rute) se odnosi na pređenu rutu između dva zaustavljanja. Osim toga imamo polje Vreme provedeno na lokaciji koje se onosi na zadržavanje vozila na mestu zaustavljanja. Vreme polaska se odnosi na početak sledeće rute. Imamo još prikazane podatke o prosečnoj i maksimalnoj brzini u toku vožnje u datom degmentu kretanja. Za svako kretanje, tj.predjenu rutu izmedju dva zaustavljanja, definisana je precizna koordinata početne i krajnje tačke rute i klikom na nju otvara se prikaz lokacije u okviru Google maps servisa.Drugi deo izveštaja daje sumarni prikaz prethodnih podataka, za definisani vremenski interval i to podatke o:
● Pređenom putu,
● Kretanju vozila,
● Potrošnji goriva.
www.mobilesolutions.rs
41
Mobile Solutions
Pozicija A,  = Levo. Pozicija A,  = Trajanje. Pozicija A, B6 1705-UZ = Predeni put (dužina rute). Pozicija A,  = Pozicija B. Pozicija A,  = Kraj. Pozicija A,  = Vreme provedeno na lokaciji. Pozicija A,  = Vreme polaska. Pozicija A,  = Prosecna brzina. Pozicija A,  = Maksimalna brzina. 44 641305 20-938735,  = . 44 641305 20-938735,  = 17s. 44 641305 20-938735, B6 1705-UZ = 0.01 km. 44 641305 20-938735,  = 44.64137 20.938867. 44 641305 20-938735,  = 2023-11-17 07-29-.50. 44 641305 20-938735,  = Amin 4s. 44 641305 20-938735,  = 2023-11-17 07.33-54. 44 641305 20-938735,  = 16 knh. 44 641305 20-938735,  = 16 kmh. 44.64148320-938807,  = 2023-11-17 07-33-54. 44.64148320-938807,  = 595. 44.64148320-938807, B6 1705-UZ = 0 km. 44.64148320-938807,  = 44.641520.938672. 44.64148320-938807,  = 2023-11-17 07-34-53. 44.64148320-938807,  = Bmin 1s. 44.64148320-938807,  = 2023-11-17 07-37-54. 44.64148320-938807,  = 12 knh. 44.64148320-938807,  = . 44.64152720.938347,
Mobile Solutions
= 2023-11-17 07.37-54. 44.64152720.938347,  = Zmin 51s. 44.64152720.938347, B6 1705-UZ = 2.91 Km. 44.64152720.938347,  = 44.66269 20.930048. 44.64152720.938347,  = 2023-11-17 07-45.45. 44.64152720.938347,  = Bmin 155. 44.64152720.938347,  = 2023-11-17 07.49-00. 44.64152720.938347,  = 22 knhh. 44.64152720.938347,  = 51 kmh. 44.66266320.930032,  = 2023-11-17 07-49-00. 44.66266320.930032,  = S9min 245. 44.66266320.930032, B6 1705-UZ = 57.55 km. 44.66266320.930032,  = 44-78568220.48053. 44.66266320.930032,  = 2023-11-17 08-48-24. 44.66266320.930032,  = 9h 44min 18s. 44.66266320.930032,  = 2023-11-17 18.32-42. 44.66266320.930032,  = 68 knh. 44.66266320.930032,  = 130 knh. ,  = 2023-11-17 18.32-42. ,  = 16min 38s. , B6 1705-UZ = 4-27 km. ,  = 4481415820.483693. ,  = 2023-11-17 18-49-20. ,  = 8min 9s. ,  = . ,  = 16 knhh. ,  = 41 kmh. 44.811327 20.487245,  = 2023-11-17 18.57.29. 44.811327 20.487245,
Mobile Solutions
= Smin 38s. 44.811327 20.487245, B6 1705-UZ = 255 km. 44.811327 20.487245,  = 44 804127 20 499062. 44.811327 20.487245,  = . 44.811327 20.487245,  = Amin 31s. 44.811327 20.487245,  = 2023-11-17 19.10-38. 44.811327 20.487245,  = 15 knh. 44.811327 20.487245,  = 38 kmhh. 44-804178,20-49901,  = 2023-11-17 19-10-38. 44-804178,20-49901,  = 8min 395. 44-804178,20-49901, B6 1705-UZ = 2-13 km. 44-804178,20-49901,  = 44-79595 20.49934. 44-804178,20-49901,  = 2023-11-17 19-19-17. 44-804178,20-49901,  = 455. 44-804178,20-49901,  = 2023-11-17 19.20-02. 44-804178,20-49901,  = 13 knh. 44-804178,20-49901,  = 30 Kmh. 44.79588 20.499268,  = 2023-11-17 19-20-02. 44.79588 20.499268,  = Smin 54s. 44.79588 20.499268, B6 1705-UZ = 1.29 km. 44.79588 20.499268,  = 44.78383220.501152. 44.79588 20.499268,  = 2023-11-17 19-25-56. 44.79588 20.499268,  = . 44.79588 20.499268,  = 2023-11-17 19.26-41. 44.79588 20.499268,
Mobile Solutions
= 13 knh. 44.79588 20.499268,  = 45 kmh. 44-78317220-501453,  = . 44-78317220-501453,  = A3min 44s. 44-78317220-501453, B6 1705-UZ = 58.66 km. 44-78317220-501453,  = . 44-78317220-501453,  = 2023-11-17 20-10-25. 44-78317220-501453,  = . 44-78317220-501453,  = 2023-11-17 20-13-14. 44-78317220-501453,  = Knh. 44-78317220-501453,  = . 44.64198320-914017,  = 2023-11-17 20-13-14. 44.64198320-914017,  = Bmin 465. 44.64198320-914017, B6 1705-UZ = 0-36 km. 44.64198320-914017,  = 44.64362220-911017. 44.64198320-914017,  = 2023-11-17 20-17-00. 44.64198320-914017,  = Amin 155. 44.64198320-914017,  = 2023-11-17 20-21-15. 44.64198320-914017,  = 17 knh. 44.64198320-914017,  = 37 kmh. 44.643707 20.91106,  = . 44.643707 20.91106,  = . 44.643707 20.91106, B6 1705-UZ = 0.01 Km. 44.643707 20.91106,  = 44.643707, 20.911062. 44.643707 20.91106,  = 2023-11-17 20-21-16. 44.643707 20.91106,  = . 44.643707 20.91106,
Mobile Solutions
= . 44.643707 20.91106,  = 10 knh. 44.643707 20.91106,  = 10 Kmh. Predeni (dužina rute): 129.73 km put,  = Predeni (dužina rute): 129.73 km put. Predeni (dužina rute): 129.73 km put,  = Predeni (dužina rute): 129.73 km put. Predeni (dužina rute): 129.73 km put, B6 1705-UZ = Predeni (dužina rute): 129.73 km put. Predeni (dužina rute): 129.73 km put,  = Potrošnja goriva (GPS):. Predeni (dužina rute): 129.73 km put,  = Potrošnja goriva (GPS):. Predeni (dužina rute): 129.73 km put,  = . Predeni (dužina rute): 129.73 km put,  = . Predeni (dužina rute): 129.73 km put,  = . Predeni (dužina rute): 129.73 km put,  = 10-05 L. Trajanje pomeranja:,  = Trajanje pomeranja:. Trajanje pomeranja:,  = Trajanje pomeranja:. Trajanje pomeranja:, B6 1705-UZ = Trajanje pomeranja:. Trajanje pomeranja:,  = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:,  = Potrošnja goriva (Fuel Level (L)):. Trajanje pomeranja:,  = . Trajanje pomeranja:,  = . Trajanje pomeranja:,  = . Trajanje pomeranja:,  = . ,  = . ,  = . , B6 1705-UZ = . ,  = . ,  = . ,  = Potrošnja goriva (Fuel Level (%)):. ,  = . ,  = . ,  = . ,  = . ,  = . , B6 1705-UZ = . ,
Mobile Solutions
= . ,  = . ,  = Potrošnja goriva (Harsh turing graph):. ,  = . ,  = . ,  = . ,  = . ,  = . , B6 1705-UZ = . ,  = . ,  = Cena goriva (GPS):. ,  = Cena goriva (GPS):. ,  = . ,  = . ,  = . ,  = . ,  = . , B6 1705-UZ = . ,  = . ,  = . ,  = Cena goriva (Fuel Level (L)):. ,  = . ,  = . ,  = . ,  = . ,  = . , B6 1705-UZ = . ,  = . ,  = . ,  = Cena goriva (Fuel Level (%)):. ,  = . ,  = . ,  = 3885. ,  = . ,  = . , B6 1705-UZ = . ,  = . ,  = Cena. ,  = goriva (Harsh turing graph):. ,  = . ,  = . ,  = 
www.mobilesolutions.rs
42
Mobile Solutions
19 Putni list (Poslovno/Privatno)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija kretanju vozila, pojedinačno za svako vozilo, po danima, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Ruti kretanja sa precznim vremenom lokacijom njene početne i krajnje tačke koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa,
● Očitavanjima sa odometra u početnoj i krajnoj tački rute,
● Trajanju vožnje,
● Pređenom putu,
● Vozaču koji je bio prijavljen na vozilu,
● Tipu vožnje
● Detaljima o potrošnji goriva
www.mobilesolutions.rs
43
Mobile Solutions
2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.785273 20 480927. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294913 km. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44.735135 20,4349. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294924 km. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 19min. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 11.12 km. 2023-11-15
Mobile Solutions
10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (010055008720456E). 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 111 L. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 166.87. 2023-11-15 10-08.17, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44- 73505, 20.43485. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294924 km. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 10.29-59.
Mobile Solutions
2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44734415, 20435682. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294924 km. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = Imin 365. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 0-06 km. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.01 L. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) =
Mobile Solutions
0.89. 2023-11-15 10-28.23, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44 734495, 20.435688. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294924 km. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 11-45-51. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44-739527 20.438157. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294925 km. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = Bmin 445. 2023-11-15 11-4207,
Mobile Solutions
Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 0.89 km. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba 100550087E0456E). 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.09 L. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 13.37. 2023-11-15 11-4207, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.739578, 20.438087. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294925 km. 2023-11-15 11-51.42, Voziloz: BG
Mobile Solutions
1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 12.15-21. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44 745312 20-353237. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 23min 395. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = km. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 1.31 L. 2023-11-15
Mobile Solutions
11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 196.52. 2023-11-15 11-51.42, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44-74544, 20.353375. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 13.24-23. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44 74541, 20.35351. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva
Mobile Solutions
Cena goriva goriva (Fuel put.Trajanje = Imin 65. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 03 km. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0 L. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 0.42. 2023-11-15, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 20-.353363. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15 13-26-43, Voziloz:
Mobile Solutions
BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44 745352 20-353242. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 155. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 0-01 km. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno. 2023-11-15 13-26-43, Voziloz:
Mobile Solutions
BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 0-18. 2023-11-15 13-26-43, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44745325 20- 353315. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294938 km. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 13.35-58. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44 74585, 20-357835. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294939 km. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta
Mobile Solutions
Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = Imin 51s. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = km. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.04 L. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 6.39. 2023-11-15 13-34-07, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44 745927 ,. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena
Mobile Solutions
goriva Cena goriva goriva (Fuel put.Odometar = 294939 km. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 13.4301. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44 743317 20.35949. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294939 km. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = Imin 14s. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 0.05 km. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel
Mobile Solutions
put.Potrosnja goriva (GPS) = Poslovno 0.01 L. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 0.76. 2023-11-15 134147, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44-742537, 20.35996. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294939 km. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 13-51-13. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44-784242 20.41154. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel
Mobile Solutions
put.Odometar = 294945 km. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 6min 125. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 6-18 km. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.62 L. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 92.73. 2023-11-15 13-45-01, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A =
Mobile Solutions
44787973 20-418437. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294946 km. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 14-02-53. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44790547 20-467877. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294951 km. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = . 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 471 km. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba
Mobile Solutions
(0100550087E0456E). 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0,47 L. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 70.64. 2023-11-15 13-54-13, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.790102 20.468358. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294951 km. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-15 14.11-41. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel
Mobile Solutions
put.Pozicija = 4 785715. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294952 km. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 8min 12s. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 1.75 km. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.17 L. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 26.25. 2023-11-15 14-03.29, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = .
Mobile Solutions
2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.785712 20.480255. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294952 km. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-16 10-07-31. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 4482379, 20.418232. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294961 km. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 13min 34s. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 8.52 km.
Mobile Solutions
2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.85 L. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 127-79. 2023-11-16 09-53-57, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.8236 20-418225. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294961 km. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-16
Mobile Solutions
10-37-42. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 44824003 20.417737. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294961 km. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 2min 565. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 0-1 km. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = Sloba (0100550087E0456E). 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno 0.01 L. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva
Mobile Solutions
(GPS) = 1.57. 2023-11-16 10-34-46, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = . , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = 265. , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 06 km. , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac =
Mobile Solutions
Sloba. , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = 0.01 L. , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 0.85. , Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = 44.823998,. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294961 km. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = 2023-11-16 11-59-10. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = 20.418185. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja
Mobile Solutions
goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = 294961 km. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = (0100550087E0456E). 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = Poslovno. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija A = .
Mobile Solutions
2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.kretanja (kraj rute) = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Pozicija = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Odometar = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Trajanje = Ih 32min 385. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.(duzina rute) = 47.02 km. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.Vozac = . 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva
Mobile Solutions
Cena goriva Cena goriva goriva (Fuel put.Potrosnja goriva (GPS) = 4.7 L. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put.goriva (GPS) = 705-23. 2023-11-16 11-58.44, Voziloz: BG 1193 DT Ruta Cena Ruta Predeni Potrosnja Potrošnja goriva Cena goriva Cena goriva goriva (Fuel put. = 
www.mobilesolutions.rs
44
Mobile Solutions
20 Prekoračenja brzine
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje ,po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Početku i kraju vremenskog intervala u toku kog je vozilo bilo u prekoračenju,
● Dužini tog intervala tj. trajanju prekoračenja,
● Maksimalno dostignutoj brzini u toku prekoračenja,
● Prosečnoj brzini u toku prekoračenja,
● Koordinatama lokacije na kojoj se prekoračenje brzine desiloi, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa.
U zasebnom redu, nakon prikaza pomenutih podataka imamo i podatak o ukupnoj broju prekoračenja.
www.mobilesolutions.rs
45
Mobile Solutions
Pocetak, B6 1705-UZ = Kraj. Pocetak,  = Trajanje. Pocetak,  = Maksimalna brzina. Pocetak,  = Prosecna brzina. Pocetak,  = Polozaj. , B6 1705-UZ = 2023-11-17 07-41-09. ,  = 345. ,  = 51 kmh. ,  = 51 knh. ,  = . 2023-11-17 07-55-10, B6 1705-UZ = 2023-11-17 07-5541. 2023-11-17 07-55-10,  = 31s. 2023-11-17 07-55-10,  = 51 kmhh. 2023-11-17 07-55-10,  = 51 kmh. 2023-11-17 07-55-10,  = 44.65098 20.908388. 2023-11-17 07-57-00, B6 1705-UZ = 2023-11-17 07-57-47. 2023-11-17 07-57-00,  = 47s. 2023-11-17 07-57-00,  = 63 kmih. 2023-11-17 07-57-00,  = 59 kmh. 2023-11-17 07-57-00,  = 44-64046520.896377. 2023-11-17 07-59-42, B6 1705-UZ = 2023-11-17 07-59-53. 2023-11-17 07-59-42,  = 11s. 2023-11-17 07-59-42,  = . 2023-11-17 07-59-42,  = 69 kmh. 2023-11-17 07-59-42,  = 626943, 20.882828. 2023-11-17 08 00-52, B6 1705-UZ = 2023-11-17 08-02-01. 2023-11-17 08 00-52,  = Imin 9s. 2023-11-17 08 00-52,  = 82 kmhh. 2023-11-17 08 00-52,  = . 2023-11-17 08 00-52,
Mobile Solutions
= . 2023-11-17 08-03-08, B6 1705-UZ = . 2023-11-17 08-03-08,  = . 2023-11-17 08-03-08,  = 93 kmh. 2023-11-17 08-03-08,  = 75 kmhh. 2023-11-17 08-03-08,  = 44.60473220.856745. 2023-11-17 08-06-48, B6 1705-UZ = 2023-11-17 08-30-51. 2023-11-17 08-06-48,  = . 2023-11-17 08-06-48,  = 130 kmh. 2023-11-17 08-06-48,  = 108 kmh. 2023-11-17 08-06-48,  = 44-58386 20.816592. 2023-11-17, B6 1705-UZ = 2023-11-17 19.40-31. 2023-11-17,  = . 2023-11-17,  = 112 kmh. 2023-11-17,  = 93 kmh. 2023-11-17,  = 44-780142 20-50389. 2023-11217 19-41-03, B6 1705-UZ = . 2023-11217 19-41-03,  = . 2023-11217 19-41-03,  = 123 kmh. 2023-11217 19-41-03,  = 108 kmh. 2023-11217 19-41-03,  = 44.66224220.614. 2023-11-17 19-59-12, B6 1705-UZ = 2023-11-17 19-59-38. 2023-11-17 19-59-12,  = 26s. 2023-11-17 19-59-12,  = 63 kmih. 2023-11-17 19-59-12,  = . 2023-11-17 19-59-12,  = 44 5785420.895202. 2023-11-17 20-00-52, B6 1705-UZ = 2023-11-17 20-03-07. 2023-11-17 20-00-52,
Mobile Solutions
= . 2023-11-17 20-00-52,  = 68 kmih. 2023-11-17 20-00-52,  = 63 Kmh. 2023-11-17 20-00-52,  = 44-589465 20.895983. 2023-11-17 20-05-45, B6 1705-UZ = 2023-11-17 20-06-05. 2023-11-17 20-05-45,  = 20s. 2023-11-17 20-05-45,  = 59 kmhh. 2023-11-17 20-05-45,  = 59 kmh. 2023-11-17 20-05-45,  = 44.62358220-90164. 2023-11217 20-06.35, B6 1705-UZ = . 2023-11217 20-06.35,  = 12s. 2023-11217 20-06.35,  = 56 kmh. 2023-11217 20-06.35,  = 56 kmh. 2023-11217 20-06.35,  = 44.628432 20 907282. 2023-11-17 20-07-05, B6 1705-UZ = 2023-11-17 20-07-36. 2023-11-17 20-07-05,  = 31s. 2023-11-17 20-07-05,  = 52 kmhh. 2023-11-17 20-07-05,  = 52 kmh. 2023-11-17 20-07-05,  = 44631587,20-909677
www.mobilesolutions.rs
46
Mobile Solutions
21 Prekoračenja brzine / Geozone
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje, zbirno za sva vozila, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
21 Prekoračenja brzine / Geozone
● Nazivu vozila koje je bilo u prekoračenju,
● Nazivu geozone u kojoj se prekoračenje desilo,
● Početku i kraju vremenskog intervala u toku kog je vozilo bilo u prekoračenju,
● Dužini tog intervala tj. trajanju prekoračenja,
● Maksimalno dostignutoj brzini u toku prekoračenja,
● Prosečnoj brzini u toku prekoračenja,
● Koordinatama lokacije na kojoj se prekoračenje brzine desiloi, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa,
● Vozaču koji je upravljao vozilom u toku prekoračenja
21 Prekoračenja brzine / Geozone
2023-10-09 2345.00 (UTC +1), 1 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 2 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 3 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 4 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 5 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 6 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 7 = 2023-10-09 2345.00 (UTC +1). 2023-10-09 2345.00 (UTC +1), 8 = 2023-10-09 2345.00 (UTC +1). Voziloz, 1 = Geozone. Voziloz, 2 = Pocetak. Voziloz, 3 = Kraj. Voziloz, 4 = Trajanje. Voziloz, 5 = Maksimalna brzina. Voziloz, 6 = Prosecna brzina. Voziloz, 7 = Polozaj. Voziloz, 8 = Vozac. , 1 = IKEA. , 2 = 2023-10-09 16.23-22. , 3 = 2023-10-09 16.23.57. , 4 = . , 5 = 31 kmh. , 6 = 31 kmh. , 7 = 44.7120120.562892. , 8 = Sloba (0100550087E0456E). BG 1193-DT, 1 = IKEA. BG 1193-DT, 2 = 2023-10-09 17-30-36. BG 1193-DT, 3 =
21 Prekoračenja brzine / Geozone
2023-10-09 17-30-40. BG 1193-DT, 4 = 45. BG 1193-DT, 5 = 34 kmhh. BG 1193-DT, 6 = 34 kmh. BG 1193-DT, 7 = 44.71177520-56192. BG 1193-DT, 8 = Sloba (0100550087E0456E). BG 1193-DT, 1 = IKEA. BG 1193-DT, 2 = 2023-10-09 17-30-45. BG 1193-DT, 3 = 2023-10-09 17-31-06. BG 1193-DT, 4 = 21s. BG 1193-DT, 5 = 45 kmh. BG 1193-DT, 6 = 41 kmh. BG 1193-DT, 7 = 44.71187 20.562862. BG 1193-DT, 8 = Sloba (0100550087E0456E). B6 1193-DT ext, 1 = IKEA. B6 1193-DT ext, 2 = . B6 1193-DT ext, 3 = . B6 1193-DT ext, 4 = 57s. B6 1193-DT ext, 5 = 43 knh. B6 1193-DT ext, 6 = 38 kmh. B6 1193-DT ext, 7 = . B6 1193-DT ext, 8 = . BG 1193-DT ext, 1 = IKEA. BG 1193-DT ext, 2 = 2023-10-09 17-30-20. BG 1193-DT ext, 3 = 2023-10-09 17-30.28. BG 1193-DT ext, 4 = . BG 1193-DT ext, 5 = . BG 1193-DT ext, 6 = 31 kmh. BG 1193-DT ext, 7 = 44.71181820.561008. BG 1193-DT ext, 8 = . BG 1193-DT ext, 1 = IKEA. BG 1193-DT ext, 2 = . BG
21 Prekoračenja brzine / Geozone
1193-DT ext, 3 = 2023-10-09 17.31.07. BG 1193-DT ext, 4 = 19s. BG 1193-DT ext, 5 = . BG 1193-DT ext, 6 = 41 kmh. BG 1193-DT ext, 7 = 44.71170720.563242. BG 1193-DT ext, 8 = . BG 1193-DT ext, 1 = IKEA. BG 1193-DT ext, 2 = 2023-10-09 17-31-14. BG 1193-DT ext, 3 = 2023-10-09 17-31-17. BG 1193-DT ext, 4 = . BG 1193-DT ext, 5 = 32 kmh. BG 1193-DT ext, 6 = 32 kmh. BG 1193-DT ext, 7 = 44.70975820.56553. BG 1193-DT ext, 8 = . BG 1705-UZ, 1 = IKEA. BG 1705-UZ, 2 = 2023-10-09 16.26-20. BG 1705-UZ, 3 = 2023-10-09 16.26.23. BG 1705-UZ, 4 = . BG 1705-UZ, 5 = 37 kmhh. BG 1705-UZ, 6 = 37 kmhh. BG 1705-UZ, 7 = . BG 1705-UZ, 8 = . BG 1705-UZ, 1 = IKEA. BG 1705-UZ, 2 = 2023-10-09 16.26.39. BG 1705-UZ, 3 = 2023-10-09 16-26.42. BG 1705-UZ, 4 = . BG 1705-UZ, 5 = . BG 1705-UZ, 6 = 37 kmh. BG 1705-UZ, 7 = 44.71178 20-561757. BG 1705-UZ, 8 = Test vozac 3 (2C000001763C6C01). BG 1705-UZ, 1 = IKEA. BG 1705-UZ, 2 =
21 Prekoračenja brzine / Geozone
2023-10-09 16.26.47. BG 1705-UZ, 3 = 2023-10-09 1626.50. BG 1705-UZ, 4 = . BG 1705-UZ, 5 = 33 kmh. BG 1705-UZ, 6 = 33 kmh. BG 1705-UZ, 7 = 44.711843,20.560993. BG 1705-UZ, 8 = Test vozac 3 (2C000001763C6C01). BG 1705 UZ, 1 = IKEA. BG 1705 UZ, 2 = 2023-10-09 17.12-00. BG 1705 UZ, 3 = . BG 1705 UZ, 4 = . BG 1705 UZ, 5 = . BG 1705 UZ, 6 = . BG 1705 UZ, 7 = . BG 1705 UZ, 8 = Test vozac 3 (2C000001763C6C01). , 1 = . , 2 = . , 3 = . , 4 = 3min 26s. , 5 = 63 kmh. , 6 = 36 kmh. , 7 = . , 8 = 
www.mobilesolutions.rs
47
Mobile Solutions
22 Prebrza vožnja - evidencija za određeno vozilo
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje, pojedinačno za svako vozilo, za definisani vremenski interval u formi koja je prikazana na slici ispod. Prvi deo izveštaja odnosi se na opšte informacije o vozilu sa zbirnim podacima o ukupnom vremenu putovanja, pređenom putu, broju prekoračenja brzine, maksimalnoj zabeleženoj brzini i vremenskom intervalu na koji se podaci odnose. Zatim u drugom delu izveštaja, dobijamo detaljniji tabelarni prikaz podataka o:
22 Prebrza vožnja - evidencija za određeno vozilo
● Rednom broju prekoračenja,
● Datumu,
● Broju registarskih oznaka vozila,
● Koordinatama lokacije na kojoj se prekoračenje brzine desiloi, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa,
● Maksimalno dostignutoj brzini u toku prekoračenja,
● Pravcu kretanja,
● Definisanom pragu za prekoračenje,
● Početku i kraju vremenskog intervala u toku kog je vozilo bilo u prekoračenju,
● Dužini tog intervala tj. trajanju prekoračenja,
● Pređenom putu u toku prekoračenja,
● Tamper znacima,
● Upotrebi sigurnosnog pojasa,
● Polju napomena ukoliko postoji.
www.mobilesolutions.rs
48
Mobile Solutions
izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip, 1 = izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip. izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip, 2 = izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip. izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip, 3 = izveštaja: Prebrza vožnja evidencija za odredeno vozilo 2023-11-20 23.45-00 (UTC +1) Tip. Voziloz:, 1 = BG 1705-UZ. Voziloz:, 2 = . Voziloz:, 3 = . Br. reg. tablica:, 1 = 1705-UZ. Br. reg. tablica:, 2 = . Br. reg. tablica:, 3 = . Registracionilevidencioni broj:, 1 = BG 1705 UZ. Registracionilevidencioni broj:, 2 = . Registracionilevidencioni broj:, 3 = . Direkcija grupa KOC:, 1 = . Direkcija grupa KOC:, 2 = Ukupno Vreme putovanja:. Direkcija grupa KOC:, 3 = 191h 32min 4s. Vozilo reg. br::, 1 = . Vozilo reg. br::, 2 = Ukupno Rastojanje:. Vozilo reg. br::, 3 = 130-73 km. Ugovor br :, 1 = . Ugovor br :, 2 = Broj
Mobile Solutions
prekoracenja brzine:. Ugovor br :, 3 = 14. Naslov ugovora:, 1 = . Naslov ugovora:, 2 = Najveca zabelezena brzina:. Naslov ugovora:, 3 = 130 knh. Ime izvodaca:, 1 = . Ime izvodaca:, 2 = Brzina Perf u%o:. Ime izvodaca:, 3 = 22.6. Kontrolni tim:, 1 = . Kontrolni tim:, 2 = Vremenski period:. Kontrolni tim:, 3 = 2023-11-13 00-00-00 2023-11-20 23-45.00. Datum isteka propusnice za vozilo:, 1 = . Datum isteka propusnice za vozilo:, 2 = . Datum isteka propusnice za vozilo:, 3 = 
Mobile Solutions
2023-11 - 17, Br- reg- tablica = 1705 UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44.649677 20.934037. 2023-11 - 17, Najveca brzina = 51 kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 2023-11-17 07-40.35. 2023-11 - 17, Vreme zavrsetka = 2023-11-17 07.41.09. 2023-11 - 17, (hh:mm:ss) = 34s. 2023-11 - 17, udaljenost = 0.12 km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44.6509820-908388. 2023-11 - 17, Najveca brzina = 51 kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 2023-11-17 07-55.10. 2023-11 - 17, Vreme zavrsetka = 2023-11-17 07-55.41. 2023-11 - 17, (hh:mm:ss) = 315. 2023-11 - 17, udaljenost = . 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 17, Br- reg- tablica = 1705-UZ. 17, Lokacija
Mobile Solutions
prekoracenja brzine = 44 640465. 17, Najveca brzina = 63 kmh. 17, Pravac kretanja = . 17, Dozvoljeno ogranicenje brzine = . 17, Pocetno vreme = 2023-11-17 07-57-00. 17, Vreme zavrsetka = 2023-11-17 07-57-47. 17, (hh:mm:ss) = 47s. 17, udaljenost = 0.89 km. 17, Tamper znaci = false. 17, Upotreba sigurnosnog pojasa = true. 17, Napomena = harsh acceleration. 2023-11- 17, Br- reg- tablica = 1705-UZ. 2023-11- 17, Lokacija prekoracenja brzine = 20.882828. 2023-11- 17, Najveca brzina = 69 kmh. 2023-11- 17, Pravac kretanja = . 2023-11- 17, Dozvoljeno ogranicenje brzine = . 2023-11- 17, Pocetno vreme = 2023-11-17 07-59.42. 2023-11- 17, Vreme zavrsetka = 2023-11217 07-59-53. 2023-11- 17, (hh:mm:ss) = 11s. 2023-11- 17, udaljenost = . 2023-11- 17, Tamper znaci = false. 2023-11- 17, Upotreba sigurnosnog pojasa = true. 2023-11- 17, Napomena = harsh acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44.619493,20.874392. 2023-11 - 17, Najveca brzina = 82 kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17,
Mobile Solutions
Pocetno vreme = 2023-11-17 08 00.52. 2023-11 - 17, Vreme zavrsetka = 2023-11-17. 2023-11 - 17, (hh:mm:ss) = Imin 9s. 2023-11 - 17, udaljenost = 1-28 km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh_acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = . 2023-11 - 17, Najveca brzina = 93 kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 2023-11-17 08-03-08. 2023-11 - 17, Vreme zavrsetka = 2023-11-17 08-06-26. 2023-11 - 17, (hh:mm:ss) = Bmin 185. 2023-11 - 17, udaljenost = 4-28 km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 2023-11- 17, Br- reg- tablica = 1705-UZ. 2023-11- 17, Lokacija prekoracenja brzine = 20.816592. 2023-11- 17, Najveca brzina = 130 knvh. 2023-11- 17, Pravac kretanja = . 2023-11- 17, Dozvoljeno ogranicenje brzine = . 2023-11- 17, Pocetno vreme = 2023-11-17 08-06-48. 2023-11- 17, Vreme zavrsetka =
Mobile Solutions
2023-11-17 08-30-51. 2023-11- 17, (hh:mm:ss) = . 2023-11- 17, udaljenost = 41.83 km. 2023-11- 17, Tamper znaci = false. 2023-11- 17, Upotreba sigurnosnog pojasa = true. 2023-11- 17, Napomena = harsh acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44 780142 20.50389. 2023-11 - 17, Najveca brzina = 112 kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 2023-11-17 19-29.35. 2023-11 - 17, Vreme zavrsetka = 2023-11-17. 2023-11 - 17, (hh:mm:ss) = 1Omin 56s. 2023-11 - 17, udaljenost = 16.84 km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44.66224220.614. 2023-11 - 17, Najveca brzina = 123 knvh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 19-41.03. 2023-11 - 17, Vreme zavrsetka = 2023-11-17 19-58.25. 2023-11 - 17, (hh:mm:ss) = 7min
Mobile Solutions
22s. 2023-11 - 17, udaljenost = 31-52 km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 2023-11 - 17, Br- reg- tablica = 1705-UZ. 2023-11 - 17, Lokacija prekoracenja brzine = 44-57854,20.895202. 2023-11 - 17, Najveca brzina = 63 Kmh. 2023-11 - 17, Pravac kretanja = . 2023-11 - 17, Dozvoljeno ogranicenje brzine = 50. 2023-11 - 17, Pocetno vreme = 2023-11-17 19-59-12. 2023-11 - 17, Vreme zavrsetka = 2023-11-17 19-59-38. 2023-11 - 17, (hh:mm:ss) = 265. 2023-11 - 17, udaljenost = 04 Km. 2023-11 - 17, Tamper znaci = false. 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 2023-11 - 17, Napomena = harsh acceleration. 2023-11- 17, Br- reg- tablica = 1705 UZ. 2023-11- 17, Lokacija prekoracenja brzine = . 2023-11- 17, Najveca brzina = 68 kmh. 2023-11- 17, Pravac kretanja = . 2023-11- 17, Dozvoljeno ogranicenje brzine = . 2023-11- 17, Pocetno vreme = 2023-11-17 20-00-52. 2023-11- 17, Vreme zavrsetka = 20-03-07. 2023-11- 17, (hh:mm:ss) = . 2023-11- 17, udaljenost = 226 km. 2023-11- 17, Tamper znaci = false. 2023-11- 17,
Mobile Solutions
Upotreba sigurnosnog pojasa = true. 2023-11- 17, Napomena = harsh acceleration. 17, Br- reg- tablica = 1705-UZ. 17, Lokacija prekoracenja brzine = . 17, Najveca brzina = 59 kmh. 17, Pravac kretanja = . 17, Dozvoljeno ogranicenje brzine = . 17, Pocetno vreme = 2023-11-17 20-05.45. 17, Vreme zavrsetka = 2023-11-17 20-06.05. 17, (hh:mm:ss) = 20s. 17, udaljenost = 0.41 km. 17, Tamper znaci = false. 17, Upotreba sigurnosnog pojasa = true. 17, Napomena = harsh acceleration. 12 2023-11 - 17, Br- reg- tablica = 1705-UZ. 12 2023-11 - 17, Lokacija prekoracenja brzine = . 12 2023-11 - 17, Najveca brzina = 56 kmh. 12 2023-11 - 17, Pravac kretanja = . 12 2023-11 - 17, Dozvoljeno ogranicenje brzine = . 12 2023-11 - 17, Pocetno vreme = 2023-11-17 20-06.35. 12 2023-11 - 17, Vreme zavrsetka = 2023-11-17. 12 2023-11 - 17, (hh:mm:ss) = 125. 12 2023-11 - 17, udaljenost = 0.41 km. 12 2023-11 - 17, Tamper znaci = talse. 12 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 12 2023-11 - 17, Napomena = harsh acceleration. 13 2023-11 - 17, Br- reg- tablica = 1705-UZ. 13 2023-11 - 17, Lokacija prekoracenja brzine = . 13 2023-11 - 17, Najveca brzina = 52 Knh. 13 2023-11 -
Mobile Solutions
17, Pravac kretanja = . 13 2023-11 - 17, Dozvoljeno ogranicenje brzine = . 13 2023-11 - 17, Pocetno vreme = 2023-11-17 20-07-05. 13 2023-11 - 17, Vreme zavrsetka = 2023-11-17 20-07-36. 13 2023-11 - 17, (hh:mm:ss) = 31s. 13 2023-11 - 17, udaljenost = 0-2 km. 13 2023-11 - 17, Tamper znaci = false. 13 2023-11 - 17, Upotreba sigurnosnog pojasa = true. 13 2023-11 - 17, Napomena = harsh acceleration
www.mobilesolutions.rs
49
Mobile Solutions
23 Prekoračenje brzine - zbirni
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje, zbirno za sva vozila, za definisani vremenski interval u formi koja je prikazana na slici ispod. U gornjem delu izveštaja imamo generičko zaglavlje sa ostavljenim praznim poljima koja su predviđenja za informacije u ugovoru. Zatim u drugom delu izveštaja, sledi zbirni tabelarni prikaz podataka o:
● Rednom broju prekoračenja,
● Datumu,
● Broju registarskih oznaka vozila,
● Definisanom pragu za prekoračenje,
● Dužini tog intervala tj. trajanju prekoračenja,
● Pređenom putu u toku prekoračenja,
● Tamper znacima,
● Ukupnom broju prekoračenja,
● Upotrebi sigurnosnog pojasa
● Polju napomena ukoliko postoji.
www.mobilesolutions.rs
50
Mobile Solutions
, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 11-57 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni
Mobile Solutions
tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 285. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0-41 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica =
Mobile Solutions
Fiesta1 BG 1193 DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 535. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiestal BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje
Mobile Solutions
brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 6min 35s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 741 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta 1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) =
Mobile Solutions
Imin 385. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 1-62 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 6-58 km. , From: 2023-11-20 00-00-00 To:
Mobile Solutions
2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 30s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0 4 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To:
Mobile Solutions
2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193 DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 613 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20
Mobile Solutions
23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = Smin 48s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor
Mobile Solutions
br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = Imin 13s 365. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 1-07 km 0-41 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = talse false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh breaking. 10, From: 2023-11-20 00-00-00 To:
Mobile Solutions
2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193 DT. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 29min 17s. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 50.09 km. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. 10, From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum =
Mobile Solutions
2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 24s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0.41 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = . ,
Mobile Solutions
From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 225. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20
Mobile Solutions
00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0-.67 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = Fiesta1 BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 365. , From: 2023-11-20 00-00-00
Mobile Solutions
To: 2023-11-20 23-45-00 Ugovor br::... = 0-41 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = harsh_breaking. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = BG 1193 DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 11-91 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor
Mobile Solutions
br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 295. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0.4 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj
Mobile Solutions
prekoracenja = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = 285. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0-41 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = talse. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = 19. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa =
Mobile Solutions
true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = B6 1193 -DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = Imin 9s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 0-83 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = 19. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20
Mobile Solutions
00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = 2023-11-20. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = BG 1193-DT. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = Imin 12s. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = 1-31 km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = 19. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::.Naslov ugovora: Ime izvodaca:.Kontrolni tim:.Datum = . , From:
Mobile Solutions
2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Br. reg- tablica = BG. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Dozvoljeno ogranicenje brzine(kmlh) = 50. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...oiS Trajanje (hh:mm:ss) = . , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::... = km. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Tamper znaci = false. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Ukupan broj prekoracenja = 19. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Upotreba sigurnosnog pojasa = true. , From: 2023-11-20 00-00-00 To: 2023-11-20 23-45-00 Ugovor br::...Napomena = 
www.mobilesolutions.rs
51
Mobile Solutions
24 Prekoračena ECM brzina
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Za početak potrebno je urediti senzor na vozilu na sledeći način:
www.mobilesolutions.rs
52
Mobile Solutions
Izveštaj pruža razlike zabeležena prekoračenja:
www.mobilesolutions.rs
53
2023-12-04 00.00-00 2023-12-11 00.00.00 (UTC +1)
Vozilo2:, 1 = Kpaj. Vozilo2:, 2 = . Vozilo2:, 3 = . Vozilo2:, 4 = . Vozilo2:, 5 = Makcuvanha Gpsuha GPS. Vozilo2:, 6 = Taxouetap. Vozilo2:, 7 = . , 1 = 2023-12-04 07.01.56. , 2 = 125. , 3 = 32 kmlh. , 4 = 32 kmlh. , 5 = . , 6 = 1401. , 7 = 46.87063820.482447. , 1 = 2023-12-04 07.38.30. , 2 = Zmin 15. , 3 = . , 4 = . , 5 = . , 6 = 807. , 7 = . 2023-12-04 07.38-24, 1 = . 2023-12-04 07.38-24, 2 = . 2023-12-04 07.38-24, 3 = 44 kmh. 2023-12-04 07.38-24, 4 = 37 kmlh. 2023-12-04 07.38-24, 5 = 24 kmlh. 2023-12-04 07.38-24, 6 = 712. 2023-12-04 07.38-24, 7 = . 2023-12-04 07.48.01, 1 = . 2023-12-04 07.48.01, 2 = . 2023-12-04 07.48.01, 3 = . 2023-12-04 07.48.01, 4 = 26 kmlh. 2023-12-04 07.48.01, 5 = 26 kmlh. 2023-12-04 07.48.01, 6 = 024. 2023-12-04 07.48.01, 7 = . , 1 = . , 2 = . , 3 = . , 4 = 42 kmlh. , 5 = 44 kmlh. , 6 = . , 7 = . , 1 = . , 2 = Imin 265. , 3 = 48 kmlh. , 4 = 42 kmlh. , 5 = . , 6
2023-12-04 00.00-00 2023-12-11 00.00.00 (UTC +1)
= 087. , 7 = . , 1 = 2023-12-04 00.21.05. , 2 = . , 3 = . , 4 = . , 5 = . , 6 = 001. , 7 = 46.84120 484017. 2023-12-04 00.22.07, 1 = 2023-12-04 00.23.35. 2023-12-04 00.22.07, 2 = Imin 285. 2023-12-04 00.22.07, 3 = . 2023-12-04 00.22.07, 4 = . 2023-12-04 00.22.07, 5 = 48 kmih. 2023-12-04 00.22.07, 6 = 1044. 2023-12-04 00.22.07, 7 = . 2023-12-00 08.30.48, 1 = 2023-12-00 08.38.38. 2023-12-00 08.30.48, 2 = Imin 505. 2023-12-00 08.30.48, 3 = . 2023-12-00 08.30.48, 4 = 22 kmlh. 2023-12-00 08.30.48, 5 = . 2023-12-00 08.30.48, 6 = 1025. 2023-12-00 08.30.48, 7 = 46.86001320.477027. 2023-12-00 08.38.25, 1 = . 2023-12-00 08.38.25, 2 = Imin 245. 2023-12-00 08.38.25, 3 = 62 kmlh. 2023-12-00 08.38.25, 4 = . 2023-12-00 08.38.25, 5 = 62 kmlh. 2023-12-00 08.38.25, 6 = . 2023-12-00 08.38.25, 7 = . 2023-12-00 08.40.42, 1 = 2023-12-00 08.4211. 2023-12-00 08.40.42, 2 = Imin 205. 2023-12-00
2023-12-04 00.00-00 2023-12-11 00.00.00 (UTC +1)
08.40.42, 3 = 51 kmlh. 2023-12-00 08.40.42, 4 = . 2023-12-00 08.40.42, 5 = . 2023-12-00 08.40.42, 6 = 1030. 2023-12-00 08.40.42, 7 = . , 1 = . , 2 = Imin 455. , 3 = 48 kmlh. , 4 = . , 5 = . , 6 = . , 7 = . 2023-12-06 08.45.23 2023-12-00 08.20.55, 1 = . 2023-12-06 08.45.23 2023-12-00 08.20.55, 2 = 285. 2023-12-06 08.45.23 2023-12-00 08.20.55, 3 = . 2023-12-06 08.45.23 2023-12-00 08.20.55, 4 = 34 kmlh. 2023-12-06 08.45.23 2023-12-00 08.20.55, 5 = 34 kmlh. 2023-12-06 08.45.23 2023-12-00 08.20.55, 6 = 801 1080. 2023-12-06 08.45.23 2023-12-00 08.20.55, 7 = 45.81400820.440445. , 1 = . , 2 = . , 3 = 37 kmlh. , 4 = 37 kmlh. , 5 = 37 kmih. , 6 = . , 7 = . , 1 = . , 2 = . , 3 = . , 4 = 25 kmlh. , 5 = . , 6 = 001. , 7 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = 28 kmih. , 6 = . , 7 = . , 1 = . , 2 = 2min 555. , 3 = 52 kmlh. , 4 = 25 kmlh. , 5 = . , 6 = 1022. , 7 = . 2023-12-00 10.03.04, 1 = 2023-12-06 00.31.30
2023-12-04 00.00-00 2023-12-11 00.00.00 (UTC +1)
2023-12-06 10.03.30. 2023-12-00 10.03.04, 2 = Zmin 525 255. 2023-12-00 10.03.04, 3 = 37 kmlh. 2023-12-00 10.03.04, 4 = 37 kmlh. 2023-12-00 10.03.04, 5 = 50 kmih. 2023-12-00 10.03.04, 6 = 810. 2023-12-00 10.03.04, 7 = . 2023-12-00 10.04.21, 1 = 2023-12-00 10.06.00. 2023-12-00 10.04.21, 2 = Imin 305. 2023-12-00 10.04.21, 3 = 51 kmlh. 2023-12-00 10.04.21, 4 = . 2023-12-00 10.04.21, 5 = . 2023-12-00 10.04.21, 6 = 1220 106. 2023-12-00 10.04.21, 7 = 46.864823 20.481057. , 1 = . , 2 = . , 3 = . , 4 = . , 5 = . , 6 = 883. , 7 = . , 1 = . , 2 = . , 3 = . , 4 = . , 5 = 25 kmlh. , 6 = . , 7 = . , 1 = . , 2 = Zmin 175. , 3 = . , 4 = 41 kmih. , 5 = . , 6 = 1072. , 7 = . , 1 = 2023-12-00 10.1216. , 2 = Imin 385. , 3 = . , 4 = . , 5 = 20 kmlh. , 6 = 082. , 7 = 45.82040320.400725. 2023-12-00 10.18.11, 1 = 2023-12-00 10.18.22. 2023-12-00 10.18.11, 2 = . 2023-12-00 10.18.11, 3 = 32 kmlh. 2023-12-00 10.18.11, 4 = 22
2023-12-04 00.00-00 2023-12-11 00.00.00 (UTC +1)
kmlh 32 kmlh. 2023-12-00 10.18.11, 5 = . 2023-12-00 10.18.11, 6 = 1102. 2023-12-00 10.18.11, 7 = 45.816542 20.440072. , 1 = 2023-12-00 10.10.57. , 2 = 645. , 3 = 41 kmih. , 4 = 37 kmlh. , 5 = . , 6 = 1073 1055. , 7 = 
www.mobilesolutions.rs
54
Mobile Solutions
Mobile Solutions
25 Brzi izveštaj za poređenje GPS/ECM
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Uputstvo za kreiranje senzora je na izveštaju iznad.
Ovaj izveštaj nudi brzi pregled izmedju ECM i GPS btzine:
25 Brzi izveštaj za poređenje GPS/ECM
,  = 13-03-15. ,  = . ,  = . , Paanuka = 52 Kvh. , Taxometap = . , noxauuja = 21 008075. ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 1508. , noxauuja = . ,  = . ,  = 51 kmh. ,  = . , Paanuka = . , Taxometap = 1013. , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 1718. , noxauuja = . ,  = 2023-12211. ,  = . ,  = . , Paanuka = . , Taxometap = . , noxauuja = . ,  = . ,  = . ,  = kmb. , Paanuka = . , Taxometap = 1012. , noxauuja = . 1028 VD,  = . 1028 VD,  = . 1028 VD,  = . 1028 VD, Paanuka = . 1028 VD, Taxometap = 1022. 1028 VD, noxauuja = . ,  = . ,  = 55 kmh. ,  = . , Paanuka = . , Taxometap = 1244 1203. , noxauuja = 44 2455033 44 2424583 21 0823083. ,  = . ,  = . ,  = K. , Paanuka = . , Taxometap = . , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 1631. , noxauuja = 21.0082033. ,  = . ,  = . ,  = kmb. , Paanuka = . , Taxometap = 1621. , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = 58 kmyb. , Taxometap = 1013. , noxauuja = 44 204 583. ,  = 14233214. ,  = . ,  = . , Paanuka = . , Taxometap = . , noxauuja = . ,
25 Brzi izveštaj za poređenje GPS/ECM
= . ,  = . ,  = . , Paanuka = . , Taxometap = 1072. , noxauuja = 44 2028183 21 7811783. ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 1278. , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 2007. , noxauuja = . ,  = . ,  = 63 kmh. ,  = . , Paanuka = 53 Kvh. , Taxometap = . , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 2170. , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 2077. , noxauuja = . ,  = . ,  = . ,  = . , Paanuka = . , Taxometap = 2028. , noxauuja = 
www.mobilesolutions.rs
55
Mobile Solutions
26 Izveštaj o brzini
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje, zbirno za sva vozila, za definisani vremenski interval u formi koja je prikazana na slici ispod. U tabelarnoj formi prikazani su podaci o:
● Rednom broju prekoračenja,
● Nazivu vozila,
● Datumu i vremenu prekoračenja,
● Koordinatama lokacije na kojoj se prekoračenje brzine desiloi, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa,
● Trajanju prekoračenja,
● Maksimalnoj dostignutoj brzini u toku prekoračenja,
● Vozaču , sa njegovim brojem telefona
● Polju opis ukoliko postoji.
www.mobilesolutions.rs
56
Mobile Solutions
26 Izveštaj o brzini
, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = . , Lokacija = 44-78645 20 476278. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 95 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 09-54-04. , Lokacija = 44.83412820.335008. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 52 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 11-55.53. , Lokacija = 44- 833057, 20.354222. , Trajanje prekoracenja brzine = 265. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 58 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20
26 Izveštaj o brzini
23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 11-57.49. , Lokacija = . , Trajanje prekoracenja brzine = 6min Is. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 12-05-06. , Lokacija = 44-794912, 20.435252. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 64 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 12-07.33. , Lokacija = . , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 84 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20
26 Izveštaj o brzini
23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 13-53-14. , Lokacija = 44.74894820.356383. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 59 knh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 14-33-41. , Lokacija = 44-744217, 20-3648. , Trajanje prekoracenja brzine = Amin 485. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 14-50-53. , Lokacija = 44.78899220,42104. , Trajanje prekoracenja brzine = 44s. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 66 knh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20
26 Izveštaj o brzini
23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 14-56-15. , Lokacija = 44.79528820.45829. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 59 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = B6 1193 DT. , Datum = . , Lokacija = . , Trajanje prekoracenja brzine = 29min 13s. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 129 knh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 16-02-14. , Lokacija = 44-57861520.895208. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 68 knvh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. ,
26 Izveštaj o brzini
2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = 2023-11-20 16-03-35. , Lokacija = 44.58792320.896888. , Trajanje prekoracenja brzine = 17s. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 85 knh. , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT. , Datum = . , Lokacija = . , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . , 2023-11-20 23.45.00 (UTC +1). = Sloba. , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . 15, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 15, Datum = 2023-11-20 09-42-36. 15, Lokacija = 44.78658220.475855. 15, Trajanje prekoracenja brzine = . 15, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 94 knvh. 15, 2023-11-20 23.45.00 (UTC
26 Izveštaj o brzini
+1). = . 15, 2023-11-20 23.45.00 (UTC +1).Telefon = . 15, 2023-11-20 23.45.00 (UTC +1).Opis = . 16, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 16, Datum = . 16, Lokacija = 44 83412 20.333855. 16, Trajanje prekoracenja brzine = . 16, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . 16, 2023-11-20 23.45.00 (UTC +1). = . 16, 2023-11-20 23.45.00 (UTC +1).Telefon = . 16, 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. , Datum = 2023-11-20 11-54-09. , Lokacija = 44.83400520.337308. , Trajanje prekoracenja brzine = . , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 51 knh. , 2023-11-20 23.45.00 (UTC +1). = . , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . 18, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 18, Datum = 2023-11-20 11-55.28. 18, Lokacija = 44.8333720-349418. 18, Trajanje prekoracenja brzine = 43s. 18, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 58
26 Izveštaj o brzini
knvh. 18, 2023-11-20 23.45.00 (UTC +1). = . 18, 2023-11-20 23.45.00 (UTC +1).Telefon = . 18, 2023-11-20 23.45.00 (UTC +1).Opis = . , izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. , Datum = 2023-11-20 11-57.42. , Lokacija = 44.83080320.37311. , Trajanje prekoracenja brzine = Amin 40s. , 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 88 knvh. , 2023-11-20 23.45.00 (UTC +1). = . , 2023-11-20 23.45.00 (UTC +1).Telefon = . , 2023-11-20 23.45.00 (UTC +1).Opis = . 20, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 20, Datum = 2023-11-20 12-02-58. 20, Lokacija = 44-802225,20-.441723. 20, Trajanje prekoracenja brzine = 50s. 20, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 67 knvh. 20, 2023-11-20 23.45.00 (UTC +1). = . 20, 2023-11-20 23.45.00 (UTC +1).Telefon = . 20, 2023-11-20 23.45.00 (UTC +1).Opis = . 21, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193 DT ext. 21, Datum = 2023-11-20 12-05.17. 21, Lokacija = 20,433355. 21, Trajanje
26 Izveštaj o brzini
prekoracenja brzine = . 21, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . 21, 2023-11-20 23.45.00 (UTC +1). = . 21, 2023-11-20 23.45.00 (UTC +1).Telefon = . 21, 2023-11-20 23.45.00 (UTC +1).Opis = . 22, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 22, Datum = 2023-11-20 12-07-41. 22, Lokacija = 20.413642. 22, Trajanje prekoracenja brzine = Smin 7s. 22, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 84 knvh. 22, 2023-11-20 23.45.00 (UTC +1). = . 22, 2023-11-20 23.45.00 (UTC +1).Telefon = . 22, 2023-11-20 23.45.00 (UTC +1).Opis = . 23, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 23, Datum = 2023-11-20 13-53.15. 23, Lokacija = 44 748920.356403. 23, Trajanje prekoracenja brzine = . 23, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 62 knh. 23, 2023-11-20 23.45.00 (UTC +1). = . 23, 2023-11-20 23.45.00 (UTC +1).Telefon = . 23, 2023-11-20 23.45.00 (UTC +1).Opis = . 24, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 24, Datum =
26 Izveštaj o brzini
2023-11-20 14-33.37. 24, Lokacija = 44.74383320.36392. 24, Trajanje prekoracenja brzine = Amin 52s. 24, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 77 knvh. 24, 2023-11-20 23.45.00 (UTC +1). = . 24, 2023-11-20 23.45.00 (UTC +1).Telefon = . 24, 2023-11-20 23.45.00 (UTC +1).Opis = . 25, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 25, Datum = 2023-11-20 14-50-56. 25, Lokacija = 44.789318,20.421602. 25, Trajanje prekoracenja brzine = 465. 25, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 66 knvh. 25, 2023-11-20 23.45.00 (UTC +1). = . 25, 2023-11-20 23.45.00 (UTC +1).Telefon = . 25, 2023-11-20 23.45.00 (UTC +1).Opis = . 26, izveštaja: Izveštaj brzini Tip.Voziloz = BG 1193-DT ext. 26, Datum = 2023-11-20 14-56.17. 26, Lokacija = . 26, Trajanje prekoracenja brzine = . 26, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = . 26, 2023-11-20 23.45.00 (UTC +1). = . 26, 2023-11-20 23.45.00 (UTC +1).Telefon = . 26, 2023-11-20 23.45.00 (UTC +1).Opis = . 27,
26 Izveštaj o brzini
izveštaja: Izveštaj brzini Tip.Voziloz = . 27, Datum = 15-32-09. 27, Lokacija = 44.782007,20.48817. 27, Trajanje prekoracenja brzine = . 27, 2023-11-20 23.45.00 (UTC +1).Maksimalna brzina = 127 knvh. 27, 2023-11-20 23.45.00 (UTC +1). = . 27, 2023-11-20 23.45.00 (UTC +1).Telefon = . 27, 2023-11-20 23.45.00 (UTC +1).Opis = 
www.mobilesolutions.rs
57
Mobile Solutions
27 Brzine ispod granice
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti gornji prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o prekoračenju brzine vozila u toku vožnje, za one slučajeve gde je brzina bila ispod definisanog praga, pojedinačno za svako vozilo, za definisani vremenski interval u formi koja je prikazana na slici ispod. U tabelarnoj formi prikazani su podaci o:
● Početku i kraju vremenskog intervala u toku kog je vozilo bilo u prekoračenju,
● Trajanju prekoračenja,
● Maksimalnoj dostignutoj brzini u toku prekoračenja,
● Prosečnoj brzini u toku prekoračenja
● Koordinatama lokacije na kojoj se prekoračenje brzine desilo, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa
www.mobilesolutions.rs
58
Mobile Solutions
Tip, 1 = Tip. Tip, 2 = Tip. Tip, 3 = Tip. Tip, 4 = Tip. Tip, 5 = Tip. Voziloz:, 1 = . Voziloz:, 2 = . Voziloz:, 3 = . Voziloz:, 4 = . Voziloz:, 5 = . Pocetak, 1 = Kraj. Pocetak, 2 = Trajanje. Pocetak, 3 = Maksimalna brzina. Pocetak, 4 = Prosecna brzina. Pocetak, 5 = Polozaj. 2023-11-20 00.04.33, 1 = 2023-11-20 09.42.34. 2023-11-20 00.04.33, 2 = 9h 38min 1s. 2023-11-20 00.04.33, 3 = 33 kmh. 2023-11-20 00.04.33, 4 = 13 kmh. 2023-11-20 00.04.33, 5 = 44.78554320.480583. 2023-11-20 09-52-15, 1 = 2023-11-20 09-54-04. 2023-11-20 09-52-15, 2 = Imin 49s. 2023-11-20 09-52-15, 3 = 48 kmh. 2023-11-20 09-52-15, 4 = 28 kmh. 2023-11-20 09-52-15, 5 = . 2023-11-20 09.54.32, 1 = 2023-11-20 11-54-05. 2023-11-20 09.54.32, 2 = Ih S9min 335. 2023-11-20 09.54.32, 3 = 49 kmh. 2023-11-20 09.54.32, 4 = . 2023-11-20 09.54.32, 5 = 44-834253,20-.329808. 2023-11-20 11-54-59, 1 = 2023-11-20 11-55-27. 2023-11-20 11-54-59, 2 = 285. 2023-11-20 11-54-59, 3 = 43 kmh.
Mobile Solutions
2023-11-20 11-54-59, 4 = 32 kmh. 2023-11-20 11-54-59, 5 = 44.833453,20.345872. , 1 = . , 2 = Imin 3s. , 3 = 49 kmh. , 4 = 42 kmh. , 5 = 44.831978 20.364342. , 1 = 2023-11-20 12-05.06. , 2 = . , 3 = 38 kmh. , 4 = 38 kmh. , 5 = 44 795997 20 440185. 2023-11-20 12-06.44, 1 = 2023-11-20 12-07.33. 2023-11-20 12-06.44, 2 = 49s. 2023-11-20 12-06.44, 3 = 10 kmh. 2023-11-20 12-06.44, 4 = 10 kmh. 2023-11-20 12-06.44, 5 = 44.788433,20.419315. 2023-11-20 12-13-09, 1 = 2023-11-20 13-53-14. 2023-11-20 12-13-09, 2 = . 2023-11-20 12-13-09, 3 = 48 kmh. 2023-11-20 12-13-09, 4 = . 2023-11-20 12-13-09, 5 = 44.742753,20.360665. 2023-11-20 13-53.44, 1 = 2023-11-20 14-33-41. 2023-11-20 13-53.44, 2 = 39min 57s. 2023-11-20 13-53.44, 3 = kmh. 2023-11-20 13-53.44, 4 = . 2023-11-20 13-53.44, 5 = 44-746298, 20-.357847. , 1 = 2023-11-20 14-50.53. , 2 = . , 3 = 31 kmh. , 4 = 14 knh. , 5 = 44-784343 , 2041180 /. , 1 = . , 2 = Amin 9s. , 3 = 46 kmh. ,
Mobile Solutions
4 = kmh. , 5 = . 2023-11-20 14.56.51, 1 = 2023-11-20 15.32.05. 2023-11-20 14.56.51, 2 = 35min 14s. 2023-11-20 14.56.51, 3 = 48 kmh. 2023-11-20 14.56.51, 4 = 18 kmh. 2023-11-20 14.56.51, 5 = 44 79380820,462813. 2023-11-20 16-01.22, 1 = . 2023-11-20 16-01.22, 2 = 52s. 2023-11-20 16-01.22, 3 = 43 kmh. 2023-11-20 16-01.22, 4 = 34 kmh. 2023-11-20 16-01.22, 5 = 44.57543 20.895497. 2023-11-20 16-02-38, 1 = 2023-11-20 16-03-35. 2023-11-20 16-02-38, 2 = . 2023-11-20 16-02-38, 3 = 47 kmh. 2023-11-20 16-02-38, 4 = . 2023-11-20 16-02-38, 5 = 44.582157 20.896117. 2023-11-20 16-03-57, 1 = 2023-11-20 16-0540. 2023-11-20 16-03-57, 2 = . 2023-11-20 16-03-57, 3 = 49 kmh. 2023-11-20 16-03-57, 4 = 45 knh. 2023-11-20 16-03-57, 5 = 44.591753, 20.896245. 2023-11-20 16-06-16, 1 = 2023-11-20 23.37-14. 2023-11-20 16-06-16, 2 = h 3Omin 585. 2023-11-20 16-06-16, 3 = 49 kmh. 2023-11-20 16-06-16, 4 = . 2023-11-20 16-06-16, 5 = . Brojac
Mobile Solutions
brzine ispod limita:, 1 = Brojac brzine ispod limita:. Brojac brzine ispod limita:, 2 = . Brojac brzine ispod limita:, 3 = . Brojac brzine ispod limita:, 4 = . Brojac brzine ispod limita:, 5 = 
www.mobilesolutions.rs
59
Mobile Solutions
28 Geozone
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz vozila sa informacijama o obidjenim geozonama, vremena ulaska i izlaska iz njih, predjenog puta i statistika brzina unutar geozone.
www.mobilesolutions.rs
60
Mobile Solutions
29 Geozona ulaz/izlaz
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz vozila sa informacijama o obidjenim geozonama, vremena ulaska i izlaska iz njih, predjenog puta i linkom ka poziciji ma mapi.
www.mobilesolutions.rs
61
Mobile Solutions
30 Geofence in/out merged
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz vozila i ulazaka u geozone sortirano po datumu.
Izveštaj sadrži podatke o vremenu ulaska i izlaska iz geozone, predjenom putu unutar geozone, ime geozone, kao i link ka tačnoj poziciji vozila.
www.mobilesolutions.rs
62
Mobile Solutions
30 Geofence in/out merged
Minshubishi L200 BG 2257 PX, Datum (U zoni) = Minshubishi L200 BG 2257 PX. Minshubishi L200 BG 2257 PX, Vreme (U zoni) = Minshubishi L200 BG 2257 PX. Minshubishi L200 BG 2257 PX, Datum (Izvan zone) = Minshubishi L200 BG 2257 PX. Minshubishi L200 BG 2257 PX, Vreme (Izvan zone) = Minshubishi L200 BG 2257 PX. Minshubishi L200 BG 2257 PX, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Na Vaš zehtev nije pronadeno nista. Minshubishi L200 BG 2257 PX, Rastojanje = . Minshubishi L200 BG 2257 PX, Ime geozone = . Minshubishi L200 BG 2257 PX, Položaj = . Caddy BG 1188-MU, Datum (U zoni) = 2022-11-01. Caddy BG 1188-MU, Vreme (U zoni) = 08-10-61. Caddy BG 1188-MU, Datum (Izvan zone) = 2023-11-01. Caddy BG 1188-MU, Vreme (Izvan zone) = 08-11-21. Caddy BG 1188-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . Caddy BG 1188-MU, Rastojanje = 0.4 km. Caddy BG 1188-MU, Ime geozone = . Caddy BG 1188-MU, Položaj = 44 80171620.456407. BG 1103-DT, Datum (U zoni) = 2022-11-01. BG 1103-DT, Vreme (U zoni) = . BG 1103-DT, Datum (Izvan zone) = 2023-11-01. BG 1103-DT, Vreme
30 Geofence in/out merged
(Izvan zone) = . BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = 0.81 km. BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj = . Caddy BG 1188-MU, Datum (U zoni) = 2022-11-02. Caddy BG 1188-MU, Vreme (U zoni) = 08-07-14. Caddy BG 1188-MU, Datum (Izvan zone) = 2023-11-02. Caddy BG 1188-MU, Vreme (Izvan zone) = . Caddy BG 1188-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . Caddy BG 1188-MU, Rastojanje = . Caddy BG 1188-MU, Ime geozone = Geozona Kneza Milosa. Caddy BG 1188-MU, Položaj = 44.80217820.458. BG 1103-DT, Datum (U zoni) = 2022-11-02. BG 1103-DT, Vreme (U zoni) = . BG 1103-DT, Datum (Izvan zone) = 2023-11-02. BG 1103-DT, Vreme (Izvan zone) = 08.44.50. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = . BG 1103-DT, Ime geozone = E75kod Dusanovca. BG 1103-DT, Položaj = . BG 1705-UZ, Datum (U zoni) = 2022-11-02. BG 1705-UZ, Vreme (U zoni) = . BG 1705-UZ, Datum (Izvan zone) = 2023-11-02. BG 1705-UZ, Vreme
30 Geofence in/out merged
(Izvan zone) = . BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1705-UZ, Rastojanje = 0.04 km. BG 1705-UZ, Ime geozone = E-75kod Dusanovca. BG 1705-UZ, Položaj = . BG 1705-UZ, Datum (U zoni) = 2022-11-02. BG 1705-UZ, Vreme (U zoni) = . BG 1705-UZ, Datum (Izvan zone) = 2023-11-02. BG 1705-UZ, Vreme (Izvan zone) = 00-16-42. BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1705-UZ, Rastojanje = 0.67km. BG 1705-UZ, Ime geozone = E-75kod Dusanovca. BG 1705-UZ, Položaj = . BG 1705-UZ, Datum (U zoni) = . BG 1705-UZ, Vreme (U zoni) = . BG 1705-UZ, Datum (Izvan zone) = 2023-14-02. BG 1705-UZ, Vreme (Izvan zone) = 1432.13. BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1705-UZ, Rastojanje = . BG 1705-UZ, Ime geozone = . BG 1705-UZ, Položaj = 4478107320.480103. Caddy BG 1188-MU, Datum (U zoni) = 2022-11-02. Caddy BG 1188-MU, Vreme (U zoni) = 172702. Caddy BG 1188-MU, Datum (Izvan zone) = 2023-11-02. Caddy BG 1188-MU, Vreme (Izvan zone) = . Caddy
30 Geofence in/out merged
BG 1188-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. Caddy BG 1188-MU, Rastojanje = 0.08 km. Caddy BG 1188-MU, Ime geozone = . Caddy BG 1188-MU, Položaj = 44.80157 , 20.455257. BG 1103-DT, Datum (U zoni) = 2022-11-03. BG 1103-DT, Vreme (U zoni) = . BG 1103-DT, Datum (Izvan zone) = . BG 1103-DT, Vreme (Izvan zone) = 12.21.35. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = . BG 1103-DT, Ime geozone = . BG 1103-DT, Položaj = 44 78207220.488055. BG 1103-DT, Datum (U zoni) = 2022-11-06. BG 1103-DT, Vreme (U zoni) = . BG 1103-DT, Datum (Izvan zone) = 2023-11-00. BG 1103-DT, Vreme (Izvan zone) = . BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1103-DT, Rastojanje = 0.04. BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj = . BG 1705-Uz, Datum (U zoni) = . BG 1705-Uz, Vreme (U zoni) = . BG 1705-Uz, Datum (Izvan zone) = 2023-11-07. BG 1705-Uz, Vreme (Izvan zone) = . BG 1705-Uz, Mirovanje sredstva za rad (trajanje
30 Geofence in/out merged
Zaustavljanja) = Os. BG 1705-Uz, Rastojanje = . BG 1705-Uz, Ime geozone = E-75kod Dusanovca. BG 1705-Uz, Položaj = . BG 1705-UZ, Datum (U zoni) = 2023-11-07. BG 1705-UZ, Vreme (U zoni) = 12-18-30. BG 1705-UZ, Datum (Izvan zone) = 2023-11-07. BG 1705-UZ, Vreme (Izvan zone) = . BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1705-UZ, Rastojanje = . BG 1705-UZ, Ime geozone = . BG 1705-UZ, Položaj = 44.80147220.455. BG 1705-UZ, Datum (U zoni) = 2022-11-08. BG 1705-UZ, Vreme (U zoni) = . BG 1705-UZ, Datum (Izvan zone) = 2023-11-08. BG 1705-UZ, Vreme (Izvan zone) = . BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1705-UZ, Rastojanje = 0.13kn. BG 1705-UZ, Ime geozone = E-75kod Dusanovca. BG 1705-UZ, Položaj = . , Datum (U zoni) = 2022-11-08. , Vreme (U zoni) = 08-48-21. , Datum (Izvan zone) = 2023-11-08. , Vreme (Izvan zone) = . , Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. , Rastojanje = 0.06 K. , Ime geozone = E-75kod Dusanovca. , Položaj = . BG
30 Geofence in/out merged
1705-Uz, Datum (U zoni) = 2022-11-08. BG 1705-Uz, Vreme (U zoni) = . BG 1705-Uz, Datum (Izvan zone) = 2023-11-08. BG 1705-Uz, Vreme (Izvan zone) = 08-40-41. BG 1705-Uz, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1705-Uz, Rastojanje = 0.26 km. BG 1705-Uz, Ime geozone = E-75kod Dusanovca. BG 1705-Uz, Položaj = . Caddy BG 1188-MU, Datum (U zoni) = . Caddy BG 1188-MU, Vreme (U zoni) = 00-24-23. Caddy BG 1188-MU, Datum (Izvan zone) = 2023-11-00. Caddy BG 1188-MU, Vreme (Izvan zone) = . Caddy BG 1188-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . Caddy BG 1188-MU, Rastojanje = . Caddy BG 1188-MU, Ime geozone = . Caddy BG 1188-MU, Položaj = 44 802172 20.455905. BG 1103-DT, Datum (U zoni) = 2022-11-13. BG 1103-DT, Vreme (U zoni) = 14-24-40. BG 1103-DT, Datum (Izvan zone) = 2023-14-13. BG 1103-DT, Vreme (Izvan zone) = 14-25.21. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = . BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj =
30 Geofence in/out merged
44-782108, 20.488402. BG 1103-DT, Datum (U zoni) = 2022-11-16. BG 1103-DT, Vreme (U zoni) = 10-20.53. BG 1103-DT, Datum (Izvan zone) = 2023-11-10. BG 1103-DT, Vreme (Izvan zone) = 16.27.32. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1103-DT, Rastojanje = 0.81 km. BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj = 44. , Datum (U zoni) = 2022-11217. , Vreme (U zoni) = 08-20-40. , Datum (Izvan zone) = . , Vreme (Izvan zone) = 08.40.40. , Mirovanje sredstva za rad (trajanje Zaustavljanja) = . , Rastojanje = 0.21km. , Ime geozone = E75kod Dusanovca. , Položaj = . BG 1705-UZ, Datum (U zoni) = 2022-11-17. BG 1705-UZ, Vreme (U zoni) = 08-43-15. BG 1705-UZ, Datum (Izvan zone) = 2023-11-17. BG 1705-UZ, Vreme (Izvan zone) = 08-43.30. BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. BG 1705-UZ, Rastojanje = 0.03. BG 1705-UZ, Ime geozone = E-75 kod Dusanovca. BG 1705-UZ, Položaj = 44. BG 1705-UZ, Datum (U zoni) = . BG 1705-UZ, Vreme (U zoni) =
30 Geofence in/out merged
08-43-21. BG 1705-UZ, Datum (Izvan zone) = . BG 1705-UZ, Vreme (Izvan zone) = 08.44.27. BG 1705-UZ, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1705-UZ, Rastojanje = 0.23 km. BG 1705-UZ, Ime geozone = E-75kod Dusanovca. BG 1705-UZ, Položaj = . Caody B6 1108-MU, Datum (U zoni) = 2023-11-20. Caody B6 1108-MU, Vreme (U zoni) = . Caody B6 1108-MU, Datum (Izvan zone) = 2023-11-20. Caody B6 1108-MU, Vreme (Izvan zone) = . Caody B6 1108-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . Caody B6 1108-MU, Rastojanje = 0.20k. Caody B6 1108-MU, Ime geozone = E-75 kod Dusanovca. Caody B6 1108-MU, Položaj = 44-783487 20.483332. Caddy BG 1188-MU, Datum (U zoni) = 2022-11-20. Caddy BG 1188-MU, Vreme (U zoni) = 16.61-25. Caddy BG 1188-MU, Datum (Izvan zone) = 2023-11-20. Caddy BG 1188-MU, Vreme (Izvan zone) = 16.52.23. Caddy BG 1188-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. Caddy BG 1188-MU, Rastojanje = . Caddy BG 1188-MU, Ime geozone = E-75kod Dusanovca. Caddy BG 1188-MU, Položaj = . , Datum (U
30 Geofence in/out merged
zoni) = 2023-11-22. , Vreme (U zoni) = . , Datum (Izvan zone) = 2023-11-22. , Vreme (Izvan zone) = 00.08.30. , Mirovanje sredstva za rad (trajanje Zaustavljanja) = Os. , Rastojanje = . , Ime geozone = E-75 kod Dusanovca. , Položaj = . Caddy BG 1108-MU, Datum (U zoni) = 2022-11-22. Caddy BG 1108-MU, Vreme (U zoni) = 16-10-01. Caddy BG 1108-MU, Datum (Izvan zone) = 2023-11-22. Caddy BG 1108-MU, Vreme (Izvan zone) = 16-10-43. Caddy BG 1108-MU, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . Caddy BG 1108-MU, Rastojanje = . Caddy BG 1108-MU, Ime geozone = E-75 kod Dusanovca. Caddy BG 1108-MU, Položaj = . BG 1103-DT, Datum (U zoni) = . BG 1103-DT, Vreme (U zoni) = 08-25-44. BG 1103-DT, Datum (Izvan zone) = 2023-11-24. BG 1103-DT, Vreme (Izvan zone) = . BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = 0.50 km. BG 1103-DT, Ime geozone = E-75kod Dusanovca. BG 1103-DT, Položaj = 44-78222820.487013. BG 1103-DT, Datum (U zoni) = 2022-11-25. BG 1103-DT, Vreme (U zoni) = 13-23-11.
30 Geofence in/out merged
BG 1103-DT, Datum (Izvan zone) = 2023-11-25. BG 1103-DT, Vreme (Izvan zone) = 12-23.40. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = . BG 1103-DT, Rastojanje = . BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj = 44-78207820.488835. BG 1103-DT, Datum (U zoni) = 2022-11-30. BG 1103-DT, Vreme (U zoni) = 08-62-23. BG 1103-DT, Datum (Izvan zone) = 2023-11-30. BG 1103-DT, Vreme (Izvan zone) = 08-57.22. BG 1103-DT, Mirovanje sredstva za rad (trajanje Zaustavljanja) = Inun 15. BG 1103-DT, Rastojanje = 0.67 km 0.56 km. BG 1103-DT, Ime geozone = E-75 kod Dusanovca. BG 1103-DT, Položaj = 44 78174820.401418
www.mobilesolutions.rs
63
Mobile Solutions
31 Geozone ulaz/izlaz mod 24 sata
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz vozila i ulazaka u geozone grupisano po vozilu i sortirano po datumu.
Izveštaj sadrži podatke o vremenu ulaska i izlaska iz geozone, predjenom putu unutar geozone, ime geozone, kao i link ka tačnoj poziciji vozila.
www.mobilesolutions.rs
64
2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1)
U zoni,  = Izvan zone. U zoni,  = Trajanje. U zoni,  = Rastojanje. U zoni,  = Ime geozone. U zoni,  = Položaj. 2023-11-01 08-64-60,  = . 2023-11-01 08-64-60,  = imin 525. 2023-11-01 08-64-60,  = 0.55 km. 2023-11-01 08-64-60,  = E75 kod Dusanovca. 2023-11-01 08-64-60,  = . 2023-11-02 08-40-40,  = 2023-11-02 08.44.50. 2023-11-02 08-40-40,  = . 2023-11-02 08-40-40,  = 0.6 km. 2023-11-02 08-40-40,  = E76kod Dusanovca. 2023-11-02 08-40-40,  = . ,  = 2023-11-03 13.21.35. ,  = 435. ,  = 0.82 km. ,  = E-76kod Dusanovca. ,  = 44.78207220.480056. ,  = . ,  = Smin 385. ,  = . ,  = E-76 kod Dusanovca. ,  = 44.78173320.482407. 2023-11-13 14-24-40,  = 2023-11-13 14-25.21. 2023-11-13 14-24-40,  = 325. 2023-11-13 14-24-40,  = 0.82 km. 2023-11-13 14-24-40,  = E-76kod Dusanovca. 2023-11-13 14-24-40,  = 44.78210320.488402. 2023-11-10 10-20-53,  = 2023-11-16 16.27.32. 2023-11-10 10-20-53,  = 385. 2023-11-10 10-20-53,
2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1)
= 0.82. 2023-11-10 10-20-53,  = E-75 kod Dusanovca. 2023-11-10 10-20-53,  = . 2023-11-22 00-01-41,  = 2023-11-22 00-08.30. 2023-11-22 00-01-41,  = . 2023-11-22 00-01-41,  = . 2023-11-22 00-01-41,  = E-76kod Dusanovca. 2023-11-22 00-01-41,  = . ,  = 2023-11-24 08.36.21. ,  = . ,  = 0.81 km. ,  = E-75 kod Dusanovca. ,  = 44 782228,20.487013. ,  = . ,  = 365. ,  = . ,  = . ,  = 44-782078,20.488835. 2023-11-30 08-62-23,  = 2023-11-20 08.57.22. 2023-11-30 08-62-23,  = . 2023-11-30 08-62-23,  = . 2023-11-30 08-62-23,  = E76kod Dusanovcs. 2023-11-30 08-62-23,  = 44.78174820.401418
Tip izveštaja: Geozone ulazfizlaz mod 24 sata
2023-11-01 00.00.00
2023-12-01 00.00.00 (UTC +1)
Tip izveštaja: Geozone ulazfizlaz mod 24 sata
U zoni,  = Izvan zone. U zoni,  = Trajanje. U zoni,  = Rastojanje. U zoni,  = Ime Qeozone. U zoni,  = Položaj. ,  = . ,  = 145. ,  = . ,  = E-75 kod Dusanovca. ,  = . ,  = . ,  = Imin 425. ,  = 0.5 km. ,  = E-75 kod Dusanovca. ,  = . 2023-11-02 14.31245,  = 2022-11-02 14.32.13. 2023-11-02 14.31245,  = 285. 2023-11-02 14.31245,  = . 2023-11-02 14.31245,  = E-75 kod Dusanovca. 2023-11-02 14.31245,  = . 2023-11-07 08-51-57,  = . 2023-11-07 08-51-57,  = 2min 325. 2023-11-07 08-51-57,  = . 2023-11-07 08-51-57,  = E-75 kod Dusanovca. 2023-11-07 08-51-57,  = . 2023-11-07 12-18-20,  = 2022-11-07 12.10.08. 2023-11-07 12-18-20,  = . 2023-11-07 12-18-20,  = 0.4 km. 2023-11-07 12-18-20,  = . 2023-11-07 12-18-20,  = 44.80147220.466. ,  = 2022-11-08 08.47.20. ,  = 275. ,  = . ,  = E-75 kod Dusanovca. ,  = . 2023-11-08 08-48-21,  = . 2023-11-08 08-48-21,  = . 2023-11-08 08-48-21,  = . 2023-11-08 08-48-21,  = E75kod Dusanovca. 2023-11-08 08-48-21,
Tip izveštaja: Geozone ulazfizlaz mod 24 sata
= 44.78315,20.484557. 2023-11-08 08-40-03,  = . 2023-11-08 08-40-03,  = 285. 2023-11-08 08-40-03,  = 0.01. 2023-11-08 08-40-03,  = E-75 kod Dusanovca. 2023-11-08 08-40-03,  = . 2023-11-17 08-30-40,  = . 2023-11-17 08-30-40,  = Imin 0s. 2023-11-17 08-30-40,  = . 2023-11-17 08-30-40,  = E-75 kod Dusanovca. 2023-11-17 08-30-40,  = 44.78187520.401107. 2023-11-17 08-43-15,  = 2022-11-17 08.43.30. 2023-11-17 08-43-15,  = 155. 2023-11-17 08-43-15,  = 0.04 m. 2023-11-17 08-43-15,  = E-75 kod Dusanovca. 2023-11-17 08-43-15,  = . 2023-11-17 08-43-21,  = 2022-11-17 08.44.27. 2023-11-17 08-43-21,  = . 2023-11-17 08-43-21,  = . 2023-11-17 08-43-21,  = E-75 kod Dusanovca. 2023-11-17 08-43-21,  = 44
www.mobilesolutions.rs
65
Mobile Solutions
Mobile Solutions
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo po dva reda za svaki boravak u geozoni vozila - jedan sa informacijom koliko je vremena bio uključen kontakt, a drugi koliko je bio isključen kontakt.
Izveštaj sadrži podatke o vremenu ulaska i izlaska iz geozone, predjenom putu unutar geozone, ime geozone, kao i link ka tačnoj poziciji vozila.
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
,  = 2023-11-01 08.56-48. , Trajanje = Imin 525. , Ime geozone = . , iskljuc kontakta = . , Položaj = . 2023-11-01 08-64-66,  = . 2023-11-01 08-64-66, Trajanje = Os. 2023-11-01 08-64-66, Ime geozone = E-76 koo Dusanovca. 2023-11-01 08-64-66, iskljuc kontakta = Of. 2023-11-01 08-64-66, Položaj = . ,  = . , Trajanje = . , Ime geozone = E76kod Dusanovca. , iskljuc kontakta = . , Položaj = . 2023-11-02 08-40-40,  = 2023-11-02 08,44.50. 2023-11-02 08-40-40, Trajanje = Os. 2023-11-02 08-40-40, Ime geozone = E-76kod Dusanovca. 2023-11-02 08-40-40, iskljuc kontakta = . 2023-11-02 08-40-40, Položaj = . ,  = 2023-11-03 13.21236. , Trajanje = . , Ime geozone = E76kod Dusanovca. , iskljuc kontakta = . , Položaj = . 2023-11-03 13-20-62,  = 2023-11-03 13-21-36. 2023-11-03 13-20-62, Trajanje = . 2023-11-03 13-20-62, Ime geozone = E-76koo Dusanovca. 2023-11-03 13-20-62, iskljuc kontakta = Of. 2023-11-03 13-20-62, Položaj = . 2023-11-00 08-31-31,
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
= . 2023-11-00 08-31-31, Trajanje = Bmin 285. 2023-11-00 08-31-31, Ime geozone = E-75 kod Dusanovca. 2023-11-00 08-31-31, iskljuc kontakta = . 2023-11-00 08-31-31, Položaj = . ,  = . , Trajanje = . , Ime geozone = . , iskljuc kontakta = Of. , Položaj = . 2023-11-13 14-24-40,  = 2023-11-13 14.25.21. 2023-11-13 14-24-40, Trajanje = . 2023-11-13 14-24-40, Ime geozone = E75kod Dusanovca. 2023-11-13 14-24-40, iskljuc kontakta = . 2023-11-13 14-24-40, Položaj = . 2023-11-13 14-24-40,  = 2023-11-13 14.25.21. 2023-11-13 14-24-40, Trajanje = . 2023-11-13 14-24-40, Ime geozone = E-75 kod Dusanovca. 2023-11-13 14-24-40, iskljuc kontakta = Of. 2023-11-13 14-24-40, Položaj = . 2023-11-10 10-20-53,  = 2023-11-16 16.27.32. 2023-11-10 10-20-53, Trajanje = . 2023-11-10 10-20-53, Ime geozone = E-76 Kod Dusanovca. 2023-11-10 10-20-53, iskljuc kontakta = . 2023-11-10 10-20-53, Položaj = 44.78176220.401315. ,
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
= 2023-11-16 16.27.32. , Trajanje = Os. , Ime geozone = . , iskljuc kontakta = Of. , Položaj = . 2023-11-22 00-01-41,  = 2023-11-22 08.08.30. 2023-11-22 00-01-41, Trajanje = . 2023-11-22 00-01-41, Ime geozone = E76kod Dusanovca. 2023-11-22 00-01-41, iskljuc kontakta = O. 2023-11-22 00-01-41, Položaj = . 2023-11-22 08-01-41,  = . 2023-11-22 08-01-41, Trajanje = Imin 0s. 2023-11-22 08-01-41, Ime geozone = E-76kod Dusanovca. 2023-11-22 08-01-41, iskljuc kontakta = . 2023-11-22 08-01-41, Položaj = . 2023-11-24 08-36-44,  = 2023-11-24 08.36.21. 2023-11-24 08-36-44, Trajanje = 375. 2023-11-24 08-36-44, Ime geozone = E76kod Dusanovca. 2023-11-24 08-36-44, iskljuc kontakta = . 2023-11-24 08-36-44, Položaj = 44.782228 20.487013. ,  = 2023-11-24 08-36-21. , Trajanje = . , Ime geozone = E-76 Koo Dusanovca. , iskljuc kontakta = Of. , Položaj = 44-78222820.487013. ,
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
= 2023-11-25 13.23,40. , Trajanje = . , Ime geozone = E-76kod Dusanovca. , iskljuc kontakta = . , Položaj = . 2023-11-26 13-23-11,  = 2023-11-25 13.23,40. 2023-11-26 13-23-11, Trajanje = . 2023-11-26 13-23-11, Ime geozone = . 2023-11-26 13-23-11, iskljuc kontakta = Of. 2023-11-26 13-23-11, Položaj = 44-78207820.488825. 2023-11-30 08-52 23,  = 2023-11-30 08.57.22. 2023-11-30 08-52 23, Trajanje = . 2023-11-30 08-52 23, Ime geozone = . 2023-11-30 08-52 23, iskljuc kontakta = . 2023-11-30 08-52 23, Položaj = . 2023-11-30 08-62-23,  = 2023-11-30 08-57-22. 2023-11-30 08-62-23, Trajanje = . 2023-11-30 08-62-23, Ime geozone = E-75 kod Dusanovca. 2023-11-30 08-62-23, iskljuc kontakta = Of. 2023-11-30 08-62-23, Položaj = 44-781748,20.401418. 2023-11-30 08-62-23,  = E-75<od Dusanovca. 2023-11-30 08-62-23, Trajanje = . 2023-11-30 08-62-23, Ime geozone = . 2023-11-30 08-62-23, iskljuc kontakta = . 2023-11-30 08-62-23, Položaj = 
32 Geozona ulaz/izlaz (Uklj. / isključ. kontakta)
www.mobilesolutions.rs
66
Mobile Solutions
33 Geozona ulaz/izlaz (Shift)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Postoji i opcija da se definiše pomereni start i kraj posmatranog perioda.
Nakon generisanja izveštaja dobićemo prikaz:
2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1), 1 = 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1). 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1), 2 = 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1). 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1), 3 = 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1). 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1), 4 = 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1). 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1), 5 = 2023-11-01 00-00-00 2023-12-01 00:00.00 (UTC +1). , 1 = . , 2 = Smena vremena. , 3 = Kasni ulazak. , 4 = Kasni izlaz. , 5 = Excessive exit. BG 1103-DT, 1 = E-75 kod Dusanovca. BG 1103-DT, 2 = 08.05 16.55. BG 1103-DT, 3 = 2022-11-01 08.54.50. BG 1103-DT, 4 = . BG 1103-DT, 5 = . BG 1103-DT, 1 = E-75 kod Dusanovca. BG 1103-DT, 2 = 16.65. BG 1103-DT, 3 = . BG 1103-DT, 4 = 2023-11-02 08.44-60. BG 1103-DT, 5 = . BG 1103-DT, 1 = E-75 kod
Nakon generisanja izveštaja dobićemo prikaz:
Dusanovca. BG 1103-DT, 2 = 08.05 - 16.55. BG 1103-DT, 3 = . BG 1103-DT, 4 = 2023-11-03 13.21.35. BG 1103-DT, 5 = . BG 1103-DT, 1 = E-75 kod Dusanovca. BG 1103-DT, 2 = 08.05 16.55. BG 1103-DT, 3 = 2022-11-00 08.31.31. BG 1103-DT, 4 = 2023-11-00 08.37.00. BG 1103-DT, 5 = . BG 1103-DT, 1 = E75 kod Dusanovca. BG 1103-DT, 2 = . BG 1103-DT, 3 = 2023-11-13 14.24,40. BG 1103-DT, 4 = 2023-11-13 14.25.21. BG 1103-DT, 5 = . , 1 = E-75 kod Dusanovca. , 2 = 08.05 16.55. , 3 = . , 4 = 2023-11-16 16.27.32. , 5 = . BG 1103-DT, 1 = E-75 kod Dusanovca. BG 1103-DT, 2 = 08-05 16.65. BG 1103-DT, 3 = . BG 1103-DT, 4 = . BG 1103-DT, 5 = . BG 1103-DT, 1 = E-75 kod Dusanovca. BG 1103-DT, 2 = 08.05 16.55. BG 1103-DT, 3 = 2022-11-24 08.36.44. BG 1103-DT, 4 = 2023-11-24 08.36.21. BG 1103-DT, 5 = . BG 1103-DT, 1 = . BG 1103-DT, 2 = 08.05 16.65. BG 1103-DT, 3 = . BG 1103-DT, 4 = 2023-11-25 13.23.20. BG 1103-DT, 5
Nakon generisanja izveštaja dobićemo prikaz:
= . BG 1103-DT, 1 = E75 kod Dusanovca. BG 1103-DT, 2 = 08.05 - 16.65. BG 1103-DT, 3 = . BG 1103-DT, 4 = 2023-11-20 08.67.22. BG 1103-DT, 5 = . BG 1705-UZ, 1 = E-75 kod Dusanovca. BG 1705-UZ, 2 = 08.05 16.55. BG 1705-UZ, 3 = 2022-11-02 00.14.27. BG 1705-UZ, 4 = 2023-11-02 14.32.13. BG 1705-UZ, 5 = . BG 1705-UZ, 1 = E-75 kod Dusanovca. BG 1705-UZ, 2 = 16.55. BG 1705-UZ, 3 = . BG 1705-UZ, 4 = 2023-11-07 08.55.20. BG 1705-UZ, 5 = . BG 1705-UZ, 1 = Geozona Kneza Milosa. BG 1705-UZ, 2 = 08.05 16.55. BG 1705-UZ, 3 = 2022-11-07 12.18.30. BG 1705-UZ, 4 = 2023-11-07 12.10.06. BG 1705-UZ, 5 = . BG 1705-UZ, 1 = E-75 kod Dusanovca. BG 1705-UZ, 2 = 08.05 16.65. BG 1705-UZ, 3 = . BG 1705-UZ, 4 = . BG 1705-UZ, 5 = . BG 1705-UZ, 1 = . BG 1705-UZ, 2 = 08-05 16.65. BG 1705-UZ, 3 = 2023-11-17 08.30.40. BG 1705-UZ, 4 = 2023-11-17 08.44.27. BG 1705-UZ, 5 = . Caody BG 1188-MU, 1 = Geozona Kneza Milosa. Caody BG
Nakon generisanja izveštaja dobićemo prikaz:
1188-MU, 2 = 08.05 16.55. Caody BG 1188-MU, 3 = 2022-11-01 08.10.51. Caody BG 1188-MU, 4 = 2023-11-01 08.11-21. Caody BG 1188-MU, 5 = . Caddy BG 1188-MU, 1 = Geozona Kneza Milosa. Caddy BG 1188-MU, 2 = 08.05 16.55. Caddy BG 1188-MU, 3 = 2023-11-02 08.07.14. Caddy BG 1188-MU, 4 = 2023-11-02 17.27,48. Caddy BG 1188-MU, 5 = . Caddy BG 1188-MU, 1 = Geozona Kneza Milosa. Caddy BG 1188-MU, 2 = 08.05 16.55. Caddy BG 1188-MU, 3 = 2022-11-00 00.24.33. Caddy BG 1188-MU, 4 = 2023-11-00 00.25.01. Caddy BG 1188-MU, 5 = . Caddy BG 1188-MU, 1 = E-75kod Dusanovca. Caddy BG 1188-MU, 2 = 08.05 16.65. Caddy BG 1188-MU, 3 = 2022-11-20 07.20.02. Caddy BG 1188-MU, 4 = 2023-11-20 15.52.23. Caddy BG 1188-MU, 5 = . Caddy BG 1188-MU, 1 = E-75 kod Dusanovca. Caddy BG 1188-MU, 2 = 16.65. Caddy BG 1188-MU, 3 = . Caddy BG 1188-MU, 4 = . Caddy BG 1188-MU, 5 = . , 1 = . , 2 = . , 3 = Na Vaš zahtev nije pronadeno ništa. , 4 = . , 5 = 
www.mobilesolutions.rs
67
Mobile Solutions
34 Geozona (dodirni sve)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo podatke samo za ona vozila koja su bila u svim izabranim geozonama u izabranom periodu.
www.mobilesolutions.rs
68
Mobile Solutions
35 Geozona (dodirni sve) 2
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo podatke samo za ona vozila koja su bila u svim izabranim geozonama u izabranom periodu uz statistike trajanja pomeranja i mirovanja, kao i rastojanja.
Vozilo2,  = Geozone Trajanje pomeranja. Vozilo2,  = Mirovanje sredstva za rad (trajanje zaustavljanja). Vozilo2, 2023-11-01 00-00.00 2023-12-01 00.00.00 (UTC +1) = Rastojanje. 2023-11-07,  = . 2023-11-07,  = . 2023-11-07, 2023-11-01 00-00.00 2023-12-01 00.00.00 (UTC +1) = . BG 1705-UZ,  = E-75 kod Dusanovca Geozona Kneza Milosa 4min 85. BG 1705-UZ,  = . BG 1705-UZ, 2023-11-01 00-00.00 2023-12-01 00.00.00 (UTC +1) = 1.07 km. ,  = . ,  = . , 2023-11-01 00-00.00 2023-12-01 00.00.00 (UTC +1) = 1.07 km
www.mobilesolutions.rs
69
Mobile Solutions
36 U geozoni (grupisano)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo podatke grupisane po vozilima uz podatke o trajanju boravka u geozoni i predjenom putu.
36 U geozoni (grupisano)
Ime, 1 = . Ime, 2 = Trajanje. Ime, 3 = Rastojanje. E-75 kod Dusanovca, 1 = . E-75 kod Dusanovca, 2 = Zonun 255. E-75 kod Dusanovca, 3 = . Tip izveštaja: U geozoni (grupisano), 1 = . Tip izveštaja: U geozoni (grupisano), 2 = . Tip izveštaja: U geozoni (grupisano), 3 = . Voziloz:, 1 = . Voziloz:, 2 = . Voziloz:, 3 = . Ime geozone, 1 = . Ime geozone, 2 = Trajanje. Ime geozone, 3 = Rastojanje. Geozona Kneza Milosa, 1 = . Geozona Kneza Milosa, 2 = 265. Geozona Kneza Milosa, 3 = . Tip izveštaja: U geozoni (grupisano), 1 = . Tip izveštaja: U geozoni (grupisano), 2 = . Tip izveštaja: U geozoni (grupisano), 3 = 2023-11-01 00.00.00 2023-12-01 00-00.00 (UTC +1). Voziloz-, 1 = Caddy BG 1168-MU. Voziloz-, 2 = . Voziloz-, 3 = . Ime geozone, 1 = . Ime geozone, 2 = Trajanje. Ime geozone, 3 = Rastojanje. , 1 = . , 2 = Inun 425. , 3 = . , 1 = . , 2 = . , 3 = 1-27 Km
www.mobilesolutions.rs
70
Mobile Solutions
37 Devices in geofences
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo podatke po geozonama koja vozila su ih obišla bez daljih statistika.
www.mobilesolutions.rs
71
Mobile Solutions
38 Dogadjaji
www.mobilesolutions.rs
72
Mobile Solutions
Nakon toga dati naziv, odabrati vozila za koja važi alarm. Nakon toga izabrati tip alarma kao i raspored i način obaveštenja (slanje na mail ili push notifikacije). Tipovi su:
● Preko dozvoljene brzine,
● Mirovanje sredstva za rad(trajanje zaustavljanja),
● Trajanje offline,
● Trajanje starta motora,
● Trajanje praznog hoda,
● Uklj./Isklju. Kontakta,
● Početak kretanja,
● Promena vozača,
● Ovlaščenje za promenu vozača,
● Geozona ulaz,
● Geozona izlaz,
● Geozona ulaz/izlaz,
● Prilagodjeni dogadjaji,
● SOS,
● Gorivo(punjenje/istakanje),
● Rastojanje,
● POI - Trajanje zaustavljanja,
● POI - trajanje praznog hoda i
● Task status
www.mobilesolutions.rs
73
Mobile Solutions
39 Nivo goriva
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo grafički prikaz osnovnih informacija o nivou goriva u rezervoaru vozila, pojedinačno za svako vozilo, za definisani vremenski interval. Grafički prikaz se razlikuje u zavisnosti od senzora za prikupljanje podataka o gorivu koji je instaliran u vozilu. Konkretan primer prikaza nivoa goriva na slici ispod je nivo goriva u procentima. Na grafikonu je jasno prikazano očitavanje nivoa u procentima, u datom vremenskom trenutku. Grafikon možemo zumirati i dobiti detaljine informacije prevlačenjem pokazivača miša po grafikonu, koje se očitavaju u gornjem desnom uglu.
www.mobilesolutions.rs
74
Mobile Solutions
40 Punjenje goriva
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo tabelarni prikaz osnovnih informacija o nivou goriva u rezervoaru vozila, pojedinačno za svako vozilo, za definisani vremenski interval, u trenutcima kada je zabeležena veća promena u nivou goriva u rezervoaru. U ovom izveštaju prikazane su one promene gde je nivo goriva rastao, pa je razlika između dva trenutka bila pozitivna. Prikaz se razlikuje u zavisnosti od senzora za prikupljanje podataka o gorivu koji je instaliran u vozilu. Konkretan primer prikaza nivoa goriva na slici ispod je nivo goriva u procentima. U tabeli je jasno prikazano očitavanje nivoa u procentima, u datom vremenskom trenutku sa obračunatom razlikom između dva trenutka. Osim toga imamo i podatak sa koordinatama lokacije na kojoj je promena zabeležena, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa.
40 Punjenje goriva
2023-11-01 07-19.22, BG 1705-UZ.Poslednja vrednost = 30 %. 2023-11-01 07-19.22, Razlika = 68 %. 2023-11-01 07-19.22, Trenutna vrednost = 98 %. 2023-11-01 07-19.22, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 4419746821.110667. 2023-11-01 12-11-40, BG 1705-UZ.Poslednja vrednost = 88 %. 2023-11-01 12-11-40, Razlika = . 2023-11-01 12-11-40, Trenutna vrednost = 92 %. 2023-11-01 12-11-40, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 44.061235 22-102893. 2023-11-02 10-27-42, BG 1705-UZ.Poslednja vrednost = 32 %o. 2023-11-02 10-27-42, Razlika = 2 %o. 2023-11-02 10-27-42, Trenutna vrednost = . 2023-11-02 10-27-42, 2023-12-01 23.45.00 (UTC +1)..Polozaj = . 2023-11-02 17-58-05, BG 1705-UZ.Poslednja vrednost = . 2023-11-02 17-58-05, Razlika = 84 %. 2023-11-02 17-58-05, Trenutna vrednost = 98 %. 2023-11-02 17-58-05, 2023-12-01 23.45.00 (UTC +1)..Polozaj = . 2023-11-03 13-28-54, BG 1705-UZ.Poslednja vrednost = 70 %. 2023-11-03 13-28-54, Razlika = 200.
40 Punjenje goriva
2023-11-03 13-28-54, Trenutna vrednost = . 2023-11-03 13-28-54, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 44116058. 2023-11-07 07-49-36, BG 1705-UZ.Poslednja vrednost = . 2023-11-07 07-49-36, Razlika = . 2023-11-07 07-49-36, Trenutna vrednost = 43 00. 2023-11-07 07-49-36, 2023-12-01 23.45.00 (UTC +1)..Polozaj = . 2023-11-07 08.43-19, BG 1705-UZ.Poslednja vrednost = 35 %. 2023-11-07 08.43-19, Razlika = 2 %. 2023-11-07 08.43-19, Trenutna vrednost = 37 %. 2023-11-07 08.43-19, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 44-78045320-503175. 2023-11-07 1215-57, BG 1705-UZ.Poslednja vrednost = 32 %. 2023-11-07 1215-57, Razlika = . 2023-11-07 1215-57, Trenutna vrednost = 35 %. 2023-11-07 1215-57, 2023-12-01 23.45.00 (UTC +1)..Polozaj = . 2023-11-07 16-53-45, BG 1705-UZ.Poslednja vrednost = 29 %. 2023-11-07 16-53-45, Razlika = . 2023-11-07 16-53-45, Trenutna vrednost = 98 %. 2023-11-07 16-53-45, 2023-12-01 23.45.00 (UTC +1)..Polozaj =
40 Punjenje goriva
44-70270320.572998. 2023-11-09 08-03-42, BG 1705-UZ.Poslednja vrednost = 80 %. 2023-11-09 08-03-42, Razlika = 3 %. 2023-11-09 08-03-42, Trenutna vrednost = 83 %. 2023-11-09 08-03-42, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 44-64150520-938695. 2023-11-09 15-16-46, BG 1705-UZ.Poslednja vrednost = 72 %. 2023-11-09 15-16-46, Razlika = . 2023-11-09 15-16-46, Trenutna vrednost = . 2023-11-09 15-16-46, 2023-12-01 23.45.00 (UTC +1)..Polozaj = . 2023-11-17 20-21-15, BG 1705-UZ.Poslednja vrednost = 51 %. 2023-11-17 20-21-15, Razlika = . 2023-11-17 20-21-15, Trenutna vrednost = 59 %. 2023-11-17 20-21-15, 2023-12-01 23.45.00 (UTC +1)..Polozaj = 4464370720.91106
www.mobilesolutions.rs
75
www.mobilesolutions.rs
76
Mobile Solutions
41 Nagli pad nivoa goriva
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo tabelarni prikaz osnovnih informacija o nivou goriva u rezervoaru vozila, pojedinačno za svako vozilo, za definisani vremenski interval, u trenutcima kada je zabeležena veća promena u nivou goriva u rezervoaru. U ovom izveštaju prikazane su one promene gde je nivo goriva padao, pa je razlika između dva trenutka bila negativna. Prikaz se razlikuje u zavisnosti od senzora za prikupljanje podataka o gorivu koji je instaliran u vozilu. Konkretan primer prikaza nivoa goriva na slici ispod je nivo goriva u procentima. U tabeli je jasno prikazano očitavanje nivoa u procentima, u datom vremenskom trenutku sa obračunatom razlikom između dva trenutka. Osim toga imamo i podatak sa koordinatama lokacije na kojoj je promena zabeležena, koja je klikabilna i upućuje na prikaz lokacije u okviru Google maps servisa.
41 Nagli pad nivoa goriva
2023-11-22 07-39.31, BG 1193-DT.Poslednja vrednost = . 2023-11-22 07-39.31, Razlika = . 2023-11-22 07-39.31, Trenutna vrednost = 58 %. 2023-11-22 07-39.31, Polozaj = 44.66413520.91956. 2023-11-23 13-43-08, BG 1193-DT.Poslednja vrednost = 98 %. 2023-11-23 13-43-08, Razlika = 20 %. 2023-11-23 13-43-08, Trenutna vrednost = 78 %. 2023-11-23 13-43-08, Polozaj = 45.827283, 20.459497. 2023-11-23 18-1426, BG 1193-DT.Poslednja vrednost = 72 %. 2023-11-23 18-1426, Razlika = 23 %. 2023-11-23 18-1426, Trenutna vrednost = 49 %. 2023-11-23 18-1426, Polozaj = 44.6642820 922755. 2023-11-25 12-45-45, BG 1193-DT.Poslednja vrednost = . 2023-11-25 12-45-45, Razlika = . 2023-11-25 12-45-45, Trenutna vrednost = 30 %. 2023-11-25 12-45-45, Polozaj = 44- 64847, 20-.912672
Mobile Solutions
42 Temperatura
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo grafički prikaz osnovnih informacija o temperaturi motora u vozilu, pojedinačno za svako vozilo, za definisani vremenski interval. Grafički prikaz se razlikuje u zavisnosti od senzora za prikupljanje podataka o temperaturi koji je instaliran u vozilu. Na grafikonu je jasno prikazano očitavanje temperature u stepenima Celzijusa, u datom vremenskom trenutku. Grafikon možemo zumirati i dobiti detaljine informacije prevlačenjem pokazivača miša po grafikonu, koje se očitavaju u gornjem desnom uglu.
www.mobilesolutions.rs
77
Mobile Solutions
43 Temperature with summary
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo grafički prikaz osnovnih informacija o temperaturi motora u vozilu, pojedinačno za svako vozilo, za definisani vremenski interval. Grafički prikaz se razlikuje u zavisnosti od senzora za prikupljanje podataka o temperaturi koji je instaliran u vozilu. Na grafikonu je jasno prikazano očitavanje temperature u stepenima Celzijusa, u datom vremenskom trenutku. Grafikon možemo zumirati i dobiti detaljine informacije prevlačenjem pokazivača miša po grafikonu, koje se očitavaju u gornjem desnom uglu. Osim toga sa desne strane imamo sumarni prikaz podataka o odabranom vremenskom intervalu, maksimalno dostignutoj temperaturi i minimalno dostignutoj temperaturi.
www.mobilesolutions.rs
78
Mobile Solutions
44 Green driving RAG
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti gornji prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo tabelarni prikaz podataka o stilu vožnje , po vozaču, pojedinačno za svako vozilo. Podaci o stilu vožnje se pre svega odnose na:
● Pređenju kilometražu ,
● Trajanje prekoračenja brzine,
● Oštro ubrzanje,
● Oštro kočenje.
Ispod tabelarnog prikaza podataka sledi legenda kojom se definišu boje kojima se ukazuje na stil vožnje, tj stepen prekoračenja definisanih pragova. Zatim sledi i detaljno pojašnjene načina računanja parametara koji definišu stil vožnje.
www.mobilesolutions.rs
79
Mobile Solutions
www.mobilesolutions.rs
80
Mobile Solutions
45 Green driving RAG 2
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti gornji prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo tabelarni prikaz podataka o stilu vožnje , po vozaču, pojedinačno za svako vozilo. Podaci o stilu vožnje se pre svega odnose na:
● Pređenju kilometražu,
● Trajanje prekoračenja brzine,
● Oštro ubrzanje,
● Oštro kočenje,
● Jako kočenje,
● Broj oštrih okreta.
Ispod tabelarnog prikaza podataka sledi legenda kojom se definišu boje kojima se ukazuje na stil vožnje, tj stepen prekoračenja definisanih pragova. Zatim sledi i detaljno pojašnjene načina računanja parametara koji definišu stil vožnje.
www.mobilesolutions.rs
81
Mobile Solutions
IZMEqU 215
MANJE OD 2
, 1 = Prevožena udaljenost. OD, 1 = Trajanje prekoracenja brzine. AC, 1 = Brojanje oštrog ubrzanja. AS = AC / D 100, 1 = Rezultat oštrog ubrzanja. BC, 1 = Brojanje oštrog kocenja. BS = BC / D 100, 1 = Rezultat jakog kocenja. TC, 1 = Oštar broj okreta. 100, 1 = Oštar rezultat. OS = OD / 10 /D * 100, 1 = Prekoracenje brzine rezultat. R=oS + AS + BS + TS, 1 = 
www.mobilesolutions.rs
82
Mobile Solutions
46 Green driving RAG/Sigurnosni pojas
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti gornji prag za prekoračenje brzine.
Nakon generisanja izveštaja dobićemo tabelarni prikaz podataka o stilu vožnje , po vozaču, pojedinačno za svako vozilo. Podaci o stilu vožnje se pre svega odnose na:
● Pređenju kilometražu ,
● Trajanje prekoračenja brzine,
● Oštro ubrzanje,
● Oštro kočenje,
● Jako kočenje
● Informacija o sigurnosnom pojasu
Ispod tabelarnog prikaza podataka sledi legenda kojom se definišu boje kojima se ukazuje na stil vožnje, tj stepen prekoračenja definisanih pragova. Zatim sledi i detaljno pojašnjene načina računanja parametara koji definišu stil vožnje.
www.mobilesolutions.rs
83
Mobile Solutions
www.mobilesolutions.rs
84
Mobile Solutions
47 RAG/Geofences
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti gornji prag za prekoračenje brzine. U polju Geozone potrebno je iz padajućeg menija odabrati unapred definisane prostorne geozone na koje će se podaci izveštaja odnositi.
Nakon generisanja izveštaja dobićemo tabelarni prikaz podataka o stilu vožnje , po vozaču, zbirno za sva vozila. Podaci o stilu vožnje se pre svega odnose na:
● Naziv geozone koje su posećenje u toku vožnje,
● Pređenju kilometražu,
● Prekoračenja brzine,
● Oštro ubrzanje,
● Broj oštrih okreta
Ispod tabelarnog prikaza podataka sledi i detaljno pojašnjene načina računanja parametara koji definišu stil vožnje.
www.mobilesolutions.rs
85
Mobile Solutions
BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = Test vozac 3 (2C000001763C6C01). BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = MapSoft IKEA. BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = 86. BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = 2177.36. BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = . BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = . BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = 16. BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = 33. BG 1705- UZ, Tip izveštaja: RAG | Geofences
Mobile Solutions
2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = . BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = 236. BG 1705- UZ, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = . , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = . , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Prevožena udaljenost. , Tip izveštaja: RAG |
Mobile Solutions
Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Prevožena udaljenost. , Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Prevožena udaljenost. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = OD. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01
Mobile Solutions
00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Brojac prekoracenja brzine. OD, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Brojac
Mobile Solutions
prekoracenja brzine. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = AC. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG |
Mobile Solutions
Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Brojanje ubrzanja oštrog. AC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Brojanje ubrzanja oštrog. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = AS = AC /D 100. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip
Mobile Solutions
izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Rezultat oštrog ubrzanja. AS = AC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Rezultat oštrog ubrzanja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = BC. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00
Mobile Solutions
2023-12-01 00.00.00 (UTC +1).Geozone = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00
Mobile Solutions
2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Brojanje oštrog kocenja. BC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Brojanje oštrog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = BS BC /D 100. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01
Mobile Solutions
00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Rezultat jakog kocenja. BS BC /D 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Rezultat jakog kocenja. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = TC. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00
Mobile Solutions
2023-12-01 00.00.00 (UTC +1).Rastojanje = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Oštar broj okreta. TC, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Oštar broj okreta. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00
Mobile Solutions
2023-12-01 00.00.00 (UTC +1).Vozac = TS = TC /D * 100. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences
Mobile Solutions
2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Oštar rezultat. TS = TC /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Oštar rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Vozac = OS = OD /D * 100. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = Prekoracenje brzine -
Mobile Solutions
rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = Prekoracenje brzine - rezultat. OS = OD /D * 100, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = Prekoracenje brzine - rezultat. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01
Mobile Solutions
00.00.00 (UTC +1).Vozac = R = 100 -AS - BS - TS - OS. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Geozone = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Driving score = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rastojanje = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojac prekoracenja brzine = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Prekoracenje brzine rezultat = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje oštrog ubrzanja = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Brojanje Rezultat oštrog oštrog ubrzanja(/1OOkms) kocenja = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences
Mobile Solutions
2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Rezultat jakog kocenja(/1OOkms) = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar broj okreta = score Driving. R = 100 -AS - BS - TS - OS, Tip izveštaja: RAG | Geofences 2023-11-01 00.00.00 2023-12-01 00.00.00 (UTC +1).Oštar rezultat(/1OOkms) = score Driving
www.mobilesolutions.rs
86
Mobile Solutions
48 Istorija objekta (vozila)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Ovaj izveštaj pruža najdetaljniju statistiku o svakoj pristigloj poruci sa svakog uređaja.
Između ostlaih u statistike spadaju: Vozilo, geografska širina i dužina, Brzina, Indikator da li je vozilo upaljeno, Total mileage, privatna i poslovnja vožnja, napajanje, temperatura motora, broj obrtaja, nivo goriva, senzor pokreta, broj sati efektivnog rada motora itd.
Najbolje je analizirati ga izvozom u excel.
48 Istorija objekta (vozila)
,  = . ,  = 209303766. , 68212 = . 2023 12 15075251,  = . 2023 12 15075251,  = 6529393. 2023 12 15075251, 68212 = 68212. ,  = . ,  = . , 68212 = 68212. ,  = . ,  = 6526626. , 68212 = 68212. 2023 12 15075251,  = . 2023 12 15075251,  = 6526616. 2023 12 15075251, 68212 = (8212. ,  = 2023-12-15074922. ,  = 6526616. , 68212 = . 2023 12 15075252,  = . 2023 12 15075252,  = 6526626. 2023 12 15075252, 68212 = . 2025-1215075252,  = . 2025-1215075252,  = 6526616. 2025-1215075252, 68212 = . ,  = . ,  = 6526616 209310316. , 68212 = . 2023-1215075252,  = 2023-12-15075126. 2023-1215075252,  = 6525616. 2023-1215075252, 68212 = . 2023-1215075252,  = . 2023-1215075252,  = . 2023-1215075252, 68212 = . 2023-12150755 56,  = . 2023-12150755 56,  = . 2023-12150755 56, 68212 = . 2023-12-15075556,  = . 2023-12-15075556,  = . 2023-12-15075556, 68212 = . 2023-12-15075556,  = . 2023-12-15075556,  = 6518665. 2023-12-15075556, 68212 = . 2023-12-150755 56,  = . 2023-12-150755 56,
48 Istorija objekta (vozila)
= 6517616. 2023-12-150755 56, 68212 = . ,  = . ,  = 265751. , 68212 = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57, 68212 = . ,  = . ,  = 6567516. , 68212 = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57, 68212 = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57,  = . 2023-12-1507 55 57, 68212 = . ,  = . ,  = . , 68212 = 68212. ,  = . ,  = . , 68212 = 68212
www.mobilesolutions.rs
87
Mobile Solutions
49 Odometar
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz očitavanja sa odometra na početku i kraju odabranog vremenskog intervala, za sva vozila zbirno, u formi koja je prikazana na slici ispod.
, 1 = Pocetak. , 2 = Kraj. , 3 = Rastojanje. BG 1193-DT, 1 = 294725. BG 1193-DT, 2 = 294834. BG 1193-DT, 3 = 109. BG 1705-UZ, 1 = 254346. BG 1705-UZ, 2 = 254765. BG 1705-UZ, 3 = 419
www.mobilesolutions.rs
88
Mobile Solutions
50 Odometer daily
Izveštaj Odometar daily pripada grupi Osnovnih izveštaja. Za potrebe generisanja izveštaja potrebno je definisati pojedine parametre.
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz očitavanja sa odometra na početku i kraju odabranog vremenskog intervala, odvojeno po danima, zasebno za svako vozilo, u formi koja je prikazana na slici ispod.
www.mobilesolutions.rs
89
Mobile Solutions
Datum, BG 1193-DT = Pocetak. Datum,  = Kraj. Datum,  = Rastojanje. 2023-11-06, BG 1193-DT = 294725. 2023-11-06,  = 294781. 2023-11-06,  = 56. 2023-11-07, BG 1193-DT = 294781. 2023-11-07,  = 294781. 2023-11-07,  = . 2023-11-08, BG 1193-DT = 294781. 2023-11-08,  = 294829. 2023-11-08,  = 48. 2023-11-09, BG 1193-DT = 294829. 2023-11-09,  = 294829. 2023-11-09,  = . 2023-11-10, BG 1193-DT = 294829. 2023-11-10,  = 294834. 2023-11-10,  = . 2023-11-11, BG 1193-DT = 294834. 2023-11-11,  = 294834. 2023-11-11,  = . 2023-11-12, BG 1193-DT = 294834. 2023-11-12,  = 294834. 2023-11-12,  = . , BG 1193-DT = . ,  = Ukupno. ,  = 109
Mobile Solutions
Datum, BG 1705-UZ = Pocetak. Datum,  = Kraj. Datum, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = Rastojanje. 2023-11-06, BG 1705-UZ = 254346. 2023-11-06,  = 254357. 2023-11-06, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = . 2023-11-07, BG 1705-UZ = 254357. 2023-11-07,  = 254499. 2023-11-07, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = 142. 2023-11-08, BG 1705-UZ = 254499. 2023-11-08,  = 254677. 2023-11-08, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = 178. 2023-11-09, BG 1705-UZ = 254677. 2023-11-09,  = 254765. 2023-11-09, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = 88. 2023-11-10, BG 1705-UZ = 254765. 2023-11-10,  = 254765. 2023-11-10, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = . 2023-11-11, BG 1705-UZ = 254765. 2023-11-11,  = 254765. 2023-11-11, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = . 2023-11-12, BG 1705-UZ = 254765. 2023-11-12,
Mobile Solutions
= 254765. 2023-11-12, 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = . , BG 1705-UZ = . ,  = Ukupno. , 2023-11-06 00.00.00 2023-11-13 00.00.00 (UTC +1). = 419
www.mobilesolutions.rs
90
Mobile Solutions
51 Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz očitavanja radnih časova motora na početku i na kraju odabranog vremenskog intervala, odvojeno po danima, zbirno za sva vozila, u formi koja je prikazana na slici ispod.
51 Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno
Tip, 1 = Tip. Tip, 2 = Tip. Tip, 3 = Tip. Tip, 4 = . Voziloz, 1 = Datumn. Voziloz, 2 = Od (h). Voziloz, 3 = Do (h). Voziloz, 4 = Razlika (h). BG 1193-DT, 1 = 2023-11-06. BG 1193-DT, 2 = . BG 1193-DT, 3 = 1314.86. BG 1193-DT, 4 = . BG 1193-DT, 1 = 2023-11-07. BG 1193-DT, 2 = 1314.86. BG 1193-DT, 3 = 1314.86. BG 1193-DT, 4 = . B6 1193-DT, 1 = 2023-11-08. B6 1193-DT, 2 = 1314-86. B6 1193-DT, 3 = 1316.23. B6 1193-DT, 4 = 1-37. BG 1193-DT, 1 = 2023-11-09. BG 1193-DT, 2 = 1316 23. BG 1193-DT, 3 = 1316.23. BG 1193-DT, 4 = . BG 1193-DT, 1 = 2023-11-10. BG 1193-DT, 2 = 1316.23. BG 1193-DT, 3 = 1316.55. BG 1193-DT, 4 = 0-32. BG 1193-DT, 1 = 2023-11-11. BG 1193-DT, 2 = 1316-55. BG 1193-DT, 3 = 1316.55. BG 1193-DT, 4 = . BG 1193-DT, 1 = 2023-11-12. BG 1193-DT, 2 = 1316 55. BG 1193-DT, 3 = 1316.55. BG 1193-DT, 4 = . BG 1705-UZ, 1 = 2023-11-06. BG 1705-UZ, 2 = 1749.95. BG
51 Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno
1705-UZ, 3 = 1750.38. BG 1705-UZ, 4 = 0.43. BG 1705-UZ, 1 = 2023-11-07. BG 1705-UZ, 2 = 1750-38. BG 1705-UZ, 3 = 1753.44. BG 1705-UZ, 4 = 3.06. BG 1705-UZ, 1 = 2023-11-08. BG 1705-UZ, 2 = 1753 44. BG 1705-UZ, 3 = 1756.45. BG 1705-UZ, 4 = . BG 1705 UZ, 1 = 2023-11-09. BG 1705 UZ, 2 = 1756.45. BG 1705 UZ, 3 = 1758.25. BG 1705 UZ, 4 = 1.8. , 1 = 2023-11-10. , 2 = 1758-25. , 3 = 1758.25. , 4 = . BG 1705-UZ, 1 = 2023-11-11. BG 1705-UZ, 2 = 1758 25. BG 1705-UZ, 3 = 1758.25. BG 1705-UZ, 4 = . BG 1705 UZ, 1 = 2023-11-12. BG 1705 UZ, 2 = 1758.25. BG 1705 UZ, 3 = 1758.25. BG 1705 UZ, 4 = . Ukupno (2), 1 = . Ukupno (2), 2 = . Ukupno (2), 3 = . Ukupno (2), 4 = 10.99
www.mobilesolutions.rs
91
Mobile Solutions
52 Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno Grafikon
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja u gornjem tabelarnom prikazu predstavljeni su podaci o efektivnom radu motora. Imamo podatak o startovanju i gašenju motora, trajanju rada motora, trajanju efektivnog rada motora, rastojanju koje je vozilo prešlo u toku ovog perioda i trajanju vožnje odnosno dužini vremenskog intervala u kom je vozilo bilo u pomeranju. Ispod tabelarnog prikaza, imamo prilagođeni prikaz u vidu grafikona na kom je detaljno prikazano u kom satu (od 0 do 23) i koliko je bilo minuta efektivnog rada. Svaki datum, tj. dan podeljen je na 24 sata (od 0 do 23) a svaki sat na po četiri dela od 15 minuta. Na taj način je stubićima grafikona simbolično prikazan rad motora u svakoj četvrtini sata, a potom brojem iznad grafičkog prikaza je predstavljen ukupan broj minuta efektivnog rada u tom satu.
52 Putevi Srbije - 3 (Efektivni rad (sati motora)) Svakodnevno Grafikon
Podaci su struktuirani po danima, pojedinačno za svako vozilo, u formi koja je prikazana na slici ispod.
www.mobilesolutions.rs
92
Mobile Solutions
www.mobilesolutions.rs
93
Mobile Solutions
53 Dnevni izveštaj o kretanju
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju vozila, zasebno za svako vozilo, po danima, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Početku i završetku putovanja,
● Vremenu putovanja,
● Predjenoj razdaljini
● Ukupnom trajanju pomeranja
www.mobilesolutions.rs
94
Mobile Solutions
54 Uklj. / isključ. Kontakta
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. U polju Isključeno paljenje iz padajućeg menija biramo vreme trajanja datog kontakta na vozilu.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija kretanju vozila, pojedinačno za svako vozilo, po danima, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Kontaktu , tj. segmentima kada je vozilo upaljeno ili ugašeno,
● Brzini vozila,
● Dužini pređenog puta,
● Efektivnom radu motora,
● Vremenskom periodu nakon kog se vozilo zaustavilo,
● Vozaču koji je upravljao vozilom,
● Koordinatama lokacija na kojima su se događaji paljenja i gašenja dešavali, koje su klikabilne i upućuju na prikaz lokacije u okviru Google maps servisa.
www.mobilesolutions.rs
95
Mobile Solutions
2023-11-13, Vreme dogadaja = . 2023-11-13, Brzina = . 2023-11-13, Duzina puta = . 2023-11-13, Efektivni rad (rad motora pod opterecenjem) = . 2023-11-13, Zaustavio se Za = . 2023-11-13, 2023-11-17 23,45.00 (UTC +1)..Vozac = . 2023-11-13, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 00-07-44. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 23h S2min 165. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.641345,20.938692. 2023-11-14, Vreme dogadaja = . 2023-11-14, Brzina = . 2023-11-14, Duzina puta = . 2023-11-14, Efektivni rad (rad motora pod opterecenjem) = . 2023-11-14, Zaustavio se Za = . 2023-11-14, 2023-11-17 23,45.00 (UTC +1)..Vozac = . 2023-11-14, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 00-01.32. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 24h Os. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off,
Mobile Solutions
2023-11-17 23,45.00 (UTC +1)..Lokacija = 44 641345 20.938692. 2023-11-15, Vreme dogadaja = . 2023-11-15, Brzina = . 2023-11-15, Duzina puta = . 2023-11-15, Efektivni rad (rad motora pod opterecenjem) = . 2023-11-15, Zaustavio se Za = . 2023-11-15, 2023-11-17 23,45.00 (UTC +1)..Vozac = . 2023-11-15, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 00-06.39. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 24h Os. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.641345,20.938692. 2023-11-16, Vreme dogadaja = . 2023-11-16, Brzina = . 2023-11-16, Duzina puta = . 2023-11-16, Efektivni rad (rad motora pod opterecenjem) = . 2023-11-16, Zaustavio se Za = . 2023-11-16, 2023-11-17 23,45.00 (UTC +1)..Vozac = . 2023-11-16, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 00-09-13. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 24h Os.
Mobile Solutions
Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.64134520 938692. 2023-11-17, Vreme dogadaja = . 2023-11-17, Brzina = . 2023-11-17, Duzina puta = . 2023-11-17, Efektivni rad (rad motora pod opterecenjem) = . 2023-11-17, Zaustavio se Za = . 2023-11-17, 2023-11-17 23,45.00 (UTC +1)..Vozac = . 2023-11-17, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 00-01-45. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = . Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.64134520 938692. On, Vreme dogadaja = 07-29-50. On, Brzina = . On, Duzina puta = 0.01 km. On, Efektivni rad (rad motora pod opterecenjem) = Imin Os. On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000001763C6C01). On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44 64137, 20.938867. Off, Vreme dogadaja = 07-30-50. Off, Brzina = . Off, Duzina puta = . Off, Efektivni
Mobile Solutions
rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = Zmin 335. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.64138220 938862. On, Vreme dogadaja = 07-38-23. On, Brzina = 22 knh. On, Duzina puta = . On, Efektivni rad (rad motora pod opterecenjem) = Zmin 225. On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000o01763C6C01). On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . Off, Vreme dogadaja = 07-45-45. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = Bmin 18s. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.66269 20.930048. On, Vreme dogadaja = . On, Brzina = 69 knh. On, Duzina puta = 57.55 km. On, Efektivni rad (rad motora pod opterecenjem) = . On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = . On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 66267 20-929982. Off, Vreme dogadaja = 08.48-24. Off, Brzina = . Off, Duzina puta = . Off,
Mobile Solutions
Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = . Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.785682 20.48053. On, Vreme dogadaja = . On, Brzina = 16 knh. On, Duzina puta = 426 km. On, Efektivni rad (rad motora pod opterecenjem) = . On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000001763C6C01). On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 785395 20.480668. Off, Vreme dogadaja = 18.49-20. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = Zmin 535. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.814158,20.483693. On, Vreme dogadaja = 18.57.13. On, Brzina = 15 knh. On, Duzina puta = 2.94 km. On, Efektivni rad (rad motora pod opterecenjem) = . On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000001763C6C01). On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44 81149220.48699. Off,
Mobile Solutions
Vreme dogadaja = 19-06-07. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = Amin 345. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.804127, 20.499062. On, Vreme dogadaja = . On, Brzina = 12 kmh. On, Duzina puta = . On, Efektivni rad (rad motora pod opterecenjem) = 13min 14s. On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000001763C6C01). On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44804162 20.498852. Off, Vreme dogadaja = 19-23-55. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 2min 1s. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44 788722 20.4993. , Vreme dogadaja = . , Brzina = 80 knh. , Duzina puta = 58.9 km. , Efektivni rad (rad motora pod opterecenjem) = AAmin 29s. , Zaustavio se Za = . , 2023-11-17 23,45.00 (UTC +1)..Vozac = Test vozac 3 (2C000o01763C6C01). , 2023-11-17
Mobile Solutions
23,45.00 (UTC +1)..Lokacija = 44 78383220 501152. Off, Vreme dogadaja = 20-10-25. Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = 2min 9s. Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44-64203 20.914038. On, Vreme dogadaja = . On, Brzina = . On, Duzina puta = . On, Efektivni rad (rad motora pod opterecenjem) = . On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = . On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = . On Off, Vreme dogadaja = 20-17-00. On Off, Brzina = knh. On Off, Duzina puta = 0.36 km. On Off, Efektivni rad (rad motora pod opterecenjem) = . On Off, Zaustavio se Za = Amin 165. On Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . On Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 4642047 20 914107 44 643622,20.911017. , Vreme dogadaja = . , Brzina = . , Duzina puta = . , Efektivni rad (rad motora pod opterecenjem) = . , Zaustavio se Za = . , 2023-11-17 23,45.00 (UTC +1)..Vozac = . , 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44. Off, Vreme
Mobile Solutions
dogadaja = . Off, Brzina = . Off, Duzina puta = . Off, Efektivni rad (rad motora pod opterecenjem) = . Off, Zaustavio se Za = . Off, 2023-11-17 23,45.00 (UTC +1)..Vozac = . Off, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 44.643698,20-911065. On, Vreme dogadaja = 20.21.16. On, Brzina = knyh. On, Duzina puta = Km. On, Efektivni rad (rad motora pod opterecenjem) = 2s. On, Zaustavio se Za = . On, 2023-11-17 23,45.00 (UTC +1)..Vozac = . On, 2023-11-17 23,45.00 (UTC +1)..Lokacija = 643707 20.911062. , Vreme dogadaja = 20-21-18. , Brzina = . , Duzina puta = . , Efektivni rad (rad motora pod opterecenjem) = . , Zaustavio se Za = 3h 21min 34s. , 2023-11-17 23,45.00 (UTC +1)..Vozac = . , 2023-11-17 23,45.00 (UTC +1)..Lokacija = 
www.mobilesolutions.rs
96
55 Poslate komande
www.mobilesolutions.rs
97
Mobile Solutions
Mobile Solutions
56 Instalacija objekata
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
Izveštaj daje informacije o datumu kada je urađena ugradnja u odabranom vremenskom interval.
, 1 = 36. , 1 = 3 1722-Xi. , 1 = 36 201430. , 1 = 36 2624T. , 1 = 180. , 1 = Ks 182-VR. 2023-11514, 1 = Kg 314-KE
www.mobilesolutions.rs
98
57 Instalacija offline objekata
www.mobilesolutions.rs
99
Mobile Solutions
Mobile Solutions
58 Offline objekti
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
Izveštaj daje informacije o datumu kada je poslednji put vozilo bilo na mreži kao i lokaciju tog momenta.
www.mobilesolutions.rs
100
Mobile Solutions
59 Utovar/istovar
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
Izveštaj pruža informacije o razlikama u težini u kg.
www.mobilesolutions.rs
101
Mobile Solutions
60 Geofence stop count
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Takođe imamo opciju da izaberemo da budu grupne geoograde i mandatory stops, slika u nastavku je sa odabranim opcijama 'ne'.
Nakon generisanja izveštaja dobićemo podatke po vozila koliko puta je bio u kojoj geozoni.
www.mobilesolutions.rs
102
Mobile Solutions
61 Broj zaustavljanja geografske zone (smena)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Takođe imamo opciju da izaberemo da budu grupne geoograde i mandatory stops, slika u nastavku je sa odabranim opcijama 'ne'.
Specifično za ovaj izveštaj jeste da možemo da definišemo smene u kojima se posmatra prolazak kroz geozone.
Nakon generisanja izveštaja dobićemo podatke po smenama koliko su ukupno puta vozila bila u geozonama.
61 Broj zaustavljanja geografske zone (smena)
Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza, 1 = Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza. Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza, 2 = Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza. Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza, 3 = Geozone: E-75 kod Dusanovca; Geozona Milosa Kneza. Smena vremena, 1 = E-75 kod Dusanovca. Smena vremena, 2 = Geozona Kneza Milosa. Smena vremena, 3 = Ukupno. 00.00 1230, 1 = 16. 00.00 1230, 2 = . 00.00 1230, 3 = 20. Ukupno, 1 = 23. Ukupno, 2 = . Ukupno, 3 = 28
www.mobilesolutions.rs
103
Mobile Solutions
62 Putevi Srbije - 1 (rute)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija o kretanju svih vozila, po svakom vozilu zasebno, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Ruti kretanja,
● Pređenom putu,
● Mirovanju vozila,
● Brzini kretanja,
● Zaustavljanjima vozila,
● Gorivu,
● Efektivnim satima rada motora,
● Očitavanju sa odometra,
● Vozaču koji je upravljao vozilom.
Sa leve strane imamo i grafički prikaz predjene rute za odabrani vremenski interval.
www.mobilesolutions.rs
104
Tip izveštaja: Putevi Srbije (rute)
Vozilo?:
B6 1705-UZ
62 Putevi Srbije - 1 (rute)
www.mobilesolutions.rs
105
Mobile Solutions
Ruta kretanja (pocetak rute):
2023-11-06
Potrošnja goriva (GPS):
32 07 L
Ruta kretanja (kraj rute):
2023-11-09
Level (L)):
put
Predeni
(dužina rute):
Trajanje pomeranja:
Mirovanje sredstva za rad (trajanje Zaustavljanja):
Maksimalna brzina:
Prosecna brzina:
50 kmh
Brojanje prekoracenja brzine:
Broj Zaustavanja:
49
68
23-58-33
87h SOmin 20s
145 kmh
Cena
(L)):
Cena goriva (Fuel Level
(%)):
Cena goriva (Harsh
graph):
turing
Efektivni rad (sati
motora):
Efektivni rad (rad motora
pod opterecenjem):
Efektivni rad (motor u praznom hodu rad mestu):
Odometar:
Vozaci:
Test vozac 3
Potrošnja goriva (Fuel
Level
(%/)):
Potrosnja goriva (Harsh
graph):
turing
Cena goriva (GPS):
goriva (Fuel Level
00-00-21
Potrošnja goriva (Fuel
5932.78
9435
254765.31 km
2023-11-09 23.59.00 (UTC +1)
Mobile Solutions
63 Putevi Srbije - 2 (rute sumarno)
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Ograničenje brzine je takođe polje u koje je potrebno uneti prag za prekoračenje brzine. U polju koje se odnosi na zaustavljanje je moguće iz padajućeg menija odabrati vreme trajanja mirovanja vozila nakon kog se računa da se vozilo trajno zaustavilo.
Nakon generisanja izveštaja prvo dobijamo sumarni prikaz podataka za sva vozila u odabranom vremenskom periodu. Ispod ovog sumarnog prikaza, slede prikazi podataka za pojedinačno vozilo, za definisani vremenski interval u odgovarajućoj formi. Informacije koje dobijamo ovim izveštajima se odnose se na detalje o:
● Ruti kretanja,
● Pređenom putu,
● Mirovanju vozila,
● Brzini kretanja,
● Zaustavljanjima vozila
Sa leve strane imamo i grafički prikaz predjene rute za odabrani vremenski interval.
www.mobilesolutions.rs
106
2023-11-06 00.00.00 2023-11-09 23.59.00 (UTC +1)
Vozilo2:
BG 1705-UZ
www.mobilesolutions.rs
107
Ruta kretanja (pocetak rute):, 1 = 2023-11-06 00-00.21. Ruta kretanja (kraj rute):, 1 = 2023-11-09 23-58.33. Predeni put (dužina rute):, 1 = 417.02 km. Mirovanje sredstva za rad (trajanje zaustavljanja):, 1 = 87h SOmin 20s. Maksimalna brzina:, 1 = 145 knvh. Prosecna brzina:, 1 = 50 kmhh. Brojanje prekoracenja brzine:, 1 = 68. Broj zaustavanja:, 1 = 49
Mobile Solutions
2023-11-09 23.59.00 (UTC +1)
Mirovanje sredstva za rad (trajanje zaustavljanja):, 625.36 km = 274h 48min 12s. Maksimalna brzina:, 625.36 km = 145 knh. Prosecna brzina:, 625.36 km = 49 kmh. Brojanje prekoracenja brzine:, 625.36 km = 116. Broj zaustavanja:, 625.36 km = 75
64 Birla Prilagođeno
www.mobilesolutions.rs
108
Mobile Solutions
65 Automon Prilagođeno
www.mobilesolutions.rs
109
Mobile Solutions
66 Troškovi
www.mobilesolutions.rs
110
Mobile Solutions
Mobile Solutions
67 POI - Trajanje zaustavljanja
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Takodje je potrebno da se definišu parametri tolerancije razdaljine od POI, kao i minimalno trajanje zaustavljanja. Naravno potrebno je i izabrati za koje POI pokrećemo izveštaj.
Statistike koje dobijamo uz ovaj izveštaj jesu: trajanje zaustavljanja, informaciju koliko je blizu izabrani POI i link tačne lokacije.
67 POI - Trajanje zaustavljanja
2023-11-01 08-68-C0, Kraj = 2023-11-01 17-07-15. 2023-11-01 08-68-C0, Trajanje = . 2023-11-01 08-68-C0, Efektivni rad (motor praznom hodu rad mestu) = Os. 2023-11-01 08-68-C0, Blizu = MMapSof. 2023-11-01 08-68-C0, Polozaj zaustavljanja = . 2023-11-02 08-48-02, Kraj = 2023-11-02 10-27.58. 2023-11-02 08-48-02, Trajanje = . 2023-11-02 08-48-02, Efektivni rad (motor praznom hodu rad mestu) = Os. 2023-11-02 08-48-02, Blizu = MMapsof. 2023-11-02 08-48-02, Polozaj zaustavljanja = 4478437, 20.481837. , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = 0.03m Mapsof sedis e. , Polozaj zaustavljanja = 20 480622. , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = MapSof. , Polozaj zaustavljanja = . 2023-11-03 13-27-48, Kraj = . 2023-11-03 13-27-48, Trajanje = . 2023-11-03 13-27-48, Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-03 13-27-48, Blizu = MapSof. 2023-11-03 13-27-48, Polozaj zaustavljanja = .
67 POI - Trajanje zaustavljanja
2023-11-03, Kraj = . 2023-11-03, Trajanje = . 2023-11-03, Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-03, Blizu = MMapSof sediste. 2023-11-03, Polozaj zaustavljanja = . 2023-11-00 08-38-28, Kraj = 2023-11-00 15-43-36. 2023-11-00 08-38-28, Trajanje = . 2023-11-00 08-38-28, Efektivni rad (motor praznom hodu rad mestu) = Os. 2023-11-00 08-38-28, Blizu = MapSof. 2023-11-00 08-38-28, Polozaj zaustavljanja = . , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = Mapsof. , Polozaj zaustavljanja = . , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = Mapsof. , Polozaj zaustavljanja = . , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = . , Polozaj zaustavljanja = 44781485. , Kraj = 2023-11-10 15-40-14. , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = . , Polozaj zaustavljanja = . , Kraj = 2023-11-13 12-08-34. , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = MapSof.
67 POI - Trajanje zaustavljanja
, Polozaj zaustavljanja = . 2023-11-13 10-01-60, Kraj = 2023-11-16 10-08-17. 2023-11-13 10-01-60, Trajanje = . 2023-11-13 10-01-60, Efektivni rad (motor praznom hodu rad mestu) = Os. 2023-11-13 10-01-60, Blizu = MapSoft. 2023-11-13 10-01-60, Polozaj zaustavljanja = . , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = MapSof. , Polozaj zaustavljanja = . , Kraj = . , Trajanje = 1min 625. , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = MapSof sediste. , Polozaj zaustavljanja = 44.785137 20481008. , Kraj = . , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = MapSof sediste. , Polozaj zaustavljanja = . , Kraj = . , Trajanje = 8h 475. , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = MapSof sediste. , Polozaj zaustavljanja = . , Kraj = 2023-11-20 08-40.50. , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = Os. , Blizu = 0.05m Mapsof. , Polozaj zaustavljanja = . 2023-11-20 15-02-50, Kraj = . 2023-11-20 15-02-50, Trajanje = . 2023-11-20 15-02-50,
67 POI - Trajanje zaustavljanja
Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-20 15-02-50, Blizu = MapSof. 2023-11-20 15-02-50, Polozaj zaustavljanja = . , Kraj = 2023-11-22 16-08.52. , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = MapSof. , Polozaj zaustavljanja = 44784457 20481887. , Kraj = 2023-11-22 17-04-05. , Trajanje = . , Efektivni rad (motor praznom hodu rad mestu) = . , Blizu = sediste. , Polozaj zaustavljanja = . 2023-11-22 10-10-44 2023-11-24 08-28-00, Kraj = . 2023-11-22 10-10-44 2023-11-24 08-28-00, Trajanje = . 2023-11-22 10-10-44 2023-11-24 08-28-00, Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-22 10-10-44 2023-11-24 08-28-00, Blizu = Mapsof. 2023-11-22 10-10-44 2023-11-24 08-28-00, Polozaj zaustavljanja = 44 78501720480473 44.785278 20.481133. 2023-11-25 13-24-57, Kraj = 2023-11-20 11-52 28. 2023-11-25 13-24-57, Trajanje = . 2023-11-25 13-24-57, Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-25 13-24-57, Blizu = Mapsof sediste. 2023-11-25
67 POI - Trajanje zaustavljanja
13-24-57, Polozaj zaustavljanja = . 2023-11-30 08-54-23, Kraj = 2023-11-20 08-58.22. 2023-11-30 08-54-23, Trajanje = . 2023-11-30 08-54-23, Efektivni rad (motor praznom hodu rad mestu) = . 2023-11-30 08-54-23, Blizu = Mapsof. 2023-11-30 08-54-23, Polozaj zaustavljanja = . 2023-11-30 08-60-24, Kraj = . 2023-11-30 08-60-24, Trajanje = . 2023-11-30 08-60-24, Efektivni rad (motor praznom hodu rad mestu) = Os. 2023-11-30 08-60-24, Blizu = MMapSof. 2023-11-30 08-60-24, Polozaj zaustavljanja = 44 785127 20.481153
www.mobilesolutions.rs
111
Mobile Solutions
68 POI - trajanje praznog hoda
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj. Takodje je potrebno da se definišu parametri tolerancije razdaljine od POI, kao i minimalno trajanje zaustavljanja. Naravno potrebno je i izabrati za koje POI pokrećemo izveštaj.
Osnovna informacija koja se dobija jeste trajanje praznog hoda po POI.
68 POI - trajanje praznog hoda
Pocetak,  = Kraj. Pocetak,  = Trajanje. Pocetak,  = Efektivni rad (motor u praznom hodu rad mestu). Pocetak,  = Blizu. Pocetak,  = Položaj zaustavljanja. ,  = 2023-11-02 00-21-23. ,  = 145. ,  = . ,  = MapSoft. ,  = . ,  = 2023-11-02 10-22-03. ,  = . ,  = 285. ,  = Mapsoft. ,  = 44.78533320.470823. ,  = . ,  = Imin 385. ,  = 0s. ,  = 0.18 km. ,  = 44.78447820.481853. 2023-11-02 14-28-28,  = 2023-11-02 14-24-21. 2023-11-02 14-28-28,  = 635. 2023-11-02 14-28-28,  = 125. 2023-11-02 14-28-28,  = MapSoft - sed ste. 2023-11-02 14-28-28,  = . ,  = . ,  = . ,  = . ,  = 0.08 km MapSoft sediste. ,  = 44.78521320.481083. 2023-11-07 08-57-24,  = . 2023-11-07 08-57-24,  = . 2023-11-07 08-57-24,  = . 2023-11-07 08-57-24,  = 0.07 km Mapsort. 2023-11-07 08-57-24,  = 44.785307 20.481043. 2023-11-07 10-02-12,  = 2023-11-07 16-04-40. 2023-11-07 10-02-12,  = Zmin 285. 2023-11-07 10-02-12,  = . 2023-11-07 10-02-12,  = 0.28 km Mapsoft sed ste. 2023-11-07 10-02-12,  = . 2023-11-07 10-00-24,
68 POI - trajanje praznog hoda
= 2023-11-07 16.23-61. 2023-11-07 10-00-24,  = Z4min 275. 2023-11-07 10-00-24,  = 45. 2023-11-07 10-00-24,  = 0.07 km MapSont. 2023-11-07 10-00-24,  = . 2023-11-08 08-50-10,  = 2023-11-08 12-25-20. 2023-11-08 08-50-10,  = . 2023-11-08 08-50-10,  = Os. 2023-11-08 08-50-10,  = 0.07 km MapSoft sediste. 2023-11-08 08-50-10,  = 44-7853, 20.48111. ,  = 2023-11-08 18.35-11. ,  = . ,  = Os. ,  = 0.03 km sediste. ,  = . 2023-11-17 08-48-24,  = . 2023-11-17 08-48-24,  = . 2023-11-17 08-48-24,  = . 2023-11-17 08-48-24,  = MapSoft sed ste. 2023-11-17 08-48-24,  = 78588220.48053
www.mobilesolutions.rs
112
Mobile Solutions
68 POI - trajanje praznog hoda
Loading Istovar,  = Vreme. Loading Istovar, EG 1103-DT..Accelerator Pedal Position = . Loading Istovar,  = Poslednja vrednost Razlika. Loading Istovar,  = Trenutna vrednost. Loading Istovar,  = Položaj. Loading,  = . Loading, EG 1103-DT..Accelerator Pedal Position = 8 kg. Loading,  = 20 kg. Loading,  = . Loading,  = 44.783734020.4105233. ,  = . , EG 1103-DT..Accelerator Pedal Position = 20 kg. ,  = 14 kg. ,  = 0 kg. ,  = 44.745621620.254025. ,  = . , EG 1103-DT..Accelerator Pedal Position = . ,  = 8 kg. ,  = 13 kg. ,  = . Isovar,  = 2022-12-06 11.38.06. Isovar, EG 1103-DT..Accelerator Pedal Position = 16 Kg. Isovar,  = 6 kg. Isovar,  = 10 kg. Isovar,  = 44.800473220.4500533. Isovar,  = . Isovar, EG 1103-DT..Accelerator Pedal Position = 28 kg. Isovar,  = 14 kg. Isovar,  = 14 kg. Isovar,  = 44.8113283, 20.441485. ,  = 2022-12-06 14.10-40. , EG 1103-DT..Accelerator Pedal Position = 28 Kg. ,  = . ,  = . ,  = . Loading,  = 2022-12-08 00.5758. Loading, EG 1103-DT..Accelerator Pedal Position = 6 kg. Loading,  = 18 kg. Loading,  = 24 kg. Loading,  = . ,  = 2023-12-08 10.14-42. , EG 1103-DT..Accelerator Pedal Position = 22 kg. ,  = 10 kg. ,  = . ,  = . Isovar,  = 2022-12-08 10.28.651. Isovar, EG 1103-DT..Accelerator Pedal Position = . Isovar,  = . Isovar,  = 12 kg. Isovar,
68 POI - trajanje praznog hoda
= 44.7840116,20.4108083. Isrovar,  = . Isrovar, EG 1103-DT..Accelerator Pedal Position = . Isrovar,  = 24 kg. Isrovar,  = . Isrovar,  = . Loading,  = 2023-12-08 10.42-40. Loading, EG 1103-DT..Accelerator Pedal Position = . Loading,  = 10 kg. Loading,  = . Loading,  = . ,  = . , EG 1103-DT..Accelerator Pedal Position = 54 Kg 28 kg. ,  = 12 kg. ,  = 16 kg. ,  = . Istovar,  = 2022-12-08 11.27.26. Istovar, EG 1103-DT..Accelerator Pedal Position = 18 kg. Istovar,  = 5 kg. Istovar,  = . Istovar,  = . ,  = 2022-12-08 11.35.53. , EG 1103-DT..Accelerator Pedal Position = 24 Kg. ,  = . ,  = 13 kg. ,  = . Istovar,  = . Istovar, EG 1103-DT..Accelerator Pedal Position = . Istovar,  = 22 kg. Istovar,  = 2kg. Istovar,  = . Loading,  = . Loading, EG 1103-DT..Accelerator Pedal Position = 4 kg. Loading,  = 20 kg. Loading,  = 24 kg. Loading,  = . Loading,  = . Loading, EG 1103-DT..Accelerator Pedal Position = 2 kg. Loading,  = 3 kg. Loading,  = 5 kg. Loading,  = . Loading,  = 2022-12-0812.41-27. Loading, EG 1103-DT..Accelerator Pedal Position = . Loading,  = 2kg. Loading,  = . Loading,  = . Loading,  = 2022-12-08 12.33-20. Loading, EG 1103-DT..Accelerator Pedal Position = kg. Loading,  = 5 kg. Loading,  = 0 kg. Loading,  = . Loading,  = . Loading, EG 1103-DT..Accelerator Pedal Position = 8 kg. Loading,  = 12 kg. Loading,  = 20 kg. Loading,  = . Loading,
68 POI - trajanje praznog hoda
= 2022-12-08 12.47-10. Loading, EG 1103-DT..Accelerator Pedal Position = . Loading,  = 12 kg. Loading,  = 32 kg. Loading,  = 44.078754020.3760440. eovar,  = . eovar, EG 1103-DT..Accelerator Pedal Position = . eovar,  = 18 kg. eovar,  = 16 kg. eovar,  = 44 4820220.1162200. Loading,  = 2022-12-08 14.23-15. Loading, EG 1103-DT..Accelerator Pedal Position = . Loading,  = 14 kg. Loading,  = 34 kg. Loading,  = . ovar Loading,  = . ovar Loading, EG 1103-DT..Accelerator Pedal Position = 34 Kg. ovar Loading,  = 10 kg. ovar Loading,  = 24 kg. ovar Loading,  = 44.714510020.4332486. ,  = 2022-12-08 14.51.20. , EG 1103-DT..Accelerator Pedal Position = . ,  = . ,  = 52 kg. ,  = 44.747035 20.5402083. kolicina utovara: 12 Ukupna,  = kolicina utovara: 12 Ukupna. kolicina utovara: 12 Ukupna, EG 1103-DT..Accelerator Pedal Position = kolicina utovara: 12 Ukupna. kolicina utovara: 12 Ukupna,  = kolicina utovara: 12 Ukupna. kolicina utovara: 12 Ukupna,  = kolicina utovara: 12 Ukupna. kolicina utovara: 12 Ukupna,  = kolicina utovara: 12 Ukupna
www.mobilesolutions.rs
113
69 Čišćenje kolica svakodnevno
www.mobilesolutions.rs
114
Mobile Solutions
Mobile Solutions
70 Dnevni pređeni put po vozaču
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija kretanju vozila po vozaču koji je njime upravljao, zbirno za sva vozila,po danima, za definisani vremenski interval u formi koja je prikazana na slici ispod. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Vozilu kojim je vozač upravljao u odredjenom vremenskom intervalu,
● Pređenom rastojanju,
● Podeli predjenog rastojanja na privatnu i poslovnu vožnju, ukoliko je ovaj parametra prethodno definisan na uredjaju u vozilu.
70 Dnevni pređeni put po vozaču
Sloba (0100550087E0456E),  = BG 1193-DT. Sloba (0100550087E0456E),  = 2023-11-06. Sloba (0100550087E0456E), Rastojanje = 56.29 km. Sloba (0100550087E0456E), Poslovna voznja = 56.29 km. Sloba (0100550087E0456E), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Sloba (0100550087E0456E),  = BG 1193-DT. Sloba (0100550087E0456E),  = 2023-11-07. Sloba (0100550087E0456E), Rastojanje = 0 km. Sloba (0100550087E0456E), Poslovna voznja = 0 km. Sloba (0100550087E0456E), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Sloba (0100550087E0456E),  = BG 1193-DT. Sloba (0100550087E0456E),  = 2023-11-08. Sloba (0100550087E0456E), Rastojanje = . Sloba (0100550087E0456E), Poslovna voznja = . Sloba (0100550087E0456E), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = Km. Sloba (0100550087E0456E),  = B6 1193-DT. Sloba (0100550087E0456E),
70 Dnevni pređeni put po vozaču
= 2023-11-09. Sloba (0100550087E0456E), Rastojanje = km. Sloba (0100550087E0456E), Poslovna voznja = . Sloba (0100550087E0456E), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. ,  = BG 1193-DT ext. ,  = 2023-11-06. , Rastojanje = . , Poslovna voznja = Km. , 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = Km. ,  = BG 1193-DT ext. ,  = 2023-11-07. , Rastojanje = 0km. , Poslovna voznja = . , 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. ,  = BG 1193-DT ext. ,  = 2023-11-08. , Rastojanje = 47.88 km. , Poslovna voznja = km. , 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. ,  = BG 1193-DT ext. ,  = 2023-11-09. , Rastojanje = 0 km. , Poslovna voznja = Km. , 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Test vozac 3 (2C000001763C6C01),  = BG 1705-UZ. Test vozac 3 (2C000001763C6C01),
70 Dnevni pređeni put po vozaču
= 2023-11-06. Test vozac 3 (2C000001763C6C01), Rastojanje = 11.03 km. Test vozac 3 (2C000001763C6C01), Poslovna voznja = km. Test vozac 3 (2C000001763C6C01), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Test vozac 3 (2C000001763C6C01),  = BG 1705-UZ. Test vozac 3 (2C000001763C6C01),  = 2023-11-07. Test vozac 3 (2C000001763C6C01), Rastojanje = 140-24 km. Test vozac 3 (2C000001763C6C01), Poslovna voznja = km. Test vozac 3 (2C000001763C6C01), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Test vozac 3 (2C000o01763C6C01),  = BG 1705-UZ. Test vozac 3 (2C000o01763C6C01),  = 2023-11-08. Test vozac 3 (2C000o01763C6C01), Rastojanje = 177.96 km. Test vozac 3 (2C000o01763C6C01), Poslovna voznja = km. Test vozac 3 (2C000o01763C6C01), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = km. Test vozac 3 (2C000001763C6C01),  = BG 1705-UZ. Test vozac 3 (2C000001763C6C01),
70 Dnevni pređeni put po vozaču
= 2023-11-09. Test vozac 3 (2C000001763C6C01), Rastojanje = 87-79 km. Test vozac 3 (2C000001763C6C01), Poslovna voznja = km. Test vozac 3 (2C000001763C6C01), 2023-11-09 23.59.00 (UTC +1).Privatna vožnja = 0 km
www.mobilesolutions.rs
115
Mobile Solutions
71 Vozač - maksimalni broj obrtaja
Podrazumevana vrednost parametra Razdoblje se odnosi na današnji dan. Postoji opcija da se iz padajućeg menija odabere drugi interval ili da se preciznije definišu datum i vreme početka i kraja vremenskog intervala za koji generišemo izveštaj.
U polju Uređaji se iz padajućeg menija vrši odabir željenih vozila za koje generišemo izveštaj.
Nakon generisanja izveštaja dobićemo prikaz osnovnih informacija kretanju vozila po vozaču koji je njime upravljao, zbirno za sva vozila, za definisani vremenski interval u formi koja je prikazana na slici ispod. Ukoliko želimo da imamo podatke o broju prekoračenja odmah definišemo prekoračenje. Informacije koje dobijamo ovim izveštajem odnose se na detalje o:
● Vozilu kojim je vozač upravljao u odredjenom vremenskom intervalu,
● Pređenom rastojanju,
● Maksimalnoj brzini, prosečnoj brzini i broju prekoračenja prethodno definisanih
71 Vozač - maksimalni broj obrtaja
2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 1 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 2 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 3 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 4 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 5 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 6 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 7 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 8 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 9 =
71 Vozač - maksimalni broj obrtaja
2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 10 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 11 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 12 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 13 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 14 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1), 15 = 2024-03-19 00.00.00 2024-03-20 00.00.00 (UTC +1). Bo3ay, 1 = Vozilo2. Bo3ay, 2 = . Bo3ay, 3 = Kpaj. Bo3ay, 4 = Pacrojaie. Bo3ay, 5 = Tpajaise. Bo3ay, 6 = 3aycraBrata). Bo3ay, 7 = Moropa)). Bo3ay, 8 = npazhor. Bo3ay, 9 = MaK PnM. Bo3ay, 10 = . Bo3ay, 11 = . Bo3ay, 12 = Bpojaie ouTpor
71 Vozač - maksimalni broj obrtaja
Koyeta. Bo3ay, 13 = Bpojaie owtpor. Bo3ay, 14 = Outap 6poj. Bo3ay, 15 = BO3aya. Sloba (6E45E08700550001), 1 = BG 1193-DT. Sloba (6E45E08700550001), 2 = 2024-03 - 19 00.03.57. Sloba (6E45E08700550001), 3 = 2024-03 - 19 15.20.58. Sloba (6E45E08700550001), 4 = 4.52 km. Sloba (6E45E08700550001), 5 = 1Omin 25s. Sloba (6E45E08700550001), 6 = 15h 6min 29s. Sloba (6E45E08700550001), 7 = 8min 5Os. Sloba (6E45E08700550001), 8 = Os. Sloba (6E45E08700550001), 9 = 0.53. Sloba (6E45E08700550001), 10 = 56 kmhh. Sloba (6E45E08700550001), 11 = 21 kmhh. Sloba (6E45E08700550001), 12 = . Sloba (6E45E08700550001), 13 = . Sloba (6E45E08700550001), 14 = . Sloba (6E45E08700550001), 15 = . Test vozac 3 (016C3C760100002C), 1 = BG 1705-UZ. Test vozac 3 (016C3C760100002C), 2 = 2024-03- 19. Test vozac 3 (016C3C760100002C), 3 = 2024-03- 19. Test vozac 3
71 Vozač - maksimalni broj obrtaja
(016C3C760100002C), 4 = 0 km. Test vozac 3 (016C3C760100002C), 5 = . Test vozac 3 (016C3C760100002C), 6 = 15h 21min 40s. Test vozac 3 (016C3C760100002C), 7 = Os. Test vozac 3 (016C3C760100002C), 8 = . Test vozac 3 (016C3C760100002C), 9 = . Test vozac 3 (016C3C760100002C), 10 = 0 kmh. Test vozac 3 (016C3C760100002C), 11 = kmh. Test vozac 3 (016C3C760100002C), 12 = . Test vozac 3 (016C3C760100002C), 13 = . Test vozac 3 (016C3C760100002C), 14 = . Test vozac 3 (016C3C760100002C), 15 = 
www.mobilesolutions.rs
116
Sadržaj
1
Pregled radnog prostora
Nakon prijavljivanja, bićete preusmereni na glavnu stranicu platforme. Ova stranica omogućava pristup najčešćim funkcijama i postavkama praćenja, položaj objekta praćenja na mapi i dobiti detaljne informacije kao što su brzina, adresa, koordinate, istorija i još mnogo toga. Osnovne celine su:
1. Meni
2. Navigaciona tabla
3. Kontrola mape
MENI
1. Administrativna tabla
2. Alatke
3. Podešavanje
4. Nalog
Meni se koristi za brzi pristup često korišćenim alatkama i postavkama. Takođe možete lako da promenite jezik tako što ćete kliknuti na zastavicu u gornjem desnom uglu. Proverite zasebne stranice korisničkog priručnika za alatke, instalaciju i moj nalog.
2
Navigaciona tabla
1. Kartica "Objekti " -prikaz svih uređaja i upravljanje njima
2. Kartica  "Događaji "  -istorija  događaja  i  obaveštenja  se  može  prikazati  (prekoračenje  brzine, geofence obaveštenje, baterija na izmaku itd.)
3. Kartica "Istorija " - prikaz detaljne istorije za svaki GPS uređaj, grafikoni, evidencija podataka
4. Pretraga -pronalaženje uređaja po imenu ili IMEI
5. Dodaj uređaj -dodaj nove GPS uređaje
6. Grupe -ime grupe i broj uređaja u toj grupi
7. Proširivanje grupe -razvijanje ili skupljanje grupa
8. Polje za potvrdu vidljivost -uključuje ili isključuje vidljivost objekata na mapi
9. Informacije  o objektu -ime  uređaja,  datum,  vreme  poslednje  primljene  lokacije,  status  na mreži/van mreže
10. Brzina - prikazuje trenutnu brzinu objekta
11. Uredi  objekat -promeni  ikonu  uređaja,  dodeli  grupi,  dodaj  senzore  i  upravljaj  njima,  prati, postavke tačnosti i još mnogo toga.
Tabla sa detaljima objekta
Ova tabla vam omogućava da vidite više informacija o objektu. Pojavljuje se kada izaberete objekat. Postoje 2 opcije: prikažite manje (standardno) i prikažite više.
U prikaži manje iskačućem meniju videćete adresu, trajanje zaustavljanja, senzore. U Prikaži više iskačućem meniju videćete dodatne informacije kao što su usluge, protokol itd.
3
Kontrola mape
1. Režim celog ekrana -krije sve alate i prikazuje samo GPS uređaje u mapi
2. Promenite mapu promenite mapu u prikaz ulica, satelitski prikaz i još mnogo toga
4
3. Zumiranje -uvećavanje i umanjivanje u mapi
4. Tikboks objekata - prikazivanje ili skrivanje objekata na mapi
5. Geofences tikboks -prikaži ili sakrij geofence u mapi
6. Rute tikboksa - prikazivanje ili skrivanje ruta na mapi
7. POI tikboks -prikaži ili sakrij POI u mapi
8. Prikaži imena -prikaži ili sakrij imena objekata iznad ikone na mapi
9. Prikaži repove -prikaži ili sakrij repove objekata na mapi
Članstvo
U prozoru za članstvo možete da pregledate plan pretplate, ograničenje uređaja, rok važenja i e -poštu naloga. Da biste nadogradili članstvo, kliknite na dugme "Promeni članstvo"
Moje ikone
Možete da otpremite sopstvene prilagođene ikone za GPS uređaje. Otpremljene ikone se mogu koristiti u objektima->Edit object->Icons
Promena lozinke
Da biste promenili lozinku, kliknite na dugme "Promeni lozinku" i bićete preusmereni u novi obrazac gde možete da promenite lozinku.
Podršk a
Ukoliko imate bilo kakvih poteškoća pri povezivanju uređaja ili imate pitanja, obratite se našem timu za podršku.
Odjavite se
Kliknite na dugme "Odjavi se" da biste izašli sa platforme GPS servera
5
Prosečna potrošnja
Za vozila, na kojima ne postoje dodatni senzori za kontrolu nivoa goriva, niti se ovaj podatak čita preko dodatnog modula preko CAN magistrale, na osnovu unetih podataka o prosečnoj potrošnji, moguće je u izveštajima automatski dobijati sračunatu utrošenu količinu goriva.
Unos podataka o prosečnoj potrošnji radi se u s l edećim koracima.
Potrebno je izabrati određeno vozilo, zatim kliknuti na tri tačke prikazane na sledećoj slici.
Zatim će biti prikazana lista funkcija, od kojih odaberemo i kliknemo na Edit.
6
Otvoriće se nov prozor u kome selektujemo karticu Advanced. Na sledećoj slici je obeležen deo u kome se nalaze polja koja treba popuniti podacima. Inicijalno je ponuđen način merenja l/100km. U sledeće polje potrebno je, na osnovu prosečne potrošnje za dato vozilo, uneti podatak koliko je kilometara moguće preći sa 1 litrom goriva. U treće polje moguće je uneti i trenutnu cenu goriva, pa će u izveštajima, pored ukupne utrošene količine goriva, biti prikazan i novčani iznos.
Time adjustment
Sledi prikaz izveštaja General information, u kome se može videti izračunata količina utrošenog goriva, kao i iznos, prema unetim podacima prosečne potrošnje, 13l/100km i cene od 200din/l .
7
Prosečna potrošnja
Route start,  = 2022-12-28 00-03-55. Route start,  = Fuel consumption (GPs):. Route start,  = 16.58 Liters. Route end:,  = . Route end:,  = Fuel cost (GPS):. Route end:,  = 3115.07. Route length:,  = . Route length:,  = Engine hours:. Route length:,  = . Move duration,  = . Move duration,  = Engine work-. Move duration,  = . Stop hon:,  = . Stop hon:,  = Engine idle:. Stop hon:,  = Imin 415. Top speed,  = . Top speed,  = Odometer:. Top speed,  = 5m. Average speed:,  = . Average speed:,  = . Average speed:,  = . Overspeed count,  = . Overspeed count,  = . Overspeed count,  = 
8
Izveštaji
Da kreirate novi izveštaj ili ga zakažete, kliknite na Tools->Reports (Alati>Izveštaji)
Reports Izveštaj i
· Title -naziv/ime izveštaja
· Type -izbor tipa izveštaja
o General information -Izveštaj prikazuje neke osnovne informacije: maksimalnu brzinu, prosečnu brzinu, potrošeno gorivo, dužinu rute itd.
o General information (merged) -opšte informacije prikazane u nizu.
o Drives and stops -iste informacije kao i opšti izveštaj, ali su dodate: objekti zaustavljanja i informacije o vožnji, kao što je trajanje intervala između zaustavljanja, adresa na kojoj se objekat zaustavio.
9
Reports Izveštaj i
o Travel  sheet -prikazuje  koordinate  i  adrese  zaustavljanja,  potrošnju  goriva,  dužinu između zaustavljanja.
o Overspeeds -slučajevi  prekoračenja  brzine  će  biti  prikazani  u  izveštaju  kao  i  dodatne informacije kao što su prekoračenje vremena, koliko je brzina prekoračena.
o Underspeeds -slučajevi nedovoljne brzine će biti prikazani u izveštaju.
o Geofence in/out - vreme ulaska/izlaska u svakoj zoni i izlaznoj zoni, vreme boravka u zoni.
o Events -informacije o događajima: koordinate naziva događaja i adresa, vreme.
o Fuel level - informacije o promenama nivoa goriva.
o Fuel fillings -objekt goriva točenja istorija.
o Fuel thefts -istorija krađa goriva objekata.
· Format -  izaberite  format  u  koji će  izveštaj  biti  generisan:  PDF  (za  pregled  u  Adobe  Acrobat Readeru), HTML (za pregled u pretraživaču), KSLS (za pregled i uređivanje u Microsoft Ekcel -u)
· Show addresses - bi će prikazane adrese u blizini tačaka lokacije.
· Zones instead of addresses - umesto adresa biće prikazana imena zona.
· Stops - podesite vreme zaustavljanja da biste eliminisali zaustavljanje semafora.
· Speed limit (kph) -ograničenje brzine za izveštaje o prekoračenju i smanjenoj brzini.
Schedule - Raspored
· Daily -izveštaji će se slati svakog dana za prethodni dan.
· Weekly -izveštaji će se slati jednom nedeljno, svakog ponedeljka za prethodnu nedelju.
· Send to e-mail - unesite email adrese odvojene zarezom na koje šaljete izveštaje.
Devices -Uređaji (Vozila)
Izaberite uređaje za kreiranje izveštaja.
Geofences
Ovo omogućava odabir zona čiji će se detalji videti u izveštaju. Izbor zone je dostupan samo ako je izabran tip izveštaja Zona ulaz/izlaz.
Time period -Vremenski period
· Filter -jednostavan način za postavljanje vremenskog perioda.
· Time from/ Time to -postaviti vremenski period izveštaja.
Generated reports -Generisani izveštaji
Svi generisani izveštaji mogu biti vidljivi na ovoj kartici. Možete ih modifikovati, regenerisati i izbrisati.
10
11
Scheduled reports logs -Dnevnici (Logovi) zakazanih izveštaja
Svi planirani generisani izveštaji. U slučaju da ih niste primili putem e -pošte ili ne morate, možete ih sve pregledati ovde.
12
Podešavanja
Glavni prozor za podešavanje, otvara se klikom na ikonicu u obliku zupčanika.
Setup - Podesiti
U prozoru  za  podešavanja,  možete  podesiti  više  podešavanja  za  sve  vaše  GPS  uređaje,  kreirati  grupe objekata, vozila, mašina, uneti podatke vozača, prilagođene događaje, SMS, SMS šab p e, GPRS šablone.
Main - Glavni
13
Drivers Vozači
Ovde možete kreirati i uneti podatke vozača, kliknite na '+ Dodaj vozača' da bi se otvorio novi prozor za unos podataka.
Unesite ime vozača. Možete i izabrati GPS uređaj koji se nalazi u vozilu koje određeni vozač koristi. Ako je na Vaš uređaj priključen čitač iButton -a ili RFID kartica, unesite odgovarajući rfid/ibutton broj koji pripada
14
vozaču u polje RFID. Sistem će automatski identifikovati protokol GPS uređaja i dekodirati rfid poruku. Na kraju kliknite na 'Sačuvati'.
Nakon kreiranja novog vozača, i prijave u vozilu preko GPS uređaja, ime vozača će biti vidljivo u levom donjem panelu ili klikom na objekat.
15
Održavanje
Pomoću alata za održavanje možete podesiti raspored održavanja vozila da vas podseti kada je sledeći servis vozila. Da biste otvorili alatku za održavanje, izaberite karticu 'Usluge' u detaljima o objektima ili omogućite vidžet  'Usluga'  u  Podešavanju ->  Vidžeti,  koji  se  pojavljuje  na  dnu  mape  kada  izaberete  i izaberete ikonu zupčanika.
Pristup alatki za održavanje preko detalja objekta:
Preko vidžeta 'Usluga' izborom ikone zupčanika:
Nakon otvaranja alata za održavanje, pojaviće se sledeći ekran, koji prikazuje dodane tačne rasporede. Da biste kreirali novi raspored, izaberite 'Dodaj uslugu'.
16
Kada izaberete, od vas će biti zatraženo da unesete sledeć e informacije:
17
Ime: U ovo polje možete dodati ime za zakazanu uslugu.
Istek do -koristi se za podešavanje isteka kada vozilo dostigne određeni interval za jednu od sledećih opcija.
· Odometar
· Sati motora
· Dani
Interval: Podešavanje  određenog  brojača  kilometara,  radnih  sati  motora  ili  dnevnih  intervala  kada  je vozilo predviđeno za održavanje
Poslednji servis: Koristi se za unos vrednosti kada je vozilo poslednji put servisirano (broj kilometara, sati motora ili vrednost datuma)
Događaj okidača kada je preostalo: vrednost koju treba uneti ako upozorenje treba da se pokrene kada pre usluge ostane određeni iznos.
Obnovi nakon isteka: Automatski obnavlja raspored servisa.
Opis: Kratak opis usluge.
Email/broj telefona: Obavezno ako je potrebno poslati upozorenje pre servisiranja vozila.
Da biste videli sve kreirane rasporede održavanja, idite na Alatke -> Održavanje
Alerts
Geofencing
Routes
Reports
Ruler
POI
Show point
Showaddress
Sendcommand
Camera Media
Tasks
Maintenance
Dashboard
Sharing
18
Upozorenja
Da biste kreirali upozorenje za upotrebu iButton-a ili RFID kartice koja se ne nalazi na sistemu, izaberite 'Upozorenja' u meniju 'Alati' na glavnom prozoru mape i pritisnite dugme 'Dodaj upozorenje' (plava ikona simbola '+') na tabli sa upozorenjima.
Otvoriće se novi prozor panela. Počnite da kreirate upozorenje popunjavanjem potrebnih informacija.
Uređaji
19
Unesite naziv upozorenja (obavezno), npr. 'Autorizacija nepoznatom karticom' i izaberite objekte (obavezno) za koje će se upozorenje generisati. Preporučujemo selektovanje svih vozila.
Tip
Izaberite tip upozorenja sa liste 'Driver change authorization'. Pored ovog postoji još 17 tipova upozorenja opisanih na slede ći način.
Iz padajućeg menija 'Authorized' odaberite 'No' ovo upozorenje ć e se generisati kada se u objektima, vozilima detektuje iButton ili RFID kod kartice koja se ne nalazi uneta u tabeli vozači.
20
Raspored
Ovde se definiše vreme ili period kada će upozorenje biti aktivno. Izaberite kada ć e upozorenje biti aktivno na sledeći način. Pritisnite mišem i označite polja u tabeli kalendara. Jedna polje u kalendaru je 15 minuta. Tačnu vremensku oznaku možete videti ako pređete mišem preko stavke.
Na prethodnoj slici možete videti primer definisanja vremena upozorenja za radnje dane, u periodima van radnog vremena, između 00:00 do 06:30 i od 18:00 do 00:00
Takođe na slici je dat primer pojedinačno obeleženih polja za subotu, periodi od 09:00 do 09:15, zatim 09:30 do 09:45, 12:00 do 12:15 i 14:45 do 15:00.
Ovo upozorenje preporučujemo da bude uvek aktivno. Da bi se ovo obezbedilo, jednostavno možete odčekirati 'kućicu' 'Raspored' ili selektovati sva polja u rasporedu.
21
Obaveštenja
Izaberite koja obaveštenja će korisnik dobijati kada se upozorenje generiše.
Postoji zvučno obaveštenje koje proizvodi zvuk na veb pretraživaču kada se upozorenje generiše.
Push obaveštenja funkcionišu i na mobilnim aplikacijama.
Obaveštenje e -poštom će poslati imejl.
SMS obaveštenja će biti poslata na navedene brojeve. SMS gejtvej mora biti omogućen da bi se prikazao ovaj deo obaveštenja.
Prilikom detekcije korišćenja ne autorizovane kartice, u aplikaciji ćete dobiti popup obaveštenje
22
U panelu 'Events' možete videti sve događaje:
23
Deljenje
Alat za deljenje se koristi za kreiranje veze za deljenje za praćenje GPS objekata bez potrebe da se prijavite na web platformu.
Da biste pristupili meniju sa alatkama za deljenje, idite na Alatke -> Deljenje.
24
Kada se otvori, bićete dočekani sa sledećim menijem:
Da biste napravili vezu za deljenje, izaberite uređaje sa liste koje želite da budu prikazani na mapi kako bi ih drugi videli.
Postoje 3 opcije za trajanje:
Ništa -veza će trajati neograničeno sve dok se ne izbriše.
Trajanje -Link će biti dostupan u određenom trajanju, što je do 180 minuta.
Datum -može se podesiti određeni datum dok link za deljenje ne istekne.
· Izbriši nakon isteka -ova opcija je dostupna kada je podešeno vreme/datum isteka veze da bi se izbrisala kada istekne.
Ispod uređaja postoji opcija da unesete e -mail, ili više njih, za slanje linka čim se kreira.
Da biste videli, izmenili i izbrisali kreirane veze za deljenje, idite do 'Deljenja' sa vrha menija.
25
26
Video uputstvo:
https://drive.google.com/file/d/1JrIaorV5-CC7Py9UyXmK9P2MUMRXNa8I/view?usp=drive_link
Detaljno opisani izveš taji:
https://docs.google.com/document/d/1REwhpgbso92fGgXMuTKX6A4kkco79dvNRjrzSPid2Og/edit?usp= sharing
27
