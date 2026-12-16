# Mal for kapittelmanus

Hvert kapittel er én fil. Et kapittel har 3 til 6 sider, og hver side har 4 til 10 steg. Malen under må følges nøyaktig, slik at manus kan gjøres om til kode uten tolkning.

Det finnes tre typer steg:

| Type | Hva eleven gjør | Hva sjekken gjør |
| --- | --- | --- |
| **Kjør** | Kjører et ferdig program eller uttrykk fra teksten | Sjekker at koden er lik. Eleven gjetter utskriften først |
| **Øving** | Skriver egen kode som løser en oppgave | Kjører elevens kode med testene og sammenligner utskrift eller returverdi |
| **Annet** | Noe som ikke passer over, for eksempel å fremprovosere en feil | Beskrives med ord |

## Oppbygning

````markdown
# Kapittel NN: Tittel

Kort beskrivelse av kapitlet til innholdsoversikten (én setning).

## Side: Tittel på siden

### Steg: kort_navn_med_understrek
Type: Kjør | Øving | Annet
Kilde: skall | editor

Tekst:
Det eleven leser. Markdown er lov. Kode i teksten står i `backticks`.

Kode:
```python
programmet eleven skal kjøre (Kjør) eller fasiten (Øving)
```

Gale svaralternativer: (bare for Kjør, 2 til 4 stykker)
```
en sannsynlig, men feil utskrift
```
```
en annen feil utskrift
```

Krav: (bare for Øving) Én setning om hva programmet skal gjøre.

Tester: (bare for Øving)
| Inndata | Forventet utskrift |
| --- | --- |
| ... | ... |

Hint: (bare for Øving)
1. Lite puff.
2. ...
3. Nesten fasit.

Typiske feil: (valgfritt)
- Feil kode:
  ```python
  ...
  ```
  Melding: Det eleven får se, uten å gi bort løsningen.

### Steg: neste_steg
...

Sluttekst for siden:
Kort tekst som vises når siste steg er løst.
````

## Forklaring av feltene

* **Kilde:** `skall` for én linje som kjøres i skallet, `editor` for program over flere linjer.
* **Kode i Øving:** fasiten. Gi den som et helt program, eller som en funksjon hvis eleven skal skrive en funksjon. Skriv da `Funksjon: navn` på egen linje over koden.
* **Tester:** for programmer er inndata det brukeren skriver i `input()`, én linje per kall, skilt med `/`. For funksjoner er inndata argumentene, og utskriften er returverdien.
* **Tester med `random`:** skriv `Frø: 42` over tabellen og oppgi bare inndata. Sjekken setter samme frø før fasiten og elevens kode kjøres og sammenligner svarene, så forventet utskrift regnes ut automatisk. Oppgaveteksten må si hvilken funksjon eleven skal bruke, for eksempel `random.randint(1, 6)`, ellers trekker eleven andre tall enn fasiten.
* **Import i programoppgaver:** når eleven får gitte variabler, må koden starte med dem. Importlinjer kan likevel stå øverst, over variablene, og det er der de skal stå.
* **Uendelige løkker:** lag ikke typiske feil som gir en løkke som aldri stopper. De kan ikke testes.
* **Typiske feil:** konkrete gale programmer som mange elever vil skrive, med en kort melding som peker i riktig retning.

## Eksempel

````markdown
# Kapittel 14: Moduler og tilfeldige tall

Bruk ferdige verktøy fra Pythons standardbibliotek, kast terninger og regn med kvadratrøtter.

## Side: Å importere en modul

### Steg: forste_import
Type: Kjør
Kilde: editor

Tekst:
Python har mange ferdige verktøy som ligger i *moduler*. For å bruke en modul må du først importere den. Kjør dette programmet:

Kode:
```python
import math

print(math.sqrt(16))
```

Gale svaralternativer:
```
4
```
```
256
```

### Steg: hypotenus
Type: Øving
Kilde: editor

Tekst:
Variablene `a` og `b` er lengdene av katetene i en rettvinklet trekant. Skriv et program som regner ut og skriver ut lengden av hypotenusen, rundet av til to desimaler.

For eksempel skal `a = 3` og `b = 4` gi:

    5.0

Kode:
```python
a = 3
b = 4
import math
print(round(math.sqrt(a ** 2 + b ** 2), 2))
```

Krav: Programmet skal skrive ut hypotenusen for gitte verdier av `a` og `b`, rundet av til to desimaler.

Tester:
| Inndata | Forventet utskrift |
| --- | --- |
| a = 3, b = 4 | 5.0 |
| a = 1, b = 1 | 1.41 |
| a = 5, b = 12 | 13.0 |

Hint:
1. Husk Pytagoras: hypotenusen i andre er summen av katetene i andre.
2. Du kan opphøye et tall i andre med `**`.
3. Først regner du ut `a ** 2 + b ** 2`.
4. Kvadratroten finner du med en funksjon i `math`.
5. Bruk `math.sqrt(...)` på summen.
6. Til slutt runder du av med `round(..., 2)`.

Typiske feil:
- Feil kode:
  ```python
  a = 3
  b = 4
  import math
  print(round(math.sqrt(a + b) ** 2, 2))
  ```
  Melding: Pass på rekkefølgen. Hvert katet skal opphøyes i andre før du legger dem sammen.

Sluttekst for siden:
Bra! Nå kan du hente verktøy fra en modul. Neste side handler om tilfeldige tall.
````
