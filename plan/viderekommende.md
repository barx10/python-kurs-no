# Plan: Viderekommende del av Python-kurset

## Mål

Kurset får to nivåer:

* **Nybegynner:** kapittel 1 til 12, slik de er i dag.
* **Viderekommende:** kapittel 13 til 20, nytt innhold skrevet av oss.

Den viderekommende delen skal gjøre elevene i stand til å skrive egne, små programmer uten stillas. Den skal også gi mattelærere på videregående ferdig materiell til programmering i 1T, R1, S1 og naturfag.

Futurecoder slutter ved ordbøker. Alt innhold i denne delen må derfor skrives, sjekkes og testes fra bunnen av.

## Hva nybegynnerdelen ikke dekker

En gjennomgang av kapittel 1 til 12 viser at disse begrepene enten mangler eller bare finnes i sjekkekoden, ikke i teksten eleven leser:

| Begrep | Status i dag |
| --- | --- |
| `while`-løkker | Nevnt i kapittel 4, aldri undervist |
| `import`, `random`, `math` | Bare brukt i sjekkekoden |
| `enumerate`, `zip` | Bare brukt i sjekkekoden |
| `min`, `max`, `round`, `abs` | Ikke undervist |
| `split`, `strip`, `int()` på tekst | Ikke undervist |
| `try` og `except` | Ikke undervist |
| Tupler og mengder | Ikke undervist |
| Listeforståelse (`[x for x in ...]`) | Ikke undervist |
| Klasser | Ikke undervist |

## Kapitler

Hvert kapittel har 3 til 6 sider. Hver side har 4 til 10 steg. Det gir omtrent samme størrelse som kapittel 9 og 12.

### 13 Mer om løkker

* `while` med en betingelse, og forskjellen fra `for`
* `break` og `continue`
* Gjenta til eleven skriver et gyldig svar
* `enumerate` og `zip`

Øvinger: gjettespill med tall, nedtelling, finn første tall som oppfyller et krav.

### 14 Moduler og tilfeldige tall

* `import`, `from ... import`
* `random.randint`, `random.choice`, `random.shuffle`
* `math.sqrt`, `math.pi`, `math.floor`, `round`, `abs`, `min`, `max`

Øvinger: terningkast, trekke tilfeldig elev, regne areal og omkrets.

### 15 Tekst og tall fra brukeren

* `input` gir alltid tekst, og `int()` og `float()` gjør den om
* `split`, `strip`, `lower`, `replace`
* Lese en hel linje med tall, for eksempel `"3 7 2 9"`

Øvinger: kalkulator, gjennomsnitt av tall eleven skriver inn, ordteller.

### 16 Når noe går galt

* Lese en feilmelding fra bunnen
* `try` og `except ValueError`
* Kombinere med `while` for robust inndata
* `raise` med egen melding (kort)

Øvinger: et program som ikke krasjer når brukeren skriver tull.

### 17 Flere datastrukturer

* Tupler og utpakking (`a, b = b, a`)
* Mengder og fjerning av duplikater
* `sorted` med `key` og `reverse`
* Listeforståelse med og uten `if`

Øvinger: sortere elever etter poeng, finne unike ord, filtrere tall.

### 18 Matematikk med Python

* Tabeller med verdier for en funksjon
* Summer og følger
* Halveringsmetoden for å finne nullpunkt
* Newtons metode
* Numerisk derivasjon

Øvinger knyttet direkte til kompetansemål i 1T og R1.

### 19 Statistikk og simulering

* Gjennomsnitt, median, typetall og standardavvik for hånd
* Sammenligne med modulen `statistics`
* Simulere terningkast og myntkast mange ganger
* Monte Carlo-estimat av π
* Enkel vekstmodell (rente, befolkning, smitte)

Øvinger knyttet til S1, 1T og naturfag.

### 20 Klasser og prosjekt

* Hva et objekt er, `class`, `__init__`, metoder
* Lage en klasse `Konto` eller `Elev`
* Avsluttende prosjekt: quizspill med poeng, spørsmål i en liste av ordbøker og robust inndata

## Tekniske avgjørelser

### Språk i kildefilene

Kursmotoren forventer engelsk tekst i kildefilene og norsk i `.po`-filer. For de nye kapitlene skriver vi **norsk direkte i kildefilene**. `t.get()` faller tilbake til kildeteksten når en oppføring mangler i `.po`-filen, så teksten vises som den står.

Det krever disse justeringene:

1. **Kapitteltittel og nivå.** Gjort. Et kapittel skrevet på norsk setter `TITTEL = "..."` og `NIVAA = "Viderekommende"` øverst i filen. Innholdsfortegnelsen viser en overskrift for hvert nivå.
2. **`generate_po_file`.** Sjekket. De nye oppføringene havner i `english.po` med norsk som original, uten at bygget eller `sjekk_oversettelse.py` påvirkes.
3. **Kodebiter.** Kapittel 1 til 12 bruker engelske variabelnavn i koden. De nye kapitlene bruker norske navn uten æ, ø og å (`poeng`, `navn`, `terning`, `svar`). Det er tydeligere for elevene, og ingen oversettelse av kode trengs.

### Tilfeldige tall i sjekkene

Programmer med `random` gir ulikt resultat hver gang. Sjekkene må enten:

* sette `random.seed` før elevens kode kjøres, eller
* teste egenskaper i stedet for eksakt utskrift (verdien ligger mellom 1 og 6, listen har riktig lengde).

Dette må prøves ut i kapittel 14 før kapittel 19 skrives.

### Desimaltall

Numeriske metoder gir lange desimaltall. Oppgavene ber om `round(x, 4)` eller sammenligner med en toleranse, slik at små avrundingsforskjeller ikke gir feil.

### Pyodide

Alt bruker standardbiblioteket (`math`, `random`, `statistics`). Vi tar ikke inn `numpy` eller `matplotlib`. De gjør første lasting tregere og er ikke nødvendige for målene over.

## Arbeidsdeling

* **Claude** skriver kapitlene som kapittelfiler i `core/chapters/`, eier kursmotoren, nettsidene og testene, og retter funn fra gjennomgangene.
* **Lærerveiledningene** for kapittel 13 til 20 skrives i VS Code etter oppdraget i [laerer/OPPDRAG.md](laerer/OPPDRAG.md). Det arbeidet rører bare `plan/laerer/`, så det kan gå samtidig med annet arbeid uten konflikter. Feil som oppdages i kapitlene, noteres i `plan/laerer/funn.md`, og Claude retter dem.

Gemini var med på kapittel 14 og skrev manus etter malen i [manus/MAL.md](manus/MAL.md). Det sporet er avsluttet. Malen og tilbakemeldingen i `plan/tilbakemelding/` er beholdt fordi reglene der fortsatt gjelder.

## Arbeidsflyt per kapittel

1. Claude skriver kapittelfilen i `core/chapters/`. Bruk kapittel 14 og klassen `Oving` i `core/text.py` som mønster, og følg reglene i `plan/manus/MAL.md`: frø for tilfeldige tall, ingen uendelige løkker i typiske feil.
2. Claude kjører `./scripts/generate.sh`. Stegtestene oppdaterer `tests/golden_files/no/test_transcript.json`.
3. Claude tester kapitlet i nettleseren med `scripts/nettlesertest/`: alle steg, hint, Parsons og forutsigelse av utskrift. Nye øvinger med minst fire linjer i fasiten (fem for funksjoner) får `parsons_solution = True`.
4. Kapitlet gjennomgås, og funnene skrives i `plan/gjennomgang/`.
5. Lærerveiledningen skrives etter `plan/laerer/OPPDRAG.md`.

## Endringer på nettsidene

* **Forsiden:** innholdsoversikten deles i «Nybegynner» og «Viderekommende». Teksten «12 kapitler» endres.
* **For lærere:** ny del 4 i progresjonen, og en egen boks som viser hvilke kapitler som passer til hvilke fag (matematikk 1T, R1, S1, naturfag, IT, valgfag programmering).
* **Kurset:** innholdsoversikten får en overskrift før kapittel 13. Fremgangen lagres som før, siden nye sider bare legges til.

## Rekkefølge og milepæler

Status: alle milepælene er ferdige og publisert. Kapittel 13 til 20 ligger i `core/chapters/`, forsiden er delt i nivåene Nybegynner og Viderekommende, og lærersiden har del 4 og 5 i progresjonen og en tabell over kapitler etter fag. Kapitlene er testet i nettleseren og gjennomgått, se [gjennomgang/c13-c20.md](gjennomgang/c13-c20.md). Lærerveiledningene for kapittel 13 til 20 ligger i `plan/laerer/` og er publisert under `/for-laerere/kapittel-13/` til `/kapittel-20/`.

Erfaringer fra kapittel 18:

* Programoppgaver kan ha hjelpefunksjoner (`def f(x)`) inni løsningen. Kursmotoren ser nå bare etter `return` i selve løsningen, ikke i hjelpefunksjoner.
* Innholdsfortegnelsen henter kapittelnummeret fra filnavnet (`c18_...` gir 18), så numrene stemmer selv om 15 til 17 mangler.
* Gale fasiter i typiske feil må ikke gi overløp eller unntak for testverdiene, for eksempel Newton-steg med feil parenteser.
* Et `VerbatimStep` med bare én linje kjøres som i skallet og skriver ut `None` i tillegg. Bruk minst to linjer.

Erfaringer fra kapittel 19:

* Sammenlign aldri ordbøker i testene. Utskriften avhenger av rekkefølgen nøklene ble lagt inn i.
* Renteoppgaver kan runde ulikt med løkke og med potens (`1157.625`). Be om én multiplikasjon per år, eller unngå avrunding på grensen.
* Oppgaver med frø må si nøyaktig hvilke kall eleven skal gjøre og i hvilken rekkefølge (for eksempel `x` før `y`).

Erfaringer fra kapittel 15:

* Programoppgaver med `input` skrives som tester med `stdin_input`. Forventet utskrift starter med en linje `<input: ...>` for hvert svar. Hjelpefunksjonene `inndata` og `med_ekko` i kapittelfilen lager dette.
* En gal fasit kan ikke krasje på testverdiene (for eksempel `float("3,5")`). Velg typiske feil som gir feil svar, ikke unntak.
* Et nytt kapittel foran et annet endrer utskriften i steg med tilfeldige tall uten frø senere i kurset. Det er ventet når transkriptet oppdateres.
* Kapitler som ikke er skrevet ennå, vises på forsiden som «Kommer». Oppdater `homepage/index.html` når et kapittel blir ferdig.

Erfaringer fra kapittel 16:

* Typiske feil arver testene og `generate_inputs` fra øvingen, og forventet resultat regnes ut fra den gale fasiten. En gal fasit som krasjer på en test (for eksempel deling på null med tom liste), trenger egne `tests` uten de verdiene.
* En funksjon som skal lage en feil med `raise`, testes med forventet resultat som tekst: `"ValueError: meldingen"`. `generate_inputs` må da bare gi gyldige verdier.
* Programmer der spørsmål og svar veksler, trenger forventet utskrift der `<input: ...>`-linjene står mellom utskriftene. Hjelpefunksjonene `inn` og `samtale` i kapittelfilen lager dette.

Erfaringer fra kapittel 20:

* `get_code_bits` i `core/translation.py` krasjet på klasser, fordi den lette etter argumenter i `ClassDef`. Den hopper nå over klasser når den henter argumentnavn.
* Klasser skrives inne i fasiten til en programoppgave, på samme måte som hjelpefunksjoner.
* For å kreve at eleven faktisk bruker en klasse, brukes en typisk feil med `after_success = True`. Fasiten løser oppgaven uten klasse, og `check` sjekker om klassen finnes i koden.
* Givne verdier og inndata kan kombineres i samme test: `{"sporsmal": [...], "stdin_input": [...]}`.

| Milepæl | Innhold | Hvorfor i denne rekkefølgen |
| --- | --- | --- |
| 1 | Tekniske justeringer (tittel, `.po`, tester) | Må på plass før noe innhold skrives |
| 2 | Kapittel 13 som pilot | Lite risiko, tetter det største hullet, setter standarden |
| 3 | Kapittel 14 | Første kapittel fra Geminis manus, prøver ut tilfeldige tall i sjekkene |
| 4 | Forside og lærerside | Viderekommende del blir synlig |
| 5 | Kapittel 18 og 19 | Størst verdi for norske mattelærere |
| 6 | Kapittel 15, 16 og 17 | Fyller ut grunnlaget |
| 7 | Kapittel 20 | Avslutning |

Kapittel 18 og 19 bygger på 13 og 14, men ikke på 15 til 17. De kan derfor komme før.

## Åpne spørsmål

1. Skal viderekommende være en egen inngang på forsiden, eller bare en fortsettelse i samme liste? Valgt: egen inngang. Forsiden har nivåvalg med en egen knapp for kapittel 13, og innholdsfortegnelsen i kurset har en overskrift for hvert nivå.
2. Skal kapittel 18 og 19 merkes med fag og trinn, slik at lærere kan lenke rett dit? Valgt: ja. Forsiden merker kapitlene med fag, og lærersiden lenker til hver side.
3. Er klasser (kapittel 20) nødvendig for målgruppen, eller er et større prosjekt bedre bruk av tiden? Valgt: begge. Kapittel 20 har tre sider om klasser og en side med quizprosjektet.
