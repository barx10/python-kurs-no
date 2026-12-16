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

1. **Kapitteltittel.** `load_chapters()` lager tittelen fra filnavnet (`c13_mer_om_lokker` blir «Mer Om Lokker»). Vi legger til en måte å sette tittelen i selve kapittelfilen, for eksempel en variabel `KAPITTELTITTEL` i modulen.
2. **`generate_po_file`.** Skriptet tar med alle kapitler. De nye oppføringene havner i `.po`-filen med norsk som «original». Vi må sjekke at det ikke ødelegger bygget, og at `sjekk_oversettelse.py` ikke melder dem som uoversatt.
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

## Arbeidsflyt per kapittel

1. Skisse: sider, steg og øvinger i en kort liste. Godkjennes før koding.
2. Skriv kapittelfilen i `core/chapters/`.
3. Kjør `./scripts/generate.sh`. Stegtestene oppdaterer `tests/golden_files/no/test_transcript.json`.
4. Gå gjennom transkriptet og sjekk at hver løsning gir riktig svar og at vanlige feil gir gode meldinger.
5. Test kapitlet i nettleseren: hint, Parsons, forutsigelse av utskrift.
6. Oppdater forsiden og lærersiden.

## Endringer på nettsidene

* **Forsiden:** innholdsoversikten deles i «Nybegynner» og «Viderekommende». Teksten «12 kapitler» endres.
* **For lærere:** ny del 4 i progresjonen, og en egen boks som viser hvilke kapitler som passer til hvilke fag (matematikk 1T, R1, S1, naturfag, IT, valgfag programmering).
* **Kurset:** innholdsoversikten får en overskrift før kapittel 13. Fremgangen lagres som før, siden nye sider bare legges til.

## Rekkefølge og milepæler

| Milepæl | Innhold | Hvorfor i denne rekkefølgen |
| --- | --- | --- |
| 1 | Tekniske justeringer (tittel, `.po`, tester) | Må på plass før noe innhold skrives |
| 2 | Kapittel 13 som pilot | Lite risiko, tetter det største hullet, prøver arbeidsflyten |
| 3 | Kapittel 14 | Prøver ut sjekker med tilfeldige tall |
| 4 | Forside og lærerside | Viderekommende del blir synlig |
| 5 | Kapittel 18 og 19 | Størst verdi for norske mattelærere |
| 6 | Kapittel 15, 16 og 17 | Fyller ut grunnlaget |
| 7 | Kapittel 20 | Avslutning |

Kapittel 18 og 19 bygger på 13 og 14, men ikke på 15 til 17. De kan derfor komme før.

## Åpne spørsmål

1. Skal viderekommende være en egen inngang på forsiden, eller bare en fortsettelse i samme liste?
2. Skal kapittel 18 og 19 merkes med fag og trinn, slik at lærere kan lenke rett dit?
3. Er klasser (kapittel 20) nødvendig for målgruppen, eller er et større prosjekt bedre bruk av tiden?
