# flake8: NOQA E501
# Kapittel skrevet direkte på norsk etter manus fra Gemini (plan/manus/c14_moduler.md).
# Teksten står i kildefilen og skal ikke oversettes.
import ast
import math
import random
from random import randint, choice, sample
from typing import List

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page, search_ast

TITTEL = "Moduler og tilfeldige tall"
NIVAA = "Viderekommende"

ELEVER = ["Nora", "Emil", "Sara", "Lukas", "Amina", "Jonas", "Ida", "Ali", "Maja", "Oskar"]


def tilfeldige_elever():
    return sample(ELEVER, randint(1, 7))


class AImportereEnModul(Page):
    title = "Å importere en modul"

    class forste_import(VerbatimStep):
        """
Python har mange ferdige verktøy som ligger samlet i *moduler* i standardbiblioteket. En modul er som en verktøykasse med ferdige funksjoner og verdier du kan bruke i programmene dine.

For å bruke en modul må du først hente den inn med `import`. Modulen `math` inneholder matematiske verktøy, blant annet funksjonen `sqrt` som finner kvadratroten av et tall.

Når du importerer en modul på denne måten, skriver du modulnavnet, et punktum og funksjonsnavnet, altså `math.sqrt(16)`. Kjør dette programmet:

__program_indented__
        """

        predicted_output_choices = ["4", "4.0", "256", "8.0"]

        def program(self):
            import math

            print(math.sqrt(16))

    class fra_modul_import(VerbatimStep):
        """
Legg merke til at `math.sqrt(16)` ga flyttallet `4.0`, ikke heltallet `4`. `math.sqrt` returnerer alltid et flyttall.

Hvis du bare trenger én bestemt funksjon fra en modul, kan du importere den direkte med `from ... import ...`. Da slipper du å skrive modulnavnet foran hver gang du kaller funksjonen.

Kjør dette programmet:

__program_indented__
        """

        predicted_output_choices = ["5", "5.0", "625", "12.5"]

        def program(self):
            from math import sqrt

            print(sqrt(25))

    class glemt_modulnavn(VerbatimStep):
        """
Det er viktig å skille mellom `import math` og `from math import sqrt`.

Når du bare skriver `import math`, kjenner Python navnet `math`, men ikke `sqrt` alene. Kjør programmet under for å se hva som skjer:

__program_indented__
        """

        predicted_output_choices = ["4.0", "4", "16"]
        correct_output = "Error"

        def program(self):
            import math

            print(sqrt(16))

    class avrunde_med_round(VerbatimStep):
        """
Der fikk du `NameError: name 'sqrt' is not defined`. Hvis du støter på den feilen senere, sjekk om du mangler `math.` foran funksjonsnavnet eller glemte å importere funksjonen.

Når vi tar kvadratroten av et tall som `2`, får vi et flyttall med mange desimaler (`1.4142135623730951`). Python har en innebygd funksjon som heter `round` for å runde av tall. Siden `round` er innebygd, trenger du ikke å importere den.

`round(tall, 2)` runder av til to desimaler. Hvis du utelater det andre argumentet og bare skriver `round(tall)`, rundes tallet av til nærmeste heltall.

Kjør dette programmet:

__program_indented__
        """

        predicted_output_choices = [
            "1.41\n1",
            "1.4\n1",
            "1.41\n1.0",
            "1.42\n2",
        ]

        def program(self):
            import math

            rot = math.sqrt(2)
            print(round(rot, 2))
            print(round(rot))

    class sidelengde_i_kvadrat(Oving):
        """
Hvis du kjenner arealet av et kvadrat, finner du sidelengden ved å ta kvadratroten av arealet.

Skriv en funksjon `sidelengde(areal)` som returnerer sidelengden av et kvadrat med areal `areal`, rundet av til to desimaler.

For eksempel skal `sidelengde(2)` returnere `1.41`, og `sidelengde(16)` skal returnere `4.0`.

Husk å importere `math` øverst i programmet.
        """

        importer = "import math"
        requirements = "Funksjonen `sidelengde(areal)` skal *returnere* kvadratroten av `areal`, rundet av til to desimaler."

        hints = """
Du må importere `math` eller hente `sqrt` fra `math` øverst i programmet.
Start funksjonen med `def sidelengde(areal):`.
Inni funksjonen skal du ta kvadratroten av `areal`.
Bruk `math.sqrt(areal)` (eller `sqrt(areal)` hvis du brukte `from math import sqrt`).
Rund av resultatet til to desimaler med `round(..., 2)`.
Husk at funksjonen skal bruke `return`, ikke `print`.
        """

        def solution(self):
            def sidelengde(areal: int):
                return round(math.sqrt(areal), 2)

            return sidelengde

        tests = {
            16: 4.0,
            25: 5.0,
            2: 1.41,
            10: 3.16,
        }

        class skriver_ut(MessageStep, ExerciseStep):
            """
Funksjonen din skriver ut svaret med `print`, men oppgaven ber om at den returnerer verdien med `return`.
            """

            def solution(self):
                def sidelengde(areal: int):
                    print(round(math.sqrt(areal), 2))

                return sidelengde

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Husk å runde av svaret til to desimaler med `round(..., 2)`.
            """

            def solution(self):
                def sidelengde(areal: int):
                    return math.sqrt(areal)

                return sidelengde

    class hypotenus(Oving):
        """
Variablene `a` og `b` er lengdene av katetene i en rettvinklet trekant. Skriv et program som regner ut og skriver ut lengden av hypotenusen, rundet av til to desimaler.

For å opphøye et tall i andre i Python bruker du `**`. For eksempel er `3 ** 2` lik `9`.

For eksempel skal

    __copyable__
    a = 3
    b = 4

gi:

    5.0

Skriv `import math` øverst i programmet, over `a` og `b`.
        """

        hints = """
Husk Pytagoras: hypotenusen i andre er summen av katetene i andre.
Du kan opphøye et tall i andre med `**` (eller gange tallet med seg selv).
Først regner du ut `a ** 2 + b ** 2`.
Kvadratroten finner du med en funksjon i modulen `math`.
Bruk `math.sqrt(...)` på summen `a ** 2 + b ** 2`.
Til slutt runder du av resultatet til to desimaler med `round(..., 2)` og skriver det ut med `print`.
        """

        def solution(self, a: int, b: int):
            import math
            print(round(math.sqrt(a ** 2 + b ** 2), 2))

        tests = [
            ((3, 4), "5.0"),
            ((1, 1), "1.41"),
            ((5, 12), "13.0"),
            ((2, 3), "3.61"),
        ]

        class feil_rekkefolge(MessageStep, ExerciseStep):
            """
Pass på rekkefølgen. Hvert katet skal opphøyes i andre før du legger dem sammen og tar kvadratroten.
            """

            def solution(self, a: int, b: int):
                import math
                print(round(math.sqrt(a + b) ** 2, 2))

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Husk å runde av resultatet til to desimaler med `round(..., 2)`.
            """

            def solution(self, a: int, b: int):
                import math
                print(math.sqrt(a ** 2 + b ** 2))

    final_text = """
Bra! Nå kan du hente verktøy fra en modul og runde av svar. Neste side handler om tilfeldige tall.

Importene står alltid helt øverst i programmet, også over variablene du får oppgitt i en oppgave.
    """


class TilfeldigeTallMedRandom(Page):
    title = "Tilfeldige tall med `random`"

    class forste_terningkast(VerbatimStep):
        """
I spill, simuleringer og trekninger trenger vi ofte tilfeldige tall. Python har modulen `random` til dette.

Funksjonen `random.randint(a, b)` returnerer et tilfeldig heltall fra og med `a` til og med `b`. Legg merke til at *begge* endepunktene er med, i motsetning til `range(1, 6)` som stopper på `5`.

Kjør programmet under et par ganger og se at du får forskjellige terningkast:

__program_indented__
        """

        def program(self):
            import random

            terning = random.randint(1, 6)
            print(terning)

    class fast_fro(VerbatimStep):
        """
Tilfeldige tall i en datamaskin er ikke helt tilfeldige. De regnes ut fra en startverdi som kalles et *frø* (`seed`). Vanligvis velger Python et nytt frø automatisk, slik at du får nye tall hver gang.

Når vi feilsøker eller tester et program, er det derimot nyttig å få nøyaktig de samme «tilfeldige» tallene hver gang. Da setter vi frøet selv med `random.seed(42)` (tallet kan være et hvilket som helst heltall).

Hva tror du programmet under skriver ut?

__program_indented__
        """

        predicted_output_choices = ["True", "False", "6", "42"]

        def program(self):
            import random

            random.seed(42)
            forste = random.randint(1, 6)
            random.seed(42)
            andre = random.randint(1, 6)
            print(forste == andre)

    class tilfeldig_intervall(VerbatimStep):
        """
Riktig! Når du setter samme frø på nytt, begynner tallrekken forfra igjen, så `forste` og `andre` blir helt like.

`random.randint` fungerer for alle heltallsintervaller, også med større tall eller negative tall. Du kan også bruke `from random import randint` når du vil skrive kortere kode.

Kjør programmet under for å se et tilfeldig tall mellom 10 og 20, og et tilfeldig tall mellom -5 og 5:

__program_indented__
        """

        def program(self):
            from random import randint

            print(randint(10, 20))
            print(randint(-5, 5))

    class kast_terninger(Oving):
        """
Nå skal du lage din egen terningfunksjon.

Skriv en funksjon `kast_terninger(antall)` som kaster en vanlig sekssidet terning `antall` ganger med `random.randint(1, 6)`, og returnerer en liste med alle resultatene.

For eksempel kan `kast_terninger(4)` returnere `[3, 6, 1, 6]`, men tallene skal være tilfeldige. Hvis `antall` er `0`, skal funksjonen returnere en tom liste `[]`.

Testene setter et fast frø før de kaller funksjonen din, slik at de kan sjekke svaret.
        """

        fro = 14
        importer = "import random"
        requirements = "Funksjonen `kast_terninger(antall)` skal *returnere* en liste med `antall` tilfeldige heltall fra 1 til 6, trukket med `random.randint(1, 6)`."

        hints = """
Importer `random` øverst i programmet.
Start funksjonen med `def kast_terninger(antall):` og lag en tom liste for resultatene, for eksempel `kast = []`.
Bruk en `for`-løkke med `range(antall)` for å gjenta like mange ganger som `antall`.
Inni løkken kaster du terningen én gang med `random.randint(1, 6)`.
Legg hvert terningkast til i listen med metoden `.append(...)`.
Returner listen med `return` etter at løkken er ferdig (pass på innrykket).
        """

        parsons_solution = True

        def solution(self):
            def kast_terninger(antall: int):
                kast = []
                for _ in range(antall):
                    kast.append(random.randint(1, 6))
                return kast

            return kast_terninger

        @classmethod
        def generate_inputs(cls):
            return {"antall": randint(0, 20)}

        tests = [(0, None), (5, None), (12, None)]

        class feil_intervall(MessageStep, ExerciseStep):
            """
Husk at i `random.randint(a, b)` er det øverste tallet med. En vanlig terning går fra 1 til 6.
            """

            def solution(self):
                def kast_terninger(antall: int):
                    kast = []
                    for _ in range(antall):
                        kast.append(random.randint(1, 5))
                    return kast

                return kast_terninger

        class return_i_lokken(MessageStep, ExerciseStep):
            """
Pass på innrykket til `return`. Nå stopper funksjonen etter bare ett kast.
            """

            def solution(self):
                def kast_terninger(antall: int):
                    kast = []
                    for _ in range(antall):
                        kast.append(random.randint(1, 6))
                        return kast

                return kast_terninger

    class tell_seksere(Oving):
        """
Hvor mange seksere får du hvis du kaster en terning mange ganger?

Skriv en funksjon `tell_seksere(antall_kast)` som kaster en sekssidet terning `antall_kast` ganger med `random.randint(1, 6)` og returnerer hvor mange av kastene som ble `6`.

Ikke kall `random.seed` inni funksjonen din. Testene setter frøet selv før de kaller funksjonen.
        """

        fro = 42
        importer = "import random"
        requirements = "Funksjonen `tell_seksere(antall_kast)` skal kaste en terning `antall_kast` ganger med `random.randint(1, 6)` og *returnere* antall seksere."

        hints = """
Du trenger en teller-variabel som starter på `0`, for eksempel `seksere = 0`.
Lag en `for`-løkke som kjører `antall_kast` ganger med `range(antall_kast)`.
Inni løkken trekker du ett terningkast med `random.randint(1, 6)`.
Sjekk med en `if`-setning om kastet er lik `6`.
Hvis kastet er `6`, øker du telleren med `1`.
Etter løkken returnerer du telleren med `return`.
        """

        parsons_solution = True

        def solution(self):
            def tell_seksere(antall_kast: int):
                seksere = 0
                for _ in range(antall_kast):
                    if random.randint(1, 6) == 6:
                        seksere += 1
                return seksere

            return tell_seksere

        tests = [(10, None), (20, None), (100, None), (0, None)]

        class satt_fro(MessageStep, ExerciseStep):
            """
Ikke sett `random.seed` inni funksjonen. Da gir funksjonen samme svar hver gang, også når den brukes utenfor testene.
            """

            def check(self):
                return search_ast(
                    self.tree,
                    ast.Call,
                    lambda node: (
                        isinstance(node.func, ast.Attribute) and node.func.attr == "seed"
                        or isinstance(node.func, ast.Name) and node.func.id == "seed"
                    ),
                )

            def solution(self):
                def tell_seksere(antall_kast: int):
                    random.seed(42)
                    seksere = 0
                    for _ in range(antall_kast):
                        if random.randint(1, 6) == 6:
                            seksere += 1
                    return seksere

                return tell_seksere

    class kast_til_sekser(Oving):
        """
I noen brettspill må du kaste terningen helt til du får en sekser. Her vet vi ikke på forhånd hvor mange kast det tar, så en `while`-løkke passer godt.

Skriv en funksjon `kast_til_sekser()` uten parametere. Funksjonen skal kaste en sekssidet terning med `random.randint(1, 6)` helt til den får `6`, og returnere antall kast det tok (inkludert kastet som ga `6`).

Hvis første kast blir `6`, skal funksjonen returnere `1`.
        """

        fro = 600
        importer = "import random"
        requirements = "Funksjonen `kast_til_sekser()` skal kaste terningen med `random.randint(1, 6)` til den viser `6` og *returnere* hvor mange kast det tok."

        hints = """
Funksjonen tar ingen parametere, så første linje blir `def kast_til_sekser():`.
Lag en teller `antall = 0` før løkken starter.
Du kan enten sette `terning = 0` og bruke `while terning != 6:`, eller bruke `while True:` og `break` når du får `6`.
Inni løkken henter du et nytt terningkast med `random.randint(1, 6)`.
Husk å øke `antall` med `1` for hvert kast inni løkken.
Når du har fått en sekser og løkken er ferdig, returnerer du `antall` etter løkken. Med `while True:` må du øke `antall` før `break`, ellers blir sekseren ikke talt med.
        """

        parsons_solution = True

        def solution(self):
            def kast_til_sekser():
                antall = 0
                terning = 0
                while terning != 6:
                    terning = random.randint(1, 6)
                    antall += 1
                return antall

            return kast_til_sekser

        tests = [((), None), ((), None), ((), None)]

        class forste_kast_ikke_telt(MessageStep, ExerciseStep):
            """
Her teller du ikke med det aller første kastet. Hva returnerer funksjonen hvis første kast blir `6`?
            """

            def solution(self):
                def kast_til_sekser():
                    antall = 0
                    terning = random.randint(1, 6)
                    while terning != 6:
                        terning = random.randint(1, 6)
                        antall += 1
                    return antall

                return kast_til_sekser

    final_text = """
Flott jobbet! Du kan nå simulere tilfeldige hendelser med `random.randint` og bruke både `for`-løkker og `while`-løkker sammen med terningkast.

Hvis en `while`-løkke aldri stopper, for eksempel fordi du glemte å kaste terningen på nytt inni løkken, trykker du på «Stopp».

På neste side skal vi velge tilfeldige elementer fra lister.
    """


class TilfeldigeValgOgStokking(Page):
    title = "Tilfeldige valg og stokking"

    class velg_tilfeldig_element(VerbatimStep):
        """
Ofte har vi allerede en liste med alternativer, og vil trekke ett tilfeldig element fra listen. Til det bruker vi funksjonen `random.choice(liste)`.

Kjør programmet under et par ganger for å trekke en tilfeldig elev fra listen:

__program_indented__
        """

        def program(self):
            import random

            elever = ["Nora", "Emil", "Sara", "Lukas"]
            valgt = random.choice(elever)
            print(valgt)

    class trekk_elev(Oving):
        """
En lærer ønsker et lite program som trekker en tilfeldig elev som skal svare på neste spørsmål.

Skriv en funksjon `trekk_elev(elever)` som tar imot en ikke-tom liste med elevnavn, trekker ett tilfeldig navn med `random.choice`, og returnerer strengen `"Neste ut er <navn>!"`.

Hvis funksjonen for eksempel trekker `"Sara"`, skal den returnere `"Neste ut er Sara!"`.
        """

        fro = 7
        importer = "import random"
        requirements = "Funksjonen `trekk_elev(elever)` skal trekke et tilfeldig navn fra `elever` med `random.choice` og *returnere* `\"Neste ut er <navn>!\"`."

        hints = """
Importer `random` øverst i programmet.
Start funksjonen med `def trekk_elev(elever):`.
Bruk `random.choice(elever)` for å velge ett tilfeldig navn og lagre det i en variabel, for eksempel `navn`.
Sett variabelen inn i en f-streng som starter med `"Neste ut er "` og slutter med `"!"`.
Sjekk at stor forbokstav, mellomrom og utropstegn stemmer nøyaktig med `"Neste ut er <navn>!"`.
Bruk `return` for å returnere strengen fra funksjonen.
        """

        parsons_solution = True

        def solution(self):
            def trekk_elev(elever: List[str]):
                navn = random.choice(elever)
                return f"Neste ut er {navn}!"

            return trekk_elev

        @classmethod
        def generate_inputs(cls):
            return {"elever": tilfeldige_elever()}

        tests = [
            (["Nora", "Emil", "Sara", "Lukas"], None),
            (["Amina"], None),
        ]

        class skriver_ut(MessageStep, ExerciseStep):
            """
Funksjonen skal returnere strengen med `return`, ikke skrive den ut med `print`.
            """

            def solution(self):
                def trekk_elev(elever: List[str]):
                    navn = random.choice(elever)
                    print(f"Neste ut er {navn}!")

                return trekk_elev

    class stokk_en_liste(VerbatimStep):
        """
Hva hvis du ikke bare vil trekke én elev, men sette hele klassen i tilfeldig rekkefølge, eller stokke en kortstokk?

Da kan du bruke `random.shuffle(liste)`. Den stokker elementene i listen i tilfeldig rekkefølge.

Kjør programmet under et par ganger og se hvordan rekkefølgen endrer seg:

__program_indented__
        """

        def program(self):
            import random

            kort = ["A", "K", "D", "J"]
            random.shuffle(kort)
            print(kort)

    class shuffle_returnerer_none(VerbatimStep):
        """
Legg godt merke til én viktig ting med `random.shuffle`: den endrer listen *direkte*, på samme måte som `liste.append(...)`. Den lager ikke en ny liste.

Hva tror du skjer hvis noen prøver å tilordne resultatet av `random.shuffle(tall)` til en variabel? Kjør dette programmet og sjekk:

__program_indented__
        """

        predicted_output_choices = ["None", "[4, 2, 1, 3]", "[1, 2, 3, 4]", "4"]

        def program(self):
            import random

            tall = [1, 2, 3, 4]
            resultat = random.shuffle(tall)
            print(resultat)

    class presentasjonsrekkefolge(Oving):
        """
`random.shuffle` returnerer alltid `None`. Derfor skal du aldri skrive `kort = random.shuffle(kort)`. Skriv bare `random.shuffle(kort)` på en egen linje, og bruk deretter `kort` som vanlig.

Nå skal du lage en funksjon for tilfeldig presentasjonsrekkefølge i klasserommet.

Skriv en funksjon `skriv_rekkefolge(elever)` som stokker navnene med `random.shuffle` og skriver ut hvert navn på en egen linje med nummer foran, fra `1.` og oppover. Funksjonen skal ikke endre listen den får inn, så stokk en kopi. En kopi av en liste lager du med `list(elever)`.

For `elever = ["Nora", "Emil", "Sara"]` kan utskriften for eksempel bli:

    1. Sara
    2. Nora
    3. Emil
        """

        fro = 21
        importer = "import random"
        ikke_endre_argumenter = True
        requirements = "Funksjonen `skriv_rekkefolge(elever)` skal stokke en kopi av `elever` med `random.shuffle` og *skrive ut* en nummerert liste på formen `1. Navn`."

        hints = """
Importer `random` øverst i programmet.
Start funksjonen med `def skriv_rekkefolge(elever):`.
Lag først en kopi med `kopi = list(elever)`, slik at du ikke endrer den opprinnelige listen.
Stokk kopien med `random.shuffle(kopi)` på en egen linje (ikke skriv `kopi = random.shuffle(kopi)`).
Gå gjennom den stokkede listen med `enumerate`.
Husk at nummereringen i utskriften skal starte på `1`.
Skriv ut nummeret, et punktum, et mellomrom og elevnavnet med en f-streng.
        """

        parsons_solution = True

        def solution(self):
            def skriv_rekkefolge(elever: List[str]):
                kopi = list(elever)
                random.shuffle(kopi)
                for nummer, elev in enumerate(kopi, 1):
                    print(f"{nummer}. {elev}")

            return skriv_rekkefolge

        @classmethod
        def generate_inputs(cls):
            return {"elever": tilfeldige_elever()}

        tests = [
            (["Nora", "Emil", "Sara", "Lukas"], None),
            (["Amina"], None),
        ]

        class tilordnet_shuffle(MessageStep):
            """
`random.shuffle` returnerer `None`. Skriv `random.shuffle(...)` på egen linje uten `... =` foran.
            """

            program = "kopi = random.shuffle(kopi)"

            def check(self):
                return search_ast(
                    self.tree,
                    ast.Assign,
                    lambda node: (
                        isinstance(node.value, ast.Call)
                        and isinstance(node.value.func, (ast.Attribute, ast.Name))
                        and getattr(node.value.func, "attr", getattr(node.value.func, "id", "")) == "shuffle"
                    ),
                )

        class starter_paa_null(MessageStep, ExerciseStep):
            """
Nummereringen skal starte på `1.`, ikke `0.`.
            """

            def solution(self):
                def skriv_rekkefolge(elever: List[str]):
                    kopi = list(elever)
                    random.shuffle(kopi)
                    for nummer, elev in enumerate(kopi):
                        print(f"{nummer}. {elev}")

                return skriv_rekkefolge

    class trekk_gruppe(Oving):
        """
Hvis du skal trekke en gruppe på tre *forskjellige* elever fra klassen, fungerer det dårlig å kalle `random.choice` tre ganger. Da kan den samme eleven bli trukket flere ganger.

En mye bedre metode er å stokke en kopi av listen med `random.shuffle`, og deretter plukke ut de første elementene.

Skriv en funksjon `trekk_gruppe(elever, antall)` som returnerer en ny liste med `antall` tilfeldige, ulike elever fra `elever`. Du kan anta at `antall` ikke er større enn antall elever i listen.

Den opprinnelige listen `elever` skal ikke endres.
        """

        fro = 33
        importer = "import random"
        ikke_endre_argumenter = True
        requirements = "Funksjonen `trekk_gruppe(elever, antall)` skal stokke en kopi av `elever` med `random.shuffle` og *returnere* en liste med de `antall` første elevene, uten å endre `elever`."

        hints = """
Lag først en kopi av listen slik at du ikke endrer `elever`: `kopi = list(elever)`.
Stokk kopien med `random.shuffle(kopi)`.
Lag en tom liste `gruppe = []` som skal inneholde de trukne elevene.
Bruk en `for`-løkke med `range(antall)` for å hente ut de første `antall` elementene fra `kopi`.
Inni løkken legger du til `kopi[i]` i `gruppe` med `.append(...)`.
Returner `gruppe` etter løkken.
        """

        parsons_solution = True

        def solution(self):
            def trekk_gruppe(elever: List[str], antall: int):
                kopi = list(elever)
                random.shuffle(kopi)
                gruppe = []
                for i in range(antall):
                    gruppe.append(kopi[i])
                return gruppe

            return trekk_gruppe

        @classmethod
        def generate_inputs(cls):
            elever = tilfeldige_elever()
            return {"elever": elever, "antall": randint(0, len(elever))}

        tests = [
            ((["Nora", "Emil", "Sara", "Lukas", "Amina"], 3), None),
            ((["Nora", "Emil", "Sara", "Lukas", "Amina"], 0), None),
            ((["Nora", "Emil", "Sara", "Lukas", "Amina"], 2), None),
        ]

        class brukte_choice(MessageStep, ExerciseStep):
            """
Med `random.choice` i en løkke kan samme elev bli trukket flere ganger. Stokk en kopi av listen med `random.shuffle` i stedet.
            """

            def solution(self):
                def trekk_gruppe(elever: List[str], antall: int):
                    gruppe = []
                    for _ in range(antall):
                        gruppe.append(random.choice(elever))
                    return gruppe

                return trekk_gruppe

    final_text = """
Kjempebra! Nå kan du både trekke enkeltelever med `random.choice` og stokke hele lister med `random.shuffle`. På neste side ser vi nærmere på modulen `math`.
    """


class MatematikkMedMath(Page):
    title = "Matematikk med `math`"

    class konstanten_pi(VerbatimStep):
        """
En modul inneholder ikke bare funksjoner. Den kan også inneholde ferdige konstanter, altså verdier som ikke endrer seg.

I `math` finner du tallet pi som `math.pi`. Legg merke til at du ikke skriver parenteser `()` etter `math.pi`, fordi det er et tall, ikke en funksjon.

Kjør programmet under:

__program_indented__
        """

        predicted_output_choices = [
            "3.141592653589793\n3.14",
            "3.14\n3.14",
            "3.14159\n3.14",
            "3.141592653589793\n3.15",
        ]

        def program(self):
            import math

            print(math.pi)
            print(round(math.pi, 2))

    class sirkel_omkrets(Oving):
        """
Med `math.pi` slipper du å skrive `3.14` for hånd, og beregningene blir mye mer nøyaktige.

Omkretsen av en sirkel med radius `r` er gitt ved formelen `O = 2 · π · r`.

Skriv en funksjon `sirkel_omkrets(radius)` som regner ut og returnerer omkretsen av en sirkel med gitt `radius`, rundet av til to desimaler.

For eksempel skal `sirkel_omkrets(5)` returnere `31.42`.
        """

        importer = "import math"
        requirements = "Funksjonen `sirkel_omkrets(radius)` skal *returnere* omkretsen av sirkelen regnet med `math.pi`, rundet av til to desimaler."

        hints = """
Importer `math` (eller bruk `from math import pi`) øverst i programmet.
Start funksjonen med `def sirkel_omkrets(radius):`.
Gang sammen `2`, pi fra modulen `math` og `radius`.
Husk at `math.pi` er en verdi, så ikke skriv parenteser etter `pi`.
Rund av svaret til to desimaler med `round(..., 2)`.
Returner det avrundede resultatet med `return`.
        """

        def solution(self):
            def sirkel_omkrets(radius: int):
                return round(2 * math.pi * radius, 2)

            return sirkel_omkrets

        tests = [
            (1, 6.28),
            (5, 31.42),
            (0, 0.0),
            (2.5, 15.71),
        ]

        class brukte_3_14(MessageStep, ExerciseStep):
            """
Bruk `math.pi` i stedet for `3.14`, ellers blir svaret unøyaktig.
            """

            def solution(self):
                def sirkel_omkrets(radius: int):
                    return round(2 * 3.14 * radius, 2)

                return sirkel_omkrets

    class sirkel_areal(Oving):
        """
Arealet av en sirkel med radius `r` er gitt ved formelen `A = π · r²`.

Skriv en funksjon `sirkel_areal(radius)` som returnerer arealet av sirkelen, rundet av til to desimaler.

For eksempel skal `sirkel_areal(3)` returnere `28.27`.
        """

        importer = "import math"
        requirements = "Funksjonen `sirkel_areal(radius)` skal *returnere* arealet av sirkelen regnet med `math.pi`, rundet av til to desimaler."

        hints = """
Importer `math` eller `pi` fra `math`.
Start funksjonen med `def sirkel_areal(radius):`.
I Python skriver du `r²` som `radius ** 2` (eller `radius * radius`).
Gang `math.pi` med `radius ** 2`.
Rund av resultatet til to desimaler med `round(..., 2)`.
Returner svaret med `return`.
        """

        def solution(self):
            def sirkel_areal(radius: int):
                return round(math.pi * radius ** 2, 2)

            return sirkel_areal

        tests = [
            (1, 3.14),
            (3, 28.27),
            (10, 314.16),
            (0, 0.0),
        ]

        class ganget_med_to(MessageStep, ExerciseStep):
            """
`radius * 2` gir det dobbelte av radius, ikke radius i andre. Bruk `radius ** 2`.
            """

            def solution(self):
                def sirkel_areal(radius: int):
                    return round(math.pi * radius * 2, 2)

                return sirkel_areal

        class pi_i_andre(MessageStep, ExerciseStep):
            """
Bare `radius` skal opphøyes i andre, ikke `math.pi`.
            """

            def solution(self):
                def sirkel_areal(radius: int):
                    return round((math.pi * radius) ** 2, 2)

                return sirkel_areal

    class rund_ned_med_floor(VerbatimStep):
        """
Noen ganger vil vi ikke runde til *nærmeste* heltall, men alltid runde *ned*. For eksempel: hvis du har penger nok til 3,9 billetter, har du bare råd til 3 hele billetter.

Funksjonen `math.floor(tall)` runder alltid nedover på tallinjen og returnerer et heltall. Merk at for negative tall betyr «nedover» et tall som er enda lenger til venstre på tallinjen, så `-2.1` rundes ned til `-3`.

Kjør dette programmet og sammenlign `math.floor` med `round`:

__program_indented__
        """

        predicted_output_choices = [
            "3\n4\n-3",
            "4\n4\n-2",
            "3\n4\n-2",
            "3\n3\n-3",
        ]

        def program(self):
            import math

            print(math.floor(3.9))
            print(round(3.9))
            print(math.floor(-2.1))

    class hele_grupper(Oving):
        """
En klasse har `antall_elever` elever og skal deles inn i grupper med nøyaktig `gruppestorrelse` elever i hver gruppe.

Skriv en funksjon `antall_grupper(antall_elever, gruppestorrelse)` som returnerer hvor mange *hele* grupper det blir plass til. Eventuelle elever som blir til overs, teller ikke som en hel gruppe.

For eksempel skal `antall_grupper(23, 4)` returnere `5`, fordi `23 / 4` er `5.75`, som bare gir `5` hele grupper.
        """

        importer = "import math"
        requirements = "Funksjonen `antall_grupper(antall_elever, gruppestorrelse)` skal *returnere* antall hele grupper som et heltall, regnet ut med `math.floor`."

        hints = """
Importer `math` øverst i programmet.
Start funksjonen med `def antall_grupper(antall_elever, gruppestorrelse):`.
Del `antall_elever` på `gruppestorrelse` med `/`.
Resultatet av delingen kan bli et flyttall, for eksempel `5.75`.
Bruk `math.floor(...)` for å runde ned til nærmeste hele gruppe.
Returner resultatet med `return`.
        """

        def solution(self):
            def antall_grupper(antall_elever: int, gruppestorrelse: int):
                return math.floor(antall_elever / gruppestorrelse)

            return antall_grupper

        @classmethod
        def generate_inputs(cls):
            return {"antall_elever": randint(0, 35), "gruppestorrelse": randint(2, 6)}

        tests = [
            ((25, 4), 6),
            ((24, 4), 6),
            ((23, 4), 5),
            ((3, 5), 0),
        ]

        class brukte_round(MessageStep, ExerciseStep):
            """
`round` runder til nærmeste heltall, så `5.75` blir `6`. Med 23 elever og grupper på 4 har vi bare nok til 5 hele grupper, ikke 6. Bruk `math.floor`.
            """

            def solution(self):
                def antall_grupper(antall_elever: int, gruppestorrelse: int):
                    return round(antall_elever / gruppestorrelse)

                return antall_grupper

        class ikke_rundet(MessageStep, ExerciseStep):
            """
Funksjonen skal returnere et heltall som bare teller hele grupper. Rund ned med `math.floor`.
            """

            def solution(self):
                def antall_grupper(antall_elever: int, gruppestorrelse: int):
                    return antall_elever / gruppestorrelse

                return antall_grupper

    final_text = """
Bra jobbet! Nå kan du bruke `math.sqrt`, `math.pi` og `math.floor` til geometri og regning. På den siste siden i kapitlet blir du kjent med flere innebygde funksjoner for tall.
    """


class InnebygdeFunksjonerForTall(Page):
    title = "Innebygde funksjoner for tall"

    class absoluttverdi_med_abs(VerbatimStep):
        """
Tidligere i kapitlet møtte du `round`, som er en innebygd funksjon du kan bruke uten `import`. Python har flere slike praktiske tallfunksjoner.

Den første er `abs(tall)`, som finner *absoluttverdien* av et tall, altså avstanden fra tallet til `0`. Negative tall blir positive, mens positive tall og `0` forblir som de er.

Kjør programmet under:

__program_indented__
        """

        predicted_output_choices = [
            "7\n7\n3.5",
            "-7\n7\n-3.5",
            "7\n-7\n3.5",
            "7\n7\n4",
        ]

        def program(self):
            print(abs(-7))
            print(abs(7))
            print(abs(-3.5))

    class temperaturforskjell(Oving):
        """
Når vi vil vite hvor stor temperaturforskjellen er mellom to målinger, ønsker vi alltid et positivt svar (eller `0`), uansett om det ble varmere eller kaldere.

Skriv en funksjon `temp_forskjell(temp1, temp2)` som returnerer forskjellen mellom `temp1` og `temp2` som et ikke-negativt tall, rundet av til én desimal.

For eksempel skal både `temp_forskjell(12, 18)` og `temp_forskjell(18, 12)` returnere `6`, og `temp_forskjell(-4.5, 2.3)` skal returnere `6.8`.
        """

        requirements = "Funksjonen `temp_forskjell(temp1, temp2)` skal *returnere* den ikke-negative forskjellen mellom to temperaturer, rundet av til én desimal."

        hints = """
Du trenger ikke å importere noe i denne oppgaven, både `abs` og `round` er innebygde.
Start funksjonen med `def temp_forskjell(temp1, temp2):`.
Regn først ut forskjellen `temp1 - temp2`.
Hvis `temp1` er mindre enn `temp2`, blir `temp1 - temp2` negativt. Bruk `abs(...)` for å gjøre svaret positivt.
Rund av resultatet til én desimal med `round(..., 1)`.
Returner resultatet med `return`.
        """

        def solution(self):
            def temp_forskjell(temp1: int, temp2: int):
                return round(abs(temp1 - temp2), 1)

            return temp_forskjell

        @classmethod
        def generate_inputs(cls):
            return {
                "temp1": round(randint(-200, 300) / 10, 1),
                "temp2": round(randint(-200, 300) / 10, 1),
            }

        tests = [
            ((12, 18), 6),
            ((18, 12), 6),
            ((-4.5, 2.3), 6.8),
            ((-10.0, -3.2), 6.8),
        ]

        class glemt_abs(MessageStep, ExerciseStep):
            """
Forskjellen kan bli negativ hvis `temp1` er lavere enn `temp2`. Bruk `abs` for å få et ikke-negativt tall.
            """

            def solution(self):
                def temp_forskjell(temp1: int, temp2: int):
                    return round(temp1 - temp2, 1)

                return temp_forskjell

        class abs_paa_hver(MessageStep, ExerciseStep):
            """
Pass på hvor du plasserer `abs`. Mellom `-4.5` og `2.3` er avstanden `6.8`, ikke `2.2`. Trekk tallene fra hverandre først, og ta `abs` til slutt.
            """

            def solution(self):
                def temp_forskjell(temp1: int, temp2: int):
                    return round(abs(temp1) - abs(temp2), 1)

                return temp_forskjell

    class finn_minste_med_min(VerbatimStep):
        """
En annen innebygd funksjon er `min`, som finner det minste tallet. Du kan enten sende inn flere tall som argumenter skilt med komma, eller sende inn én hel liste med tall.

Kjør programmet under:

__program_indented__
        """

        predicted_output_choices = [
            "4\n-2",
            "12\n8",
            "4\n1",
            "4\n-2.0",
        ]

        def program(self):
            print(min(12, 4, 9))
            temperaturer = [5, -2, 8, 1]
            print(min(temperaturer))

    class finn_storste_med_max(VerbatimStep):
        """
På samme måte finner den innebygde funksjonen `max` det største tallet. Den fungerer også både med flere argumenter og med en liste.

Kjør programmet under:

__program_indented__
        """

        predicted_output_choices = [
            "12\n27",
            "4\n14",
            "12\n19",
            "9\n27",
        ]

        def program(self):
            print(max(12, 4, 9))
            poeng = [14, 27, 19, 27]
            print(max(poeng))

    class variasjonsbredde(Oving):
        """
I statistikk kalles forskjellen mellom den største og den minste verdien i et datasett for *variasjonsbredde*.

Skriv en funksjon `variasjonsbredde(tall)` som tar imot en ikke-tom liste med tall og returnerer forskjellen mellom det største og det minste tallet i listen.

For eksempel skal `variasjonsbredde([4, 9, 2, 7])` returnere `7`, fordi `9 - 2 = 7`.
        """

        requirements = "Funksjonen `variasjonsbredde(tall)` skal *returnere* forskjellen mellom det største og det minste tallet i listen `tall`."

        hints = """
Du trenger ikke en løkke her, fordi Python har innebygde funksjoner for å finne største og minste tall i en liste.
Start funksjonen med `def variasjonsbredde(tall):`.
Finn det største tallet i listen med `max(tall)`.
Finn det minste tallet i listen med `min(tall)`.
Trekk det minste tallet fra det største tallet.
Returner forskjellen med `return`.
        """

        def solution(self):
            def variasjonsbredde(tall: List[int]):
                return max(tall) - min(tall)

            return variasjonsbredde

        tests = [
            ([4, 9, 2, 7], 7),
            ([10, 10, 10], 0),
            ([-5, 3, -1, 8], 13),
            ([42], 0),
        ]

        class snudd(MessageStep, ExerciseStep):
            """
Variasjonsbredden skal ikke være negativ. Trekk det minste tallet fra det største, ikke omvendt.
            """

            def solution(self):
                def variasjonsbredde(tall: List[int]):
                    return min(tall) - max(tall)

                return variasjonsbredde

    class begrens_tall(Oving):
        """
I dataspill må verdier ofte holdes innenfor bestemte grenser. For eksempel kan helsepoeng ligge mellom `0` og `100`, slik at de aldri blir negative og aldri overstiger `100`.

Skriv en funksjon `begrens(verdi, nedre, ovre)` som holder `verdi` mellom `nedre` og `ovre`:

- Hvis `verdi` er mindre enn `nedre`, returner `nedre`.
- Hvis `verdi` er større enn `ovre`, returner `ovre`.
- Ellers returner `verdi`.

Du kan løse oppgaven med `if`-setninger, men prøv gjerne å se om du får den til med bare `min` og `max`.
        """

        requirements = "Funksjonen `begrens(verdi, nedre, ovre)` skal *returnere* `verdi` begrenset til intervallet fra `nedre` til `ovre`."

        hints = """
Tenk på problemet i to steg: først sørger du for at tallet ikke er for lite, deretter at det ikke er for stort.
Hva gir `max(verdi, nedre)` når `verdi` er `-20` og `nedre` er `0`?
`max(verdi, nedre)` sørger for at tallet er minst `nedre`.
Lagre det første resultatet i en variabel, eller send det rett videre til `min`.
Hva gir `min(tall, ovre)` når `tall` er `150` og `ovre` er `100`?
Kombiner `max(verdi, nedre)` og `min(..., ovre)`, og returner resultatet.
        """

        def solution(self):
            def begrens(verdi: int, nedre: int, ovre: int):
                return min(max(verdi, nedre), ovre)

            return begrens

        @classmethod
        def generate_inputs(cls):
            nedre = randint(-50, 50)
            ovre = nedre + randint(0, 100)
            return {"verdi": randint(nedre - 60, ovre + 60), "nedre": nedre, "ovre": ovre}

        tests = [
            ((150, 0, 100), 100),
            ((-20, 0, 100), 0),
            ((45, 0, 100), 45),
            ((100, 0, 100), 100),
            ((5, 10, 20), 10),
        ]

        class byttet_min_max(MessageStep, ExerciseStep):
            """
Her har `min` og `max` byttet plass. Test hva funksjonen din returnerer når `verdi = 45`, `nedre = 0` og `ovre = 100`.
            """

            def solution(self):
                def begrens(verdi: int, nedre: int, ovre: int):
                    return max(min(verdi, nedre), ovre)

                return begrens

    class naermest_maal(Oving):
        """
Til slutt skal du kombinere `abs` med en løkke i en liten konkurranseoppgave.

Flere spillere gjetter på et hemmelig tall `maal`. Du får gjetningene i en ikke-tom liste `gjetninger`. Skriv en funksjon `naermest_maal(gjetninger, maal)` som returnerer den gjetningen som er nærmest `maal`. Du kan anta at ingen to gjetninger er like nærme.

For eksempel skal `naermest_maal([10, 18, 25], 20)` returnere `18`, fordi avstanden fra `18` til `20` er `2`, som er mindre enn både `10` (avstand `10`) og `25` (avstand `5`).
        """

        requirements = "Funksjonen `naermest_maal(gjetninger, maal)` skal *returnere* den verdien i `gjetninger` som har minst avstand til `maal`."

        hints = """
Start med å anta at det første elementet i listen er det beste så langt: `beste = gjetninger[0]`.
Gå gjennom alle tallene i `gjetninger` med en `for`-løkke.
Avstanden fra en gjetning til `maal` finner du med `abs(gjetning - maal)`.
Sammenlign avstanden til den nåværende gjetningen med avstanden til `beste`.
Hvis `abs(gjetning - maal)` er mindre enn `abs(beste - maal)`, oppdaterer du `beste` til den nye gjetningen.
Etter løkken returnerer du `beste`.
        """

        parsons_solution = True

        def solution(self):
            def naermest_maal(gjetninger: List[int], maal: int):
                beste = gjetninger[0]
                for gjetning in gjetninger:
                    if abs(gjetning - maal) < abs(beste - maal):
                        beste = gjetning
                return beste

            return naermest_maal

        @classmethod
        def generate_inputs(cls):
            # Ulike avstander til målet, så svaret er entydig.
            maal = randint(-20, 120)
            avstander = sample(range(0, 60), randint(1, 7))
            gjetninger = [maal + choice([-1, 1]) * avstand for avstand in avstander]
            return {"gjetninger": gjetninger, "maal": maal}

        tests = [
            (([10, 18, 25], 20), 18),
            (([3, 9, 15], 10), 9),
            (([-5, 2, -1], -2), -1),
            (([7], 100), 7),
            (([10, 18, 25], 2), 10),
        ]

        class startet_paa_null(MessageStep, ExerciseStep):
            """
Pass på hva du setter `beste` til i starten. Tallet `0` trenger ikke å finnes i `gjetninger`, og kan ligge nærmere `maal` enn alle gjetningene. Start med `gjetninger[0]`.
            """

            def solution(self):
                def naermest_maal(gjetninger: List[int], maal: int):
                    beste = 0
                    for gjetning in gjetninger:
                        if abs(gjetning - maal) < abs(beste - maal):
                            beste = gjetning
                    return beste

                return naermest_maal

            tests = [
                (([10, 18, 25], 2), None),
                (([3, 9, 15], -1), None),
                (([-5, 2, -10], 1), None),
            ]

        class uten_abs(MessageStep, ExerciseStep):
            """
Uten `abs` vil store negative forskjeller se mindre ut enn små positive forskjeller. Bruk `abs(...)` når du regner avstand.
            """

            def solution(self):
                def naermest_maal(gjetninger: List[int], maal: int):
                    beste = gjetninger[0]
                    for gjetning in gjetninger:
                        if gjetning - maal < beste - maal:
                            beste = gjetning
                    return beste

                return naermest_maal

    final_text = """
Gratulerer! Du har fullført hele kapittel 14. Nå kan du importere verktøy fra standardbiblioteket, bruke `random` til spill og simuleringer, regne med `math` og bruke de innebygde funksjonene `round`, `abs`, `min` og `max`.
    """
