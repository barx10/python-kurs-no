# Kapittel 14: Moduler og tilfeldige tall

Bruk ferdige verktøy fra Pythons standardbibliotek, kast terninger og regn med kvadratrøtter.

## Side: Å importere en modul

### Steg: forste_import

Type: Kjør

Kilde: editor

Tekst:

Python har mange ferdige verktøy som ligger samlet i *moduler* i standardbiblioteket. En modul er som en verktøykasse med ferdige funksjoner og verdier du kan bruke i programmene dine.

For å bruke en modul må du først hente den inn med `import`. Modulen `math` inneholder matematiske verktøy, blant annet funksjonen `sqrt` som finner kvadratroten av et tall.

Når du importerer en modul på denne måten, skriver du modulnavnet, et punktum og funksjonsnavnet, altså `math.sqrt(16)`. Kjør dette programmet:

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

```
8.0
```

### Steg: fra_modul_import

Type: Kjør

Kilde: editor

Tekst:

Legg merke til at `math.sqrt(16)` ga flyttallet `4.0`, ikke heltallet `4`. `math.sqrt` returnerer alltid et flyttall.

Hvis du bare trenger én bestemt funksjon fra en modul, kan du importere den direkte med `from ... import ...`. Da slipper du å skrive modulnavnet foran hver gang du kaller funksjonen.

Kjør dette programmet:

Kode:

```python
from math import sqrt
print(sqrt(25))
```

Gale svaralternativer:

```
5
```

```
625
```

```
12.5
```

### Steg: glemt_modulnavn

Type: Annet

Kilde: editor

Tekst:

Det er viktig å skille mellom `import math` og `from math import sqrt`.

Når du bare skriver `import math`, kjenner Python navnet `math`, men ikke `sqrt` alene. Prøv å kjøre programmet under for å se feilmeldingen du får:

Kode:

```python
import math
print(sqrt(16))
```

Krav til sjekk: Sjekk at eleven kjører programmet over (lik kode som vist) og får `NameError`, uten forutsigelse av utskrift.

### Steg: avrunde_med_round

Type: Kjør

Kilde: editor

Tekst:

Der fikk du `NameError: name 'sqrt' is not defined`. Hvis du støter på den feilen senere, sjekk om du mangler `math.` foran funksjonsnavnet eller glemte å importere funksjonen.

Når vi tar kvadratroten av et tall som `2`, får vi et flyttall med mange desimaler (`1.4142135623730951`). Python har en innebygd funksjon som heter `round` for å runde av tall. Siden `round` er innebygd, trenger du ikke å importere den.

`round(tall, 2)` runder av til to desimaler. Hvis du utelater det andre argumentet og bare skriver `round(tall)`, rundes tallet av til nærmeste heltall.

Kjør dette programmet:

Kode:

```python
import math
rot = math.sqrt(2)
print(round(rot, 2))
print(round(rot))
```

Gale svaralternativer:

```
1.4
1
```

```
1.41
1.0
```

```
1.42
2
```

### Steg: sidelengde_i_kvadrat

Type: Øving

Kilde: editor

Tekst:

Hvis du kjenner arealet av et kvadrat, finner du sidelengden ved å ta kvadratroten av arealet.

Skriv en funksjon `sidelengde(areal)` som returnerer sidelengden av et kvadrat med areal `areal`, rundet av til to desimaler.

For eksempel skal `sidelengde(2)` returnere `1.41`, og `sidelengde(16)` skal returnere `4.0`.

Kode:

Funksjon: sidelengde

```python
from math import sqrt
def sidelengde(areal):
    return round(sqrt(areal), 2)
```

Krav: Funksjonen `sidelengde(areal)` skal returnere kvadratroten av `areal`, rundet av til to desimaler.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| areal = 16 | 4.0 |
| areal = 25 | 5.0 |
| areal = 2 | 1.41 |
| areal = 10 | 3.16 |

Hint:

1. Du må importere `math` eller hente `sqrt` fra `math` øverst i programmet.
2. Start funksjonen med `def sidelengde(areal):`.
3. Inni funksjonen skal du ta kvadratroten av `areal`.
4. Bruk `math.sqrt(areal)` (eller `sqrt(areal)` hvis du brukte `from math import sqrt`).
5. Rund av resultatet til to desimaler med `round(..., 2)`.
6. Husk at funksjonen skal bruke `return`, ikke `print`.

Typiske feil:

- Feil kode:

  ```python
  import math
  def sidelengde(areal):
      print(round(math.sqrt(areal), 2))
  ```

  Melding: Funksjonen din skriver ut svaret med `print`, men oppgaven ber om at den returnerer verdien med `return`.

- Feil kode:

  ```python
  import math
  def sidelengde(areal):
      return math.sqrt(areal)
  ```

  Melding: Husk å runde av svaret til to desimaler med `round(..., 2)`.

### Steg: hypotenus

Type: Øving

Kilde: editor

Tekst:

Variablene `a` og `b` er lengdene av katetene i en rettvinklet trekant. Skriv et program som regner ut og skriver ut lengden av hypotenusen, rundet av til to desimaler.

For å opphøye et tall i andre i Python bruker du `**`. For eksempel er `3 ** 2` lik `9`.

For eksempel skal `a = 3` og `b = 4` gi:

    5.0

Kode:

```python
import math
a = 3
b = 4
print(round(math.sqrt(a ** 2 + b ** 2), 2))
```

Krav: Programmet skal skrive ut hypotenusen for gitte verdier av `a` og `b`, rundet av til to desimaler.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| a = 3, b = 4 | 5.0 |
| a = 1, b = 1 | 1.41 |
| a = 5, b = 12 | 13.0 |
| a = 2, b = 3 | 3.61 |

Hint:

1. Husk Pytagoras: hypotenusen i andre er summen av katetene i andre.
2. Du kan opphøye et tall i andre med `**` (eller gange tallet med seg selv).
3. Først regner du ut `a ** 2 + b ** 2`.
4. Kvadratroten finner du med en funksjon i modulen `math`.
5. Bruk `math.sqrt(...)` på summen `a ** 2 + b ** 2`.
6. Til slutt runder du av resultatet til to desimaler med `round(..., 2)` og skriver det ut med `print`.

Typiske feil:

- Feil kode:

  ```python
  import math
  a = 3
  b = 4
  print(round(math.sqrt(a + b) ** 2, 2))
  ```

  Melding: Pass på rekkefølgen. Hvert katet skal opphøyes i andre før du legger dem sammen og tar kvadratroten.

- Feil kode:

  ```python
  import math
  a = 3
  b = 4
  print(math.sqrt(a ** 2 + b ** 2))
  ```

  Melding: Husk å runde av resultatet til to desimaler med `round(..., 2)`.

Sluttekst for siden:

Bra! Nå kan du hente verktøy fra en modul og runde av svar. Neste side handler om tilfeldige tall.

## Side: Tilfeldige tall med random

### Steg: forste_terningkast

Type: Annet

Kilde: editor

Tekst:

I spill, simuleringer og trekninger trenger vi ofte tilfeldige tall. Python har modulen `random` til dette.

Funksjonen `random.randint(a, b)` returnerer et tilfeldig heltall fra og med `a` til og med `b`. Legg merke til at *begge* endepunktene er med, i motsetning til `range(1, 6)` som stopper på `5`.

Kjør programmet under et par ganger og se at du får forskjellige terningkast:

Kode:

```python
import random
terning = random.randint(1, 6)
print(terning)
```

Krav til sjekk: Sjekk at koden er lik (som Kjør), men uten forutsigelse av utskrift siden resultatet er tilfeldig.

### Steg: fast_fro

Type: Kjør

Kilde: editor

Tekst:

Tilfeldige tall i en datamaskin er ikke helt tilfeldige. De regnes ut fra en startverdi som kalles et *frø* (`seed`). Vanligvis velger Python et nytt frø automatisk, slik at du får nye tall hver gang.

Når vi feilsøker eller tester et program, er det derimot nyttig å få nøyaktig de samme «tilfeldige» tallene hver gang. Da setter vi frøet selv med `random.seed(42)` (tallet kan være et hvilket som helst heltall).

Hva tror du programmet under skriver ut?

Kode:

```python
import random
random.seed(42)
forste = random.randint(1, 6)
random.seed(42)
andre = random.randint(1, 6)
print(forste == andre)
```

Gale svaralternativer:

```
False
```

```
6
```

```
42
```

### Steg: tilfeldig_intervall

Type: Annet

Kilde: editor

Tekst:

Riktig! Når du setter samme frø på nytt, begynner tallrekken forfra igjen, så `forste` og `andre` blir helt like.

`random.randint` fungerer for alle heltallsintervaller, også med større tall eller negative tall. Du kan også bruke `from random import randint` når du vil skrive kortere kode.

Kjør programmet under for å se et tilfeldig tall mellom 10 og 20, og et tilfeldig tall mellom -5 og 5:

Kode:

```python
from random import randint
print(randint(10, 20))
print(randint(-5, 5))
```

Krav til sjekk: Sjekk at koden er lik (som Kjør), men uten forutsigelse av utskrift siden resultatet er tilfeldig.

### Steg: kast_terninger

Type: Øving

Kilde: editor

Tekst:

Nå skal du lage din egen terningfunksjon.

Skriv en funksjon `kast_terninger(antall)` som kaster en vanlig sekssidet terning `antall` ganger, og returnerer en liste med alle resultatene.

For eksempel kan `kast_terninger(4)` returnere `[3, 6, 1, 6]`, men tallene skal være tilfeldige. Hvis `antall` er `0`, skal funksjonen returnere en tom liste `[]`.

Kode:

Funksjon: kast_terninger

```python
import random
def kast_terninger(antall):
    kast = []
    for _ in range(antall):
        kast.append(random.randint(1, 6))
    return kast
```

Krav: Funksjonen `kast_terninger(antall)` skal returnere en liste med `antall` tilfeldige heltall fra 1 til 6.

Tester:

Egenskaper som skal testes:

- `kast_terninger(0)` returnerer `[]`.

- `kast_terninger(5)` returnerer en liste med lengde `5`.

- Alle verdier i den returnerte listen er heltall mellom `1` og `6` (til og med).

- Når `kast_terninger(200)` kalles, finnes både `1` og `6` i listen (sikrer at begge endepunktene er med).

- To kall til `kast_terninger(20)` gir ikke identisk resultat hver gang.

Hint:

1. Importer `random` øverst i programmet.
2. Start funksjonen med `def kast_terninger(antall):` og lag en tom liste for resultatene, for eksempel `kast = []`.
3. Bruk en `for`-løkke med `range(antall)` for å gjenta like mange ganger som `antall`.
4. Inni løkken kaster du terningen én gang med `random.randint(1, 6)`.
5. Legg hvert terningkast til i listen med metoden `.append(...)`.
6. Returner listen med `return` etter at løkken er ferdig (pass på innrykket).

Typiske feil:

- Feil kode:

  ```python
  import random
  def kast_terninger(antall):
      kast = []
      for _ in range(antall):
          kast.append(random.randint(1, 5))
      return kast
  ```

  Melding: Husk at i `random.randint(a, b)` er det øverste tallet med. En vanlig terning går fra 1 til 6.

- Feil kode:

  ```python
  import random
  def kast_terninger(antall):
      kast = []
      for _ in range(antall):
          kast.append(random.randint(1, 6))
          return kast
  ```

  Melding: Pass på innrykket til `return`. Nå stopper funksjonen etter bare ett kast.

### Steg: tell_seksere

Type: Øving

Kilde: editor

Tekst:

Hvor mange seksere får du hvis du kaster en terning mange ganger?

Skriv en funksjon `tell_seksere(antall_kast)` som kaster en sekssidet terning `antall_kast` ganger med `random.randint(1, 6)` og returnerer hvor mange av kastene som ble `6`.

Ikke kall `random.seed` inni funksjonen din. Testene setter frøet selv før de kaller funksjonen.

Kode:

Funksjon: tell_seksere

```python
import random
def tell_seksere(antall_kast):
    seksere = 0
    for _ in range(antall_kast):
        if random.randint(1, 6) == 6:
            seksere += 1
    return seksere
```

Krav: Funksjonen `tell_seksere(antall_kast)` skal kaste en terning `antall_kast` ganger og returnere antall seksere.

Tester:

Frø: 42 (settes med `random.seed(42)` før hvert testkall)

| Inndata | Forventet utskrift |
| --- | --- |
| antall_kast = 10 | 3 |
| antall_kast = 20 | 5 |
| antall_kast = 100 | 20 |
| antall_kast = 0 | 0 |

Hint:

1. Du trenger en teller-variabel som starter på `0`, for eksempel `seksere = 0`.
2. Lag en `for`-løkke som kjører `antall_kast` ganger med `range(antall_kast)`.
3. Inni løkken trekker du ett terningkast med `random.randint(1, 6)`.
4. Sjekk med en `if`-setning om kastet er lik `6`.
5. Hvis kastet er `6`, øker du telleren med `1`.
6. Etter løkken returnerer du telleren med `return`.

Typiske feil:

- Feil kode:

  ```python
  import random
  def tell_seksere(antall_kast):
      random.seed(42)
      seksere = 0
      for _ in range(antall_kast):
          if random.randint(1, 6) == 6:
              seksere += 1
      return seksere
  ```

  Melding: Ikke sett `random.seed` inni funksjonen. Da blir funksjonen alltid lik, også når den brukes utenfor testene.

### Steg: kast_til_sekser

Type: Øving

Kilde: editor

Tekst:

I noen brettspill må du kaste terningen helt til du får en sekser. Her vet vi ikke på forhånd hvor mange kast det tar, så en `while`-løkke passer godt.

Skriv en funksjon `kast_til_sekser()` uten parametere. Funksjonen skal kaste en sekssidet terning helt til den får `6`, og returnere antall kast det tok (inkludert kastet som ga `6`).

Hvis første kast blir `6`, skal funksjonen returnere `1`.

Kode:

Funksjon: kast_til_sekser

```python
import random
def kast_til_sekser():
    antall = 0
    terning = 0
    while terning != 6:
        terning = random.randint(1, 6)
        antall += 1
    return antall
```

Krav: Funksjonen `kast_til_sekser()` skal kaste terningen til den viser `6` og returnere hvor mange kast det tok.

Tester:

Egenskaper som skal testes:

- Returverdien er alltid et heltall som er minst `1`.

- Ved `300` kall gir funksjonen ulike resultater, minst ett resultat er `1` og minst ett resultat er større enn `6`.

- Gjennomsnittet over `300` kall ligger mellom `4.0` og `8.5` (forventet verdi er `6.0`).

Hint:

1. Funksjonen tar ingen parametere, så første linje blir `def kast_til_sekser():`.
2. Lag en teller `antall = 0` før løkken starter.
3. Du kan enten sette `terning = 0` og bruke `while terning != 6:`, eller bruke `while True:` og `break` når du får `6`.
4. Inni løkken henter du et nytt terningkast med `random.randint(1, 6)`.
5. Husk å øke `antall` med `1` for hvert kast inni løkken.
6. Når løkken er ferdig (fordi `terning` ble `6`), returnerer du `antall`.

Typiske feil:

- Feil kode:

  ```python
  import random
  def kast_til_sekser():
      antall = 0
      terning = random.randint(1, 6)
      while terning != 6:
          terning = random.randint(1, 6)
          antall += 1
      return antall
  ```

  Melding: Her teller du ikke med det aller første kastet. Hva returnerer funksjonen hvis første kast blir `6`?

- Feil kode:

  ```python
  import random
  def kast_til_sekser():
      antall = 0
      terning = random.randint(1, 6)
      while terning != 6:
          antall += 1
      return antall
  ```

  Melding: Pass på uendelig løkke! Du må kaste terningen på nytt inni `while`-løkken.

Sluttekst for siden:

Flott jobbet! Du kan nå simulere tilfeldige hendelser med `random.randint` og bruke både `for`-løkker og `while`-løkker sammen med terningkast. På neste side skal vi velge tilfeldige elementer fra lister.

## Side: Tilfeldige valg og stokking

### Steg: velg_tilfeldig_element

Type: Annet

Kilde: editor

Tekst:

Ofte har vi allerede en liste med alternativer, og vil trekke ett tilfeldig element fra listen. Til det bruker vi funksjonen `random.choice(liste)`.

Kjør programmet under et par ganger for å trekke en tilfeldig elev fra listen:

Kode:

```python
import random
elever = ["Nora", "Emil", "Sara", "Lukas"]
valgt = random.choice(elever)
print(valgt)
```

Krav til sjekk: Sjekk at koden er lik (som Kjør), men uten forutsigelse av utskrift siden resultatet er tilfeldig.

### Steg: trekk_elev

Type: Øving

Kilde: editor

Tekst:

En lærer ønsker et lite program som trekker en tilfeldig elev som skal svare på neste spørsmål.

Skriv en funksjon `trekk_elev(elever)` som tar imot en ikke-tom liste med elevnavn, trekker ett tilfeldig navn med `random.choice`, og returnerer strengen `"Neste ut er <navn>!"`.

Hvis funksjonen for eksempel trekker `"Sara"`, skal den returnere `"Neste ut er Sara!"`.

Kode:

Funksjon: trekk_elev

```python
import random
def trekk_elev(elever):
    navn = random.choice(elever)
    return f"Neste ut er {navn}!"
```

Krav: Funksjonen `trekk_elev(elever)` skal trekke et tilfeldig navn fra `elever` og returnere `"Neste ut er <navn>!"`.

Tester:

Egenskaper som skal testes:

- For `elever = ["Nora", "Emil", "Sara", "Lukas"]` er returverdien alltid en streng på formen `"Neste ut er <navn>!"` der `<navn>` finnes i `elever`.

- For en liste med ett element, `["Amina"]`, returneres alltid `"Neste ut er Amina!"`.

- Ved `50` kall på en liste med `4` elever blir minst `2` ulike elever trukket.

- Listen `elever` som sendes inn, blir ikke endret.

Hint:

1. Importer `random` øverst i programmet.
2. Start funksjonen med `def trekk_elev(elever):`.
3. Bruk `random.choice(elever)` for å velge ett tilfeldig navn og lagre det i en variabel, for eksempel `navn`.
4. Sett variabelen inn i en f-streng som starter med `"Neste ut er "` og slutter med `"!"`.
5. Sjekk at stor forbokstav, mellomrom og utropstegn stemmer nøyaktig med `"Neste ut er <navn>!"`.
6. Bruk `return` for å returnere strengen fra funksjonen.

Typiske feil:

- Feil kode:

  ```python
  import random
  def trekk_elev(elever):
      navn = random.choice(elever)
      print(f"Neste ut er {navn}!")
  ```

  Melding: Funksjonen skal returnere strengen med `return`, ikke skrive den ut med `print`.

### Steg: stokk_en_liste

Type: Annet

Kilde: editor

Tekst:

Hva hvis du ikke bare vil trekke én elev, men sette hele klassen i tilfeldig rekkefølge, eller stokke en kortstokk?

Da kan du bruke `random.shuffle(liste)`. Den stokker elementene i listen i tilfeldig rekkefølge.

Kjør programmet under et par ganger og se hvordan rekkefølgen endrer seg:

Kode:

```python
import random
kort = ["A", "K", "D", "J"]
random.shuffle(kort)
print(kort)
```

Krav til sjekk: Sjekk at koden er lik (som Kjør), men uten forutsigelse av utskrift siden resultatet er tilfeldig.

### Steg: shuffle_returnerer_none

Type: Kjør

Kilde: editor

Tekst:

Legg godt merke til én viktig ting med `random.shuffle`: den endrer listen *direkte*, på samme måte som `liste.append(...)`. Den lager ikke en ny liste.

Hva tror du skjer hvis noen prøver å tilordne resultatet av `random.shuffle(tall)` til en variabel? Kjør dette programmet og sjekk:

Kode:

```python
import random
tall = [1, 2, 3, 4]
resultat = random.shuffle(tall)
print(resultat)
```

Gale svaralternativer:

```
[4, 2, 1, 3]
```

```
[1, 2, 3, 4]
```

```
4
```

### Steg: presentasjonsrekkefolge

Type: Øving

Kilde: editor

Tekst:

`random.shuffle` returnerer alltid `None`. Derfor skal du aldri skrive `kort = random.shuffle(kort)`. Skriv bare `random.shuffle(kort)` på en egen linje, og bruk deretter `kort` som vanlig.

Nå skal du lage en funksjon for tilfeldig presentasjonsrekkefølge i klasserommet.

Skriv en funksjon `skriv_rekkefolge(elever)` som stokker listen `elever` og skriver ut hvert navn på en egen linje med nummer foran, fra `1.` og oppover.

For `elever = ["Nora", "Emil", "Sara"]` kan utskriften for eksempel bli:

    1. Sara

    2. Nora

    3. Emil

Kode:

Funksjon: skriv_rekkefolge

```python
import random
def skriv_rekkefolge(elever):
    kopi = list(elever)
    random.shuffle(kopi)
    for indeks, elev in enumerate(kopi):
        print(f"{indeks + 1}. {elev}")
```

Krav: Funksjonen `skriv_rekkefolge(elever)` skal stokke navnene og skrive ut en nummerert liste på formen `1. Navn`.

Tester:

Egenskaper som skal testes:

- For `elever = ["Nora", "Emil", "Sara", "Lukas"]` skrives det ut nøyaktig `4` linjer.

- Linjene starter med `"1. "`, `"2. "`, `"3. "` og `"4. "` i den rekkefølgen.

- Alle navnene i `elever` forekommer nøyaktig én gang i utskriften.

- Ved `20` kall på en liste med `4` elever blir ikke rekkefølgen den samme i alle kallene.

Hint:

1. Importer `random` øverst i programmet.
2. Start funksjonen med `def skriv_rekkefolge(elever):`.
3. Stokk listen med `random.shuffle(...)` på en egen linje (ikke skriv `elever = random.shuffle(elever)`).
4. Hvis du vil unngå å endre den opprinnelige listen, kan du først lage en kopi med `kopi = list(elever)`.
5. Gå gjennom den stokkede listen med `enumerate` (eller med `range(len(...))`).
6. Husk at indekser starter på `0`, mens nummereringen i utskriften skal starte på `1`.
7. Skriv ut nummeret (indeksen pluss 1), et punktum, et mellomrom og elevnavnet med en f-streng.

Typiske feil:

- Feil kode:

  ```python
  import random
  def skriv_rekkefolge(elever):
      elever = random.shuffle(elever)
      for i, elev in enumerate(elever):
          print(f"{i + 1}. {elev}")
  ```

  Melding: `random.shuffle` returnerer `None`. Skriv `random.shuffle(elever)` på egen linje uten `elever =`.

- Feil kode:

  ```python
  import random
  def skriv_rekkefolge(elever):
      random.shuffle(elever)
      for i, elev in enumerate(elever):
          print(f"{i}. {elev}")
  ```

  Melding: Nummereringen skal starte på `1.`, ikke `0.`. Legg til `1` på indeksen.

### Steg: trekk_gruppe

Type: Øving

Kilde: editor

Tekst:

Hvis du skal trekke en gruppe på tre *forskjellige* elever fra klassen, fungerer det dårlig å kalle `random.choice` tre ganger. Da kan den samme eleven bli trukket flere ganger.

En mye bedre metode er å stokke en kopi av listen med `random.shuffle`, og deretter plukke ut de første elementene.

Skriv en funksjon `trekk_gruppe(elever, antall)` som returnerer en ny liste med `antall` tilfeldige, ulike elever fra `elever`. Du kan anta at `antall` ikke er større enn antall elever i listen.

Den opprinnelige listen `elever` skal ikke endres.

Kode:

Funksjon: trekk_gruppe

```python
import random
def trekk_gruppe(elever, antall):
    kopi = list(elever)
    random.shuffle(kopi)
    gruppe = []
    for i in range(antall):
        gruppe.append(kopi[i])
    return gruppe
```

Krav: Funksjonen `trekk_gruppe(elever, antall)` skal returnere en liste med `antall` ulike tilfeldige elever uten å endre `elever`.

Tester:

Egenskaper som skal testes:

- For `elever = ["Nora", "Emil", "Sara", "Lukas", "Amina"]` og `antall = 3` returneres en liste med lengde `3`.

- Alle elementer i den returnerte listen finnes i `elever`, og ingen elev forekommer mer enn én gang.

- For `antall = 0` returneres `[]`.

- Den opprinnelige listen `elever` har nøyaktig samme rekkefølge før og etter kallet.

- Ved `30` kall med `antall = 2` på `5` elever returneres mer enn én kombinasjon.

Hint:

1. Lag først en kopi av listen slik at du ikke endrer `elever`: `kopi = list(elever)`.
2. Stokk kopien med `random.shuffle(kopi)`.
3. Lag en tom liste `gruppe = []` som skal inneholde de trukne elevene.
4. Bruk en `for`-løkke med `range(antall)` for å hente ut de første `antall` elementene fra `kopi`.
5. Inni løkken legger du til `kopi[i]` i `gruppe` med `.append(...)`.
6. Returner `gruppe` etter løkken.

Typiske feil:

- Feil kode:

  ```python
  import random
  def trekk_gruppe(elever, antall):
      gruppe = []
      for _ in range(antall):
          gruppe.append(random.choice(elever))
      return gruppe
  ```

  Melding: Med `random.choice` i en løkke kan samme elev bli trukket flere ganger. Prøv å stokke en kopi av listen med `random.shuffle` i stedet.

- Feil kode:

  ```python
  import random
  def trekk_gruppe(elever, antall):
      random.shuffle(elever)
      gruppe = []
      for i in range(antall):
          gruppe.append(elever[i])
      return gruppe
  ```

  Melding: Her endrer du den opprinnelige listen `elever`. Lag først en kopi med `kopi = list(elever)`.

Sluttekst for siden:

Kjempebra! Nå kan du både trekke enkeltelever med `random.choice` og stokke hele lister med `random.shuffle`. På neste side ser vi nærmere på modulen `math`.

## Side: Matematikk med math

### Steg: konstanten_pi

Type: Kjør

Kilde: editor

Tekst:

En modul inneholder ikke bare funksjoner. Den kan også inneholde ferdige konstanter, altså verdier som ikke endrer seg.

I `math` finner du tallet pi som `math.pi`. Legg merke til at du ikke skriver parenteser `()` etter `math.pi`, fordi det er et tall, ikke en funksjon.

Kjør programmet under:

Kode:

```python
import math
print(math.pi)
print(round(math.pi, 2))
```

Gale svaralternativer:

```
3.14
3.14
```

```
3.14159
3.14
```

```
3.141592653589793
3.15
```

### Steg: sirkel_omkrets

Type: Øving

Kilde: editor

Tekst:

Med `math.pi` slipper du å skrive `3.14` for hånd, og beregningene blir mye mer nøyaktige.

Omkretsen av en sirkel med radius `r` er gitt ved formelen `O = 2 · π · r`.

Skriv en funksjon `sirkel_omkrets(radius)` som regner ut og returnerer omkretsen av en sirkel med gitt `radius`, rundet av til to desimaler.

For eksempel skal `sirkel_omkrets(5)` returnere `31.42`.

Kode:

Funksjon: sirkel_omkrets

```python
import math
def sirkel_omkrets(radius):
    return round(2 * math.pi * radius, 2)
```

Krav: Funksjonen `sirkel_omkrets(radius)` skal returnere omkretsen av sirkelen med `math.pi`, rundet av til to desimaler.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| radius = 1 | 6.28 |
| radius = 5 | 31.42 |
| radius = 0 | 0.0 |
| radius = 2.5 | 15.71 |

Hint:

1. Importer `math` (eller bruk `from math import pi`) øverst i programmet.
2. Start funksjonen med `def sirkel_omkrets(radius):`.
3. Gang sammen `2`, pi fra modulen `math` og `radius`.
4. Husk at `math.pi` er en verdi, så ikke skriv parenteser etter `pi`.
5. Rund av svaret til to desimaler med `round(..., 2)`.
6. Returner det avrundede resultatet med `return`.

Typiske feil:

- Feil kode:

  ```python
  import math
  def sirkel_omkrets(radius):
      return round(2 * 3.14 * radius, 2)
  ```

  Melding: Bruk `math.pi` i stedet for `3.14`, ellers blir avrundingen unøyaktig for større radier.

- Feil kode:

  ```python
  import math
  def sirkel_omkrets(radius):
      return round(2 * math.pi() * radius, 2)
  ```

  Melding: `math.pi` er et tall, ikke en funksjon. Fjern parentesene `()` etter `pi`.

### Steg: sirkel_areal

Type: Øving

Kilde: editor

Tekst:

Arealet av en sirkel med radius `r` er gitt ved formelen `A = π · r²`.

Skriv en funksjon `sirkel_areal(radius)` som returnerer arealet av sirkelen, rundet av til to desimaler.

For eksempel skal `sirkel_areal(3)` returnere `28.27`.

Kode:

Funksjon: sirkel_areal

```python
from math import pi
def sirkel_areal(radius):
    return round(pi * radius ** 2, 2)
```

Krav: Funksjonen `sirkel_areal(radius)` skal returnere arealet av sirkelen med `math.pi`, rundet av til to desimaler.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| radius = 1 | 3.14 |
| radius = 3 | 28.27 |
| radius = 10 | 314.16 |
| radius = 0 | 0.0 |

Hint:

1. Importer `math` eller `pi` fra `math`.
2. Start funksjonen med `def sirkel_areal(radius):`.
3. I Python skriver du `r²` som `radius ** 2` (eller `radius * radius`).
4. Gang `math.pi` med `radius ** 2`.
5. Rund av resultatet til to desimaler med `round(..., 2)`.
6. Returner svaret med `return`.

Typiske feil:

- Feil kode:

  ```python
  import math
  def sirkel_areal(radius):
      return round(math.pi * radius * 2, 2)
  ```

  Melding: `radius * 2` gir det dobbelte av radius, ikke radius i andre. Bruk `radius ** 2`.

- Feil kode:

  ```python
  import math
  def sirkel_areal(radius):
      return round((math.pi * radius) ** 2, 2)
  ```

  Melding: Bare `radius` skal opphøyes i andre, ikke `math.pi`.

### Steg: rund_ned_med_floor

Type: Kjør

Kilde: editor

Tekst:

Noen ganger vil vi ikke runde til *nærmeste* heltall, men alltid runde *ned* til nærmeste heltall. For eksempel: hvis du har penger nok til 3,9 billetter, har du bare råd til 3 hele billetter.

Funksjonen `math.floor(tall)` runder alltid nedover på tallinjen og returnerer et heltall. Merk at for negative tall betyr «nedover» et tall som er enda lenger til venstre på tallinjen, så `-2.1` rundes ned til `-3`.

Kjør dette programmet og sammenlign `math.floor` med `round`:

Kode:

```python
import math
print(math.floor(3.9))
print(round(3.9))
print(math.floor(-2.1))
```

Gale svaralternativer:

```
4
4
-2
```

```
3
4
-2
```

```
3
3
-3
```

### Steg: hele_grupper

Type: Øving

Kilde: editor

Tekst:

En klasse har `antall_elever` elever og skal deles inn i grupper med nøyaktig `gruppestorrelse` elever i hver gruppe.

Skriv en funksjon `antall_grupper(antall_elever, gruppestorrelse)` som returnerer hvor mange *hele* grupper det blir plass til. Eventuelle elever som blir til overs, teller ikke som en hel gruppe.

For eksempel skal `antall_grupper(23, 4)` returnere `5`, fordi `23 / 4` er `5.75`, som bare gir `5` hele grupper.

Kode:

Funksjon: antall_grupper

```python
import math
def antall_grupper(antall_elever, gruppestorrelse):
    return math.floor(antall_elever / gruppestorrelse)
```

Krav: Funksjonen `antall_grupper(antall_elever, gruppestorrelse)` skal returnere antall hele grupper som et heltall.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| antall_elever = 25, gruppestorrelse = 4 | 6 |
| antall_elever = 24, gruppestorrelse = 4 | 6 |
| antall_elever = 23, gruppestorrelse = 4 | 5 |
| antall_elever = 3, gruppestorrelse = 5 | 0 |

Hint:

1. Importer `math` øverst i programmet.
2. Start funksjonen med `def antall_grupper(antall_elever, gruppestorrelse):`.
3. Del `antall_elever` på `gruppestorrelse` med `/`.
4. Resultatet av delingen kan bli et flyttall, for eksempel `5.75`.
5. Bruk `math.floor(...)` for å runde ned til nærmeste hele gruppe.
6. Returner resultatet med `return`.

Typiske feil:

- Feil kode:

  ```python
  def antall_grupper(antall_elever, gruppestorrelse):
      return round(antall_elever / gruppestorrelse)
  ```

  Melding: `round` runder opp når desimalen er 0,5 eller høyere. Med 23 elever og grupper på 4 har vi bare nok til 5 hele grupper, ikke 6. Bruk `math.floor`.

- Feil kode:

  ```python
  def antall_grupper(antall_elever, gruppestorrelse):
      return antall_elever / gruppestorrelse
  ```

  Melding: Funksjonen skal returnere et heltall som bare teller hele grupper. Rund ned med `math.floor`.

Sluttekst for siden:

Bra jobbet! Nå kan du bruke `math.sqrt`, `math.pi` og `math.floor` til geometri og regning. På den siste siden i kapitlet blir du kjent med flere innebygde funksjoner for tall.

## Side: Innebygde funksjoner for tall

### Steg: absoluttverdi_med_abs

Type: Kjør

Kilde: editor

Tekst:

Tidligere i kapitlet møtte du `round`, som er en innebygd funksjon du kan bruke uten `import`. Python har flere slike praktiske tallfunksjoner.

Den første er `abs(tall)`, som finner *absoluttverdien* av et tall, altså avstanden fra tallet til `0`. Negative tall blir positive, mens positive tall og `0` forblir som de er.

Kjør programmet under:

Kode:

```python
print(abs(-7))
print(abs(7))
print(abs(-3.5))
```

Gale svaralternativer:

```
-7
7
-3.5
```

```
7
-7
3.5
```

```
7
7
4
```

### Steg: temperaturforskjell

Type: Øving

Kilde: editor

Tekst:

Når vi vil vite hvor stor temperaturforskjellen er mellom to målinger, ønsker vi alltid et positivt svar (eller `0`), uansett om det ble varmere eller kaldere.

Skriv en funksjon `temp_forskjell(temp1, temp2)` som returnerer forskjellen mellom `temp1` og `temp2` som et ikke-negativt tall, rundet av til én desimal.

For eksempel skal både `temp_forskjell(12, 18)` og `temp_forskjell(18, 12)` returnere `6`, og `temp_forskjell(-4.5, 2.3)` skal returnere `6.8`.

Kode:

Funksjon: temp_forskjell

```python
def temp_forskjell(temp1, temp2):
    return round(abs(temp1 - temp2), 1)
```

Krav: Funksjonen `temp_forskjell(temp1, temp2)` skal returnere den ikke-negative forskjellen mellom to temperaturer, rundet av til én desimal.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| temp1 = 12, temp2 = 18 | 6 |
| temp1 = 18, temp2 = 12 | 6 |
| temp1 = -4.5, temp2 = 2.3 | 6.8 |
| temp1 = -10.0, temp2 = -3.2 | 6.8 |

Hint:

1. Du trenger ikke å importere noe i denne oppgaven, både `abs` og `round` er innebygde.
2. Start funksjonen med `def temp_forskjell(temp1, temp2):`.
3. Regn først ut forskjellen `temp1 - temp2`.
4. Hvis `temp1` er mindre enn `temp2`, blir `temp1 - temp2` negativt. Bruk `abs(...)` for å gjøre svaret positivt.
5. Rund av resultatet til én desimal med `round(..., 1)`.
6. Returner resultatet med `return`.

Typiske feil:

- Feil kode:

  ```python
  def temp_forskjell(temp1, temp2):
      return round(temp1 - temp2, 1)
  ```

  Melding: Forskjellen kan bli negativ hvis `temp1` er lavere enn `temp2`. Bruk `abs` for å få et ikke-negativt tall.

- Feil kode:

  ```python
  def temp_forskjell(temp1, temp2):
      return round(abs(temp1) - abs(temp2), 1)
  ```

  Melding: Pass på hvor du plasserer `abs`. Mellom `-4.5` og `2.3` er avstanden `6.8`, ikke `2.2`. Trekk tallene fra hverandre først, og ta `abs` til slutt.

### Steg: finn_minste_med_min

Type: Kjør

Kilde: editor

Tekst:

En annen innebygd funksjon er `min`, som finner det minste tallet. Du kan enten sende inn flere tall som argumenter skilt med komma, eller sende inn én hel liste med tall.

Kjør programmet under:

Kode:

```python
print(min(12, 4, 9))
temperaturer = [5, -2, 8, 1]
print(min(temperaturer))
```

Gale svaralternativer:

```
12
8
```

```
4
1
```

```
4
-2.0
```

### Steg: finn_storste_med_max

Type: Kjør

Kilde: editor

Tekst:

På samme måte finner den innebygde funksjonen `max` det største tallet. Den fungerer også både med flere argumenter og med en liste.

Kjør programmet under:

Kode:

```python
print(max(12, 4, 9))
poeng = [14, 27, 19, 27]
print(max(poeng))
```

Gale svaralternativer:

```
4
14
```

```
12
19
```

```
9
27
```

### Steg: variasjonsbredde

Type: Øving

Kilde: editor

Tekst:

I statistikk kalles forskjellen mellom den største og den minste verdien i et datasett for *variasjonsbredde*.

Skriv en funksjon `variasjonsbredde(tall)` som tar imot en ikke-tom liste med tall og returnerer forskjellen mellom det største og det minste tallet i listen.

For eksempel skal `variasjonsbredde([4, 9, 2, 7])` returnere `7`, fordi `9 - 2 = 7`.

Kode:

Funksjon: variasjonsbredde

```python
def variasjonsbredde(tall):
    return max(tall) - min(tall)
```

Krav: Funksjonen `variasjonsbredde(tall)` skal returnere forskjellen mellom det største og det minste tallet i listen `tall`.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| tall = [4, 9, 2, 7] | 7 |
| tall = [10, 10, 10] | 0 |
| tall = [-5, 3, -1, 8] | 13 |
| tall = [42] | 0 |

Hint:

1. Du trenger ikke en løkke her, fordi Python har innebygde funksjoner for å finne største og minste tall i en liste.
2. Start funksjonen med `def variasjonsbredde(tall):`.
3. Finn det største tallet i listen med `max(tall)`.
4. Finn det minste tallet i listen med `min(tall)`.
5. Trekk det minste tallet fra det største tallet.
6. Returner forskjellen med `return`.

Typiske feil:

- Feil kode:

  ```python
  def variasjonsbredde(tall):
      return min(tall) - max(tall)
  ```

  Melding: Variasjonsbredden skal ikke være negativ. Trekk det minste tallet fra det største, ikke omvendt.

### Steg: begrens_tall

Type: Øving

Kilde: editor

Tekst:

I dataspill må verdier ofte holdes innenfor bestemte grenser. For eksempel kan helsepoeng ligge mellom `0` og `100`, slik at de aldri blir negative og aldri overstiger `100`.

Skriv en funksjon `begrens(verdi, nedre, ovre)` som holder `verdi` mellom `nedre` og `ovre`:

- Hvis `verdi` er mindre enn `nedre`, returner `nedre`.

- Hvis `verdi` er større enn `ovre`, returner `ovre`.

- Ellers returner `verdi`.

Du kan løse oppgaven med `if`-setninger, men prøv gjerne å se om du får den til med bare `min` og `max`.

Kode:

Funksjon: begrens

```python
def begrens(verdi, nedre, ovre):
    return min(max(verdi, nedre), ovre)
```

Krav: Funksjonen `begrens(verdi, nedre, ovre)` skal returnere `verdi` begrenset til intervallet fra `nedre` til `ovre`.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| verdi = 150, nedre = 0, ovre = 100 | 100 |
| verdi = -20, nedre = 0, ovre = 100 | 0 |
| verdi = 45, nedre = 0, ovre = 100 | 45 |
| verdi = 100, nedre = 0, ovre = 100 | 100 |
| verdi = 5, nedre = 10, ovre = 20 | 10 |

Hint:

1. Tenk på problemet i to steg: først sørger du for at tallet ikke er for lite, deretter at det ikke er for stort.
2. Hva gir `max(verdi, nedre)` når `verdi` er `-20` og `nedre` er `0`?
3. `max(verdi, nedre)` sørger for at tallet er minst `nedre`.
4. Lagre det første resultatet i en variabel, eller send det rett videre til `min`.
5. Hva gir `min(tall, ovre)` når `tall` er `150` og `ovre` er `100`?
6. Kombiner `max(verdi, nedre)` og `min(..., ovre)`, og returner resultatet.

Typiske feil:

- Feil kode:

  ```python
  def begrens(verdi, nedre, ovre):
      return max(min(verdi, nedre), ovre)
  ```

  Melding: Her har `min` og `max` byttet plass. Test hva funksjonen din returnerer når `verdi = 45`, `nedre = 0` og `ovre = 100`.

### Steg: naermest_maal

Type: Øving

Kilde: editor

Tekst:

Til slutt skal du kombinere `abs` med en løkke i en liten konkurranseoppgave.

Flere spillere gjetter på et hemmelig tall `maal`. Du får gjetningene i en ikke-tom liste `gjetninger`. Skriv en funksjon `naermest_maal(gjetninger, maal)` som returnerer den gjetningen som er nærmest `maal`. Du kan anta at ingen to gjetninger er like nærme.

For eksempel skal `naermest_maal([10, 18, 25], 20)` returnere `18`, fordi avstanden fra `18` til `20` er `2`, som er mindre enn både `10` (avstand `10`) og `25` (avstand `5`).

Kode:

Funksjon: naermest_maal

```python
def naermest_maal(gjetninger, maal):
    beste = gjetninger[0]
    for gjetning in gjetninger:
        if abs(gjetning - maal) < abs(beste - maal):
            beste = gjetning
    return beste
```

Krav: Funksjonen `naermest_maal(gjetninger, maal)` skal returnere den verdien i `gjetninger` som har minst avstand til `maal`.

Tester:

| Inndata | Forventet utskrift |
| --- | --- |
| gjetninger = [10, 18, 25], maal = 20 | 18 |
| gjetninger = [3, 9, 15], maal = 10 | 9 |
| gjetninger = [-5, 2, -1], maal = -2 | -1 |
| gjetninger = [7], maal = 100 | 7 |

Hint:

1. Start med å anta at det første elementet i listen er det beste så langt: `beste = gjetninger[0]`.
2. Gå gjennom alle tallene i `gjetninger` med en `for`-løkke.
3. Avstanden fra en gjetning til `maal` finner du med `abs(gjetning - maal)`.
4. Sammenlign avstanden til den nåværende gjetningen med avstanden til `beste`.
5. Hvis `abs(gjetning - maal)` er mindre enn `abs(beste - maal)`, oppdaterer du `beste` til den nye gjetningen.
6. Etter løkken returnerer du `beste`.

Typiske feil:

- Feil kode:

  ```python
  def naermest_maal(gjetninger, maal):
      beste = 0
      for gjetning in gjetninger:
          if abs(gjetning - maal) < abs(beste - maal):
              beste = gjetning
      return beste
  ```

  Melding: Pass på hva du setter `beste` til i starten. Tallet `0` trenger ikke å finnes i `gjetninger`, og kan ligge nærmere `maal` enn alle gjetningene. Start med `gjetninger[0]`.

- Feil kode:

  ```python
  def naermest_maal(gjetninger, maal):
      beste = gjetninger[0]
      for gjetning in gjetninger:
          if gjetning - maal < beste - maal:
              beste = gjetning
      return beste
  ```

  Melding: Uten `abs` vil store negative forskjeller se mindre ut enn små positive forskjeller. Bruk `abs(...)` når du regner avstand.

Sluttekst for siden:

Gratulerer! Du har fullført hele kapittel 14. Nå kan du importere verktøy fra standardbiblioteket, bruke `random` til spill og simuleringer, regne med `math` og bruke de innebygde funksjonene `round`, `abs`, `min` og `max`.
