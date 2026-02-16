Siin on põhjalik README.md fail, mis selgitab sinu antud koodi põhjal rakenduse funktsionaalsust, installimist ja kasutamist.

IT Hoolduspäevik (CLI)

See on Pythonis loodud käsurearakendus (CLI), mis on mõeldud IT-alaste hooldustööde ja logikirjete haldamiseks. Programm võimaldab hoida järge tehtud töödel, nende staatusel ja kirjeldustel, salvestades kõik andmed automaatselt JSON-faili.

Funktsioonid

Interaktiivne menüü: Lihtne ja loogiline menüüsüsteem igapäevaseks kasutamiseks.

Automaatne reamurdmine: Pikad pealkirjad ja kirjeldused murtakse konsoolis automaatselt, et need mahuksid 50-märgilisse kasti.

Käsurea parameetrid: Võimalus vaadata nimekirja või lisada kirje kiiresti ilma põhimenüüsse sisenemata.

Andmete püsivus: Kõik kirjed salvestatakse faili logbook.json.

Staatused: Igale kirjele määratakse staatus (nt OPEN, DONE), mida saab hiljem muuta.

Seadistamine

Veendu, et sul on installitud Python 3.

Kopeeri projekti failid oma arvutisse.

Veendu, et failistruktuur on järgmine:

code
Text
download
content_copy
expand_less
.
├── main.py
├── cli.py
├── logbook.json
└── models/
    └── log_book.py
Kasutamine

Rakendust saab käivitada kahel viisil: interaktiivses režiimis ja kiirkäskudega.

1. Interaktiivne režiim (Põhimenüü)

Käivita programm ilma parameetriteta:

code
Bash
download
content_copy
expand_less
python main.py

Sulle kuvatakse valikud:

1 - Lisa uus kirje (küsib pealkirja ja kirjeldust).

2 - Kuva kõik kirjed (koos vormistatud kastide ja reamurdmisega).

3-6 - Otsing, filtreerimine, staatuse muutmine ja kustutamine.

7 - Välju programmist.

2. Kiirkäsud (Command Line Arguments)

Saad sooritada toiminguid otse käsurealt:

Kirjete vaatamine:

code
Bash
download
content_copy
expand_less
python main.py list

See kuvab kõik logid ja lõpetab kohe töö, ilma "Vajuta 0" pausita.

Kiire lisamine:

code
Bash
download
content_copy
expand_less
python main.py add

Programm küsib kohe pealkirja ja kirjeldust ning salvestab kirje.

Andmete hoiustamine

Andmed salvestatakse JSON-formaadis faili logbook.json. See võimaldab andmeid hõlpsasti varundada või avada teiste programmidega. Iga kirje sisaldab:

Pealkirja

Kirjeldust

Loomise aega (ISO formaat)

Staatust (vaikimisi OPEN)

Visuaalne näide

Logikirje kuvatakse konsoolis järgnevalt:

code
Text
download
content_copy
expand_less
==================================================
                    LOGIKIRJE                     
==================================================
 ID        : 1
 Kuupäev   : 13.02.2026 10:59
 Staatus   : OPEN

 Pealkiri  : Kartul
             
 Kirjeldus :
 Kartul on kollane, kas tead?
==================================================
Arendajale

Kui soovid muuta kuvatava kasti laiust, saad seda teha failis cli.py muutes textwrap.TextWrapper(width=46) väärtust.