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

## Arbeidsdeling med Gemini

Når innholdet ikke skal oversettes, faller Geminis gamle oppgave bort. Den tyngste delen av arbeidet er likevel ikke koden, men det faglige innholdet: forklaringer, øvinger, løsninger, testtilfeller, hint og typiske feil. Det kan Gemini skrive i et fast format, uten å røre kursmotoren.

Regler og filer for Gemini står i [ARBEIDSDELING.md](ARBEIDSDELING.md). Malen for manus står i [manus/MAL.md](manus/MAL.md).

### Claude

* Tekniske justeringer i kursmotoren (milepæl 1).
* Kapittel 13 skrives helt av Claude. Det blir fasit for nivå, tone og omfang, og Gemini bruker det som eksempel.
* Gjør manus om til kapittelfiler i `core/chapters/`.
* Kjører stegtestene og prøver kapitlet i nettleseren.
* Gir tilbakemelding på manus som konkrete punkter i `plan/tilbakemelding/`.
* Forsiden, lærersiden og bygg.

### Gemini

* **Manus** for kapittel 14 til 20 i `plan/manus/`, etter malen.
* **Lærerveiledning** per kapittel i `plan/laerer/`: mål, kompetansemål i LK20, tidsbruk, vanlige feil og forslag til oppgaver uten maskin.
* **Gjennomgang** av ferdige kapitler fra testtranskriptet: uklar tekst, for store sprang mellom steg, hint som avslører for mye. Skrives i `plan/gjennomgang/`.

Gemini rører aldri filer utenfor `plan/manus/`, `plan/laerer/` og `plan/gjennomgang/`. Dermed kan begge jobbe samtidig uten konflikter.

### Samlebånd

Arbeidet går i to spor som forskyves med ett kapittel:

| Runde | Claude | Gemini |
| --- | --- | --- |
| 1 | Tekniske justeringer og kapittel 13 | Manus 14 |
| 2 | Kapittel 14 fra manus | Manus 18, gjennomgang av 13 |
| 3 | Kapittel 18, forside og lærerside | Manus 19, lærerveiledning 13 og 14 |
| 4 | Kapittel 19 | Manus 15, lærerveiledning 18 og 19 |
| 5 | Kapittel 15 | Manus 16 |
| 6 | Kapittel 16 | Manus 17 |
| 7 | Kapittel 17 | Manus 20 |
| 8 | Kapittel 20 | Lærerveiledning for resten |

Gemini kan starte på manus 14 med en gang, siden malen har et eget eksempel. Manus 14 justeres når kapittel 13 er ferdig, hvis tonen eller nivået avviker.

## Arbeidsflyt per kapittel

1. Gemini skriver manus etter malen og kjører alle løsninger og tester med `python` før levering.
2. Claude leser manus og skriver tilbakemelding hvis noe må endres før koding.
3. Claude gjør manus om til en kapittelfil i `core/chapters/`.
4. Claude kjører `./scripts/generate.sh`. Stegtestene oppdaterer `tests/golden_files/no/test_transcript.json`.
5. Claude tester kapitlet i nettleseren med `scripts/nettlesertest/`: alle steg, hint, Parsons og forutsigelse av utskrift. Nye øvinger med minst fire linjer i fasiten (fem for funksjoner) får `parsons_solution = True`.
6. Gemini går gjennom det ferdige kapitlet og skriver lærerveiledningen.

## Endringer på nettsidene

* **Forsiden:** innholdsoversikten deles i «Nybegynner» og «Viderekommende». Teksten «12 kapitler» endres.
* **For lærere:** ny del 4 i progresjonen, og en egen boks som viser hvilke kapitler som passer til hvilke fag (matematikk 1T, R1, S1, naturfag, IT, valgfag programmering).
* **Kurset:** innholdsoversikten får en overskrift før kapittel 13. Fremgangen lagres som før, siden nye sider bare legges til.

## Rekkefølge og milepæler

Status: milepæl 1, 2 og 3 er ferdige og publisert. Kapittel 13 til 20 ligger i `core/chapters/`, og alle kapitlene i planen er skrevet. Milepæl 5 er ferdig. Forsiden er delt i nivåene Nybegynner og Viderekommende, etter mønster fra eksamenstreningen (hjelpehefte-norsk-eksamen). Milepæl 4 er ferdig: lærersiden har del 4 og 5 i progresjonen og en tabell over kapitler etter fag, med lenker rett til sidene i kurset.

**Endring i arbeidsdelingen:** Gemini er ikke lenger med. Claude skriver resten av kapitlene alene, direkte som kapittelfiler, uten manus. Bruk kapittel 14 og klassen `Oving` i `core/text.py` som mønster, og følg reglene i `plan/manus/MAL.md` (frø for tilfeldige tall, import under gitte variabler, ingen uendelige løkker i typiske feil).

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

1. Skal viderekommende være en egen inngang på forsiden, eller bare en fortsettelse i samme liste?
2. Skal kapittel 18 og 19 merkes med fag og trinn, slik at lærere kan lenke rett dit? Valgt: ja. Forsiden merker kapitlene med fag, og lærersiden lenker til hver side.
3. Er klasser (kapittel 20) nødvendig for målgruppen, eller er et større prosjekt bedre bruk av tiden? Valgt: begge. Kapittel 20 har tre sider om klasser og en side med quizprosjektet.
