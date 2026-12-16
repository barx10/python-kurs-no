# Oppdrag: lærerveiledninger for kapittel 13 til 20

Du skal skrive én lærerveiledning for hvert av kapitlene 13 til 20 i Python-kurset. Veiledningene er for lærere på ungdomstrinnet og i videregående skole som bruker kurset i undervisningen. Les hele dette oppdraget før du begynner.

## Om kurset

Python-kurset er et gratis, interaktivt kurs på bokmål som kjører i nettleseren. Det bygger på futurecoder. Kapittel 1 til 12 er nivået *Nybegynner*. Kapittel 13 til 20 er nivået *Viderekommende* og er skrevet på norsk fra start. Eleven skriver kode i en editor, kjører den og får tilbakemelding. På hver øving kan eleven be om hint, løse en Parsons-oppgave (sortere blandede linjer) eller avdekke løsningen bit for bit.

## Filer du skal lese først

1. `plan/viderekommende.md`: planen for kapittel 13 til 20, med mål for hvert kapittel.
2. `plan/gjennomgang/c13-c20.md`: gjennomgangen av kapitlene, med kjente svakheter.
3. `core/chapters/c13_mer_om_lokker.py` til `core/chapters/c20_klasser_og_prosjekt.py`: selve kapitlene. Hver `class ...(Page)` er en side. Hver indre klasse er et steg. Teksten eleven ser, står i docstringen. `hints` er hintene. `solution` er fasiten. Indre klasser med `MessageStep` er *typiske feil*: en gal fasit og meldingen eleven får når koden gjør den feilen. `predicted_output_choices` er svaralternativene på «Hva tror du resultatet blir?».
4. `homepage/for-laerere/index.html`: lærersiden, særlig tabellen «Kapitler etter fag».
5. `oversettelse/ORDLISTE.md`: begrepene kurset bruker. Bruk de samme ordene.

Kapittel 1 til 12 trenger du bare å slå opp i når du vil vite hva eleven allerede kan (`core/chapters/c01_...` til `c12_...`, engelsk kildetekst, norsk tekst i `translations/locales/no/LC_MESSAGES/futurecoder.po`).

## Hva du skal levere

Åtte filer: `plan/laerer/c13.md`, `plan/laerer/c14.md` og så videre til `plan/laerer/c20.md`.

Hver fil starter med en overskrift på formen `# Kapittel 13: Mer om løkker`, med samme tittel som `TITTEL` i kapittelfilen. Deretter kommer disse seksjonene i denne rekkefølgen, med nøyaktig disse overskriftene:

### `## Kort om kapitlet`
To til fire setninger: hva kapitlet handler om, og hva eleven bør kunne fra før. Nevn hvilke tidligere kapitler det bygger på.

### `## Sider i kapitlet`
En tabell med kolonnene *Side*, *Innhold* og *Antall steg*. Én rad per side, i samme rekkefølge som i kapittelfilen. *Side* er sidetittelen. Tell stegene ved å telle de indre stegklassene i siden, uten `MessageStep`-klassene og uten `final_text`. Legg ved en lenke til siden i kurset på formen `/course/#Klassenavn`, for eksempel `[Introduksjon til while-løkker](/course/#IntroduksjonTilWhileLokker)`.

### `## Mål`
Tre til seks punkter på formen «Eleven kan ...». Målene skal gjelde det kapitlet faktisk øver på, ikke mer.

### `## Kompetansemål i LK20`
De kompetansemålene kapitlet støtter, gruppert etter fag og trinn. **Hent ordlyden fra udir.no og gjengi den ordrett.** Oppgi læreplankoden (for eksempel `MAT01-05`) og en lenke til læreplanen. Ikke dikt opp mål eller koder, og ikke omskriv ordlyden. Hvis du ikke får slått opp et mål, skriv `[må sjekkes]` i stedet for å gjette.

Aktuelle fag: matematikk 8 til 10, matematikk 1T, matematikk R1, matematikk S1, naturfag (vg1), informasjonsteknologi 1 og 2, programmering og modellering X, og valgfaget programmering. Ta bare med fag der kapitlet virkelig passer. Se tabellen på lærersiden. Etter hvert mål skriver du én setning om *hvordan* kapitlet støtter det, med henvisning til en side eller øving.

### `## Tidsbruk`
Et anslag i skoletimer à 45 minutter, med et spenn (for eksempel «2 til 3 skoletimer»). Gi også et anslag per side. Regn omtrent 2 minutter per steg uten oppgave og 5 til 10 minutter per øving, og legg til tid for samtale i klassen. Si at raske elever bruker kortere tid.

### `## Vanlige feil`
Fem til åtte feil elevene typisk gjør i kapitlet. Bruk de typiske feilene i kapittelfilen (`MessageStep`-klassene) som utgangspunkt, og legg til feil du forventer ut fra stoffet. For hver feil:

- **Hva eleven gjør**, gjerne med et kort kodeeksempel.
- **Hvorfor det skjer**: misforståelsen bak.
- **Hvordan læreren kan hjelpe**: et spørsmål læreren kan stille i stedet for å gi svaret.

### `## Uten maskin`
To oppgaver til tavle eller papir. Den ene skal være «les koden og si hva som skrives ut». Den andre skal kreve at eleven skriver eller ordner kode selv. Gi fasit under hver oppgave.

### `## Utvidelser`
Tre oppgaver for elever som blir raskt ferdige, ordnet fra lett til vanskelig. Bruk bare det eleven har lært til og med dette kapitlet. Gi en kort løsningsskisse for hver.

### `## Til læreren`
Valgfri. Maks fem punkter med praktiske råd, for eksempel om tilfeldige tall og frø, om svakheter nevnt i gjennomgangen, eller om hvilke sider som egner seg for felles gjennomgang på tavla.

## Regler for språket

1. Skriv godt, korrekt bokmål. Ingen engelske ord der et norsk ord finnes. Fagord fra Python (`while`, `break`, `return`, navn på funksjoner) står i kodeformat.
2. **Ikke bruk tankestreker** (– eller —). Bruk komma, punktum eller kolon. Bindestrek i sammensatte ord som `for`-løkke er greit.
3. Bruk begrepene i `oversettelse/ORDLISTE.md` og i kapitlene: *liste*, *ordbok*, *funksjon*, *hint*, *øving*, *steg*, *skallet*, *editoren*.
4. Skriv kort og konkret. Ingen innledende fraser, ingen oppsummering til slutt, ingen honnørord som «spennende» eller «engasjerende».
5. Kodeeksempler skal være gyldig Python og bruke norske variabelnavn uten æ, ø og å, som i kapitlene.

## Regler for arbeidet

1. **Endre bare filer i `plan/laerer/`.** Ikke rør kapittelfilene, nettsidene, testene eller noe annet. Finner du en feil i et kapittel, noterer du den i `plan/laerer/funn.md` med kapittel, side, steg og hva som er galt.
2. Jobb på en egen gren fra `main`, for eksempel `laerer/veiledninger`. Commit etter hvert ferdige kapittel, med meldingen `Lærerveiledning for kapittel NN`.
3. **Kjør all kode du skriver.** Hver oppgave i «Uten maskin» og «Utvidelser» skal kjøres med `python3`, og fasiten skal være den faktiske utskriften. Lim aldri inn en utskrift du ikke har sett.
4. Sjekk hvert faktum om kurset mot kapittelfilen: sidetitler, antall steg, navn på øvinger og hva hintene sier.
5. Når alle åtte filene er ferdige, kjør disse sjekkene og rett det de finner:
   - `grep -n '[–—]' plan/laerer/c*.md plan/laerer/funn.md` skal ikke gi treff.
   - Alle lenker på formen `/course/#Navn` skal svare til en `class Navn(Page)` i kapittelfilen.
   - Ingen `[må sjekkes]` skal stå igjen uten at det står i oppsummeringen din.
6. Lever med en pull-forespørsel mot `main` med tittelen «Lærerveiledninger for kapittel 13 til 20». Beskriv hva som er gjort, hvilke kompetansemål du ikke fikk sjekket, og hva som står i `funn.md`.

## Mønster

Slik kan starten av `c13.md` se ut. Følg formen, ikke innholdet ordrett:

```markdown
# Kapittel 13: Mer om løkker

## Kort om kapitlet

Kapitlet innfører `while`-løkker, `break` og `continue`, og verktøyene `enumerate` og `zip`. Eleven bør ha fullført kapittel 1 til 12, særlig kapittel 4 om `for`-løkker og kapittel 9 om funksjoner.

## Sider i kapitlet

| Side | Innhold | Antall steg |
| --- | --- | --- |
| [Introduksjon til while-løkker](/course/#IntroduksjonTilWhileLokker) | `while` med en betingelse, nedtelling og doblinger | 3 |
```

Claude gjør resten av arbeidet i repoet parallelt, men utenfor `plan/laerer/`. Det blir derfor ingen konflikter.
