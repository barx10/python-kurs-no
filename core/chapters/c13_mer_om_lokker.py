# flake8: NOQA E501
# Kapittel skrevet direkte på norsk. Teksten står i kildefilen og skal ikke oversettes.
import ast
from random import randint, choice
from typing import List

from core.text import ExerciseStep, Page, VerbatimStep, Disallowed

TITTEL = "Mer om løkker"
NIVAA = "Viderekommende"


class IntroduksjonTilWhileLokker(Page):
    title = "Introduksjon til `while`-løkker"

    class forste_while(VerbatimStep):
        """
Velkommen til den viderekommende delen av kurset!

Du har brukt `for`-løkker mye. De går gjennom en samling, for eksempel en streng eller en liste, og stopper når samlingen er tom.

Python har også en annen løkke: `while`. Den gjentar koden så lenge en betingelse er sann. Kjør dette programmet:

__program_indented__
        """

        predicted_output_choices = [
            "1\n2\n3\n4\n5",
            "1\n2\n3\n4",
            "0\n1\n2\n3\n4\n5",
            "1",
            "5",
        ]

        def program(self):
            tall = 1
            while tall <= 5:
                print(tall)
                tall = tall + 1

    class nedtelling(ExerciseStep):
        """
Slik leser du programmet:

> Så lenge `tall` er mindre enn eller lik 5: skriv ut `tall` og øk det med 1.

Før hver runde sjekker Python betingelsen etter `while`. Er den sann, kjøres koden i løkken. Er den usann, hopper Python over løkken og fortsetter med koden etter den.

Linjen `tall = tall + 1` er viktig. Uten den ville `tall` alltid vært 1, betingelsen ville alltid vært sann, og løkken ville aldri stoppet. Det kalles en *uendelig løkke*. Hvis det skjer, trykker du på «Stopp».

Nå er det din tur. Skriv et program som teller ned fra `start` til 1 og deretter skriver ut `Avgang!`. For eksempel skal

    __copyable__
    start = 3

gi denne utskriften:

    3
    2
    1
    Avgang!

Bruk en `while`-løkke, ikke `for`.
        """

        hints = """
Du trenger en `while`-løkke som går så lenge `start` er større enn 0.
Betingelsen er `start > 0`.
Inne i løkken skriver du ut `start`.
Deretter må `start` bli 1 mindre, ellers stopper løkken aldri.
Du kan skrive `start = start - 1`.
`Avgang!` skal bare skrives ut én gang, etter at løkken er ferdig.
Linjen med `print('Avgang!')` skal derfor ikke ha innrykk.
        """

        disallowed = Disallowed(ast.For, label="`for`")

        parsons_solution = True

        def solution(self, start: int):
            while start > 0:
                print(start)
                start = start - 1
            print('Avgang!')

        @classmethod
        def generate_inputs(cls):
            return {"start": randint(0, 10)}

        tests = {
            3: "3\n2\n1\nAvgang!",
            1: "1\nAvgang!",
            0: "Avgang!",
            5: "5\n4\n3\n2\n1\nAvgang!",
        }

    class doblinger(ExerciseStep):
        """
Det fungerte! Nedtellingen kunne du også ha laget med `for` og `range`. `while` er mest nyttig når du *ikke* vet på forhånd hvor mange ganger løkken skal gå.

Her er et eksempel: Du starter med tallet 1 og dobler det igjen og igjen. Hvor mange doblinger trenger du før tallet er minst like stort som `grense`?

Med `grense = 20` blir tallet 2, 4, 8, 16 og 32. Først etter 5 doblinger er tallet minst 20, så programmet skal skrive ut:

    5

Skriv et program som skriver ut antall doblinger for en hvilken som helst `grense`.

    __copyable__
    grense = 20
        """

        hints = """
Du trenger to variabler før løkken: én for tallet og én som teller doblingene.
Tallet starter på 1, og telleren starter på 0.
Løkken skal gå så lenge tallet er mindre enn `grense`.
Inne i løkken dobler du tallet med `tall = tall * 2`.
I samme runde øker du telleren med 1.
Etter løkken skriver du ut telleren.
        """

        parsons_solution = True

        def solution(self, grense: int):
            tall = 1
            doblinger = 0
            while tall < grense:
                tall = tall * 2
                doblinger = doblinger + 1
            print(doblinger)

        tests = {
            20: "5",
            16: "4",
            1: "0",
            2: "1",
            1000: "10",
        }

    final_text = """
Bra jobbet! Du visste ikke hvor mange ganger løkken skulle gå. Den bare fortsatte til betingelsen ble usann.

En grei huskeregel:

- Bruk `for` når du skal gå gjennom en samling, eller vet hvor mange ganger noe skal gjentas.
- Bruk `while` når du skal gjenta noe *til* noe skjer.

En `while`-løkke ser slik ut:

    while <betingelse>:
        <kode som skal gjentas>
    """


class LokkerSomVenterPaBrukeren(Page):
    title = "Løkker som venter på brukeren"

    class passord(VerbatimStep):
        """
`while` passer perfekt når et program skal spørre brukeren om noe helt til svaret er riktig. Du vet jo ikke hvor mange forsøk brukeren trenger.

Kjør dette programmet og prøv noen gale passord før du skriver det riktige:

    __copyable__
    __program_indented__
        """

        stdin_input = ["hemmelig", "Python", "python"]

        def program(self):
            print('Skriv passordet:')
            svar = input()
            while svar != 'python':
                print('Feil, prøv igjen:')
                svar = input()
            print('Velkommen inn!')

    class summer_til_null(ExerciseStep):
        """
Legg merke til at `svar = input()` står to steder: én gang før løkken og én gang til slutt inne i løkken. Den første gir `svar` en verdi som betingelsen kan sjekke. Den andre henter et nytt svar før betingelsen sjekkes igjen.

Dette mønsteret er vanlig:

    <hent første verdi>
    while <verdien ikke er ferdig>:
        <bruk verdien>
        <hent neste verdi>

Skriv et program som leser inn hele tall fra brukeren, ett om gangen, helt til brukeren skriver `0`. Da skal programmet skrive ut summen av tallene.

For eksempel skal inndataene `3`, `4`, `10` og `0` gi utskriften:

    17

Husk at `input()` alltid gir en streng. Bruk `int()` for å gjøre den om til et tall.
        """

        stdin_input = ["3", "4", "10", "0"]

        hints = """
Følg mønsteret fra passordprogrammet.
Før løkken trenger du en variabel for summen, som starter på 0.
Før løkken leser du også inn det første tallet med `int(input())`.
Løkken skal gå så lenge tallet ikke er 0.
Inne i løkken legger du tallet til summen.
Til slutt inne i løkken leser du inn neste tall på samme måte som før løkken.
Etter løkken skriver du ut summen.
        """

        parsons_solution = True

        def solution(self):
            summen = 0
            tall = int(input())
            while tall != 0:
                summen = summen + tall
                tall = int(input())
            print(summen)

        @classmethod
        def generate_inputs(cls):
            tall = [str(randint(1, 50)) for _ in range(randint(0, 6))]
            return {"stdin_input": tall + ["0"]}

        tests = [
            ({"stdin_input": ["3", "4", "10", "0"]},
             "<input: 3>\n<input: 4>\n<input: 10>\n<input: 0>\n17"),
            ({"stdin_input": ["0"]},
             "<input: 0>\n0"),
            ({"stdin_input": ["5", "-2", "0"]},
             "<input: 5>\n<input: -2>\n<input: 0>\n3"),
        ]

    final_text = """
Flott! Programmet ditt fungerer uansett hvor mange tall brukeren skriver inn. Det hadde ikke vært mulig med en vanlig `for`-løkke over en liste, fordi listen ikke finnes før brukeren har skrevet tallene.
    """


class BreakOgContinue(Page):
    title = "Avbryte og hoppe over: `break` og `continue`"

    class while_true(VerbatimStep):
        """
Du har sett `break` før: den avslutter en løkke med en gang. Sammen med `while True` gir den en annen måte å skrive løkker som venter på brukeren.

`while True` er en løkke som i utgangspunktet aldri stopper, fordi `True` alltid er sann. Det er `break` som avslutter den. Kjør programmet og skriv noen ord før du skriver `slutt`:

    __copyable__
    __program_indented__
        """

        stdin_input = ["hei", "på", "deg", "slutt"]

        def program(self):
            while True:
                tekst = input()
                if tekst == 'slutt':
                    break
                print('Du skrev: ' + tekst)
            print('Ferdig!')

    class gjettespill(ExerciseStep):
        """
Med `while True` slipper du å lese inn den første verdien før løkken. I stedet sjekker du inne i løkken om det er på tide å stoppe.

Nå skal du lage et gjettespill. Variabelen `hemmelig` er tallet brukeren skal gjette. Programmet skal:

1. Lese inn et tall fra brukeren.
2. Skrive ut `For lavt` hvis tallet er mindre enn `hemmelig`, og `For høyt` hvis det er større.
3. Gjenta til brukeren gjetter riktig.
4. Da skal det skrive ut `Riktig! Du brukte X forsøk.`, der X er antall forsøk.

For eksempel skal

    __copyable__
    hemmelig = 7

og inndataene `5`, `9` og `7` gi:

    For lavt
    For høyt
    Riktig! Du brukte 3 forsøk.
        """

        stdin_input = ["5", "9", "7"]

        hints = """
Start med en variabel som teller forsøkene, og som starter på 0.
Bruk `while True:` for å gjenta.
Inne i løkken leser du et tall med `int(input())` og øker telleren med 1.
Sjekk først om tallet er lik `hemmelig`.
Hvis det er riktig, skriver du ut meldingen med en f-streng og avslutter løkken med `break`.
Hvis ikke, bruker du `if` og `else` for å skrive ut `For lavt` eller `For høyt`.
Pass på at `break` står inne i den samme `if`-blokken som skriver ut `Riktig!`.
        """

        parsons_solution = True

        def solution(self, hemmelig: int):
            forsok = 0
            while True:
                gjett = int(input())
                forsok = forsok + 1
                if gjett == hemmelig:
                    print(f'Riktig! Du brukte {forsok} forsøk.')
                    break
                if gjett < hemmelig:
                    print('For lavt')
                else:
                    print('For høyt')

        @classmethod
        def generate_inputs(cls):
            hemmelig = randint(1, 100)
            gjett = [str(randint(1, 100)) for _ in range(randint(0, 5))]
            return {"stdin_input": gjett + [str(hemmelig)], "hemmelig": hemmelig}

        tests = [
            ({"stdin_input": ["5", "9", "7"], "hemmelig": 7},
             "<input: 5>\nFor lavt\n<input: 9>\nFor høyt\n<input: 7>\nRiktig! Du brukte 3 forsøk."),
            ({"stdin_input": ["42"], "hemmelig": 42},
             "<input: 42>\nRiktig! Du brukte 1 forsøk."),
            ({"stdin_input": ["100", "1", "50", "60"], "hemmelig": 60},
             "<input: 100>\nFor høyt\n<input: 1>\nFor lavt\n<input: 50>\nFor lavt\n<input: 60>\nRiktig! Du brukte 4 forsøk."),
        ]

    class continue_eksempel(VerbatimStep):
        """
Et ordentlig spill! Prøv det gjerne selv med et annet hemmelig tall.

`break` avslutter hele løkken. Noen ganger vil du bare hoppe over *resten av denne runden* og gå videre til neste. Det gjør `continue`. Kjør dette:

__program_indented__
        """

        predicted_output_choices = [
            "8\n3\n5",
            "8\n-2\n3\n-7\n5",
            "-2\n-7",
            "8",
            "8\n3\n5\n-2\n-7",
        ]

        def program(self):
            tall = [8, -2, 3, -7, 5]
            for x in tall:
                if x < 0:
                    continue
                print(x)

    final_text = """
Når `x` er negativt, hopper `continue` over `print(x)` og går rett til neste tall i listen. Løkken fortsetter, i motsetning til med `break`.

Du kunne fått samme resultat med `if x >= 0: print(x)`. `continue` er nyttig når løkken har mye kode, og du vil avvise uønskede verdier tidlig i stedet for å legge resten av koden i en stor `if`-blokk.

`break` og `continue` virker i både `for`- og `while`-løkker.
    """


class TelleMedEnumerate(Page):
    title = "Telle med `enumerate`"

    class med_range_len(VerbatimStep):
        """
Ofte vil du vite både *hvilket nummer* et element har og *hva* elementet er. Det har du gjort før med `range(len(...))`:

__program_indented__
        """

        predicted_output_choices = [
            "0 eple\n1 banan\n2 kiwi",
            "1 eple\n2 banan\n3 kiwi",
            "eple\nbanan\nkiwi",
            "0\n1\n2",
        ]

        def program(self):
            frukter = ['eple', 'banan', 'kiwi']
            for i in range(len(frukter)):
                print(i, frukter[i])

    class forste_enumerate(VerbatimStep):
        """
Det fungerer, men Python har en enklere måte: `enumerate`. Kjør dette:

__program_indented__
        """

        predicted_output_choices = [
            "0 eple\n1 banan\n2 kiwi",
            "1 eple\n2 banan\n3 kiwi",
            "eple\nbanan\nkiwi",
            "0\n1\n2",
        ]

        def program(self):
            frukter = ['eple', 'banan', 'kiwi']
            for i, frukt in enumerate(frukter):
                print(i, frukt)

    class enumerate_fra_en(VerbatimStep):
        """
Samme utskrift! `enumerate(frukter)` gir deg ett *par* for hvert element: nummeret og elementet. Fordi det står to variabler mellom `for` og `in`, får `i` nummeret og `frukt` elementet i hver runde.

Nummereringen starter på 0, slik som indeksene i en liste. Vil du starte på 1, gir du `enumerate` et ekstra argument:

__program_indented__
        """

        predicted_output_choices = [
            "0 eple\n1 banan\n2 kiwi",
            "1 eple\n2 banan\n3 kiwi",
            "1 banan\n2 kiwi",
            "2 eple\n3 banan\n4 kiwi",
        ]

        def program(self):
            frukter = ['eple', 'banan', 'kiwi']
            for i, frukt in enumerate(frukter, 1):
                print(i, frukt)

    class resultatliste(ExerciseStep):
        """
Listen `navn` inneholder deltakerne i et løp, i den rekkefølgen de kom i mål. Skriv et program som skriver ut en resultatliste der hver linje starter med plasseringen, et punktum og et mellomrom.

For eksempel skal

    __copyable__
    navn = ['Ola', 'Kari', 'Ahmed']

gi:

    1. Ola
    2. Kari
    3. Ahmed

Bruk `enumerate`.
        """

        hints = """
Bruk en `for`-løkke med `enumerate(navn)`.
Du trenger to variabler mellom `for` og `in`: én for plasseringen og én for navnet.
Plasseringen skal starte på 1, ikke 0.
Gi `enumerate` et ekstra argument for å starte på 1.
Bruk en f-streng for å sette sammen plassering, punktum og navn.
Hver linje skal se slik ut: `f'{plass}. {person}'`.
        """

        def solution(self, navn: List[str]):
            for plass, person in enumerate(navn, 1):
                print(f'{plass}. {person}')

        tests = [
            (["Ola", "Kari", "Ahmed"], "1. Ola\n2. Kari\n3. Ahmed"),
            (["Sofie"], "1. Sofie"),
            ([], ""),
        ]

    final_text = """
Fint! `enumerate` gjør koden kortere og lettere å lese enn `range(len(...))`, og du slipper å skrive `navn[i]`.
    """


class ToListerMedZip(Page):
    title = "Gå gjennom to lister med `zip`"

    class forste_zip(VerbatimStep):
        """
Noen ganger har du to lister som hører sammen, slik at element nummer 0 i den ene hører til element nummer 0 i den andre. Med `zip` kan du gå gjennom begge samtidig:

__program_indented__
        """

        predicted_output_choices = [
            "Ola: 12\nKari: 17\nAhmed: 9",
            "Ola: 12\nOla: 17\nOla: 9",
            "Ola\nKari\nAhmed\n12\n17\n9",
            "Ola: 9\nKari: 17\nAhmed: 12",
        ]

        def program(self):
            navn = ['Ola', 'Kari', 'Ahmed']
            poeng = [12, 17, 9]
            for person, p in zip(navn, poeng):
                print(f'{person}: {p}')

    class handlekurv(ExerciseStep):
        """
`zip` fungerer som en glidelås: den henter ett element fra hver liste og setter dem sammen til et par. Akkurat som med `enumerate` kan du pakke ut paret i to variabler.

Listen `priser` inneholder prisen på hver vare i en handlekurv, og `antall` hvor mange du kjøper av hver vare. Skriv et program som skriver ut hva du må betale til sammen.

For eksempel skal

    __copyable__
    priser = [20, 35, 10]
    antall = [2, 1, 3]

gi:

    105

fordi 2 · 20 + 1 · 35 + 3 · 10 = 105.

Bruk `zip`.
        """

        hints = """
Start med en variabel for totalen som er 0.
Bruk en `for`-løkke med `zip(priser, antall)`.
Du trenger to variabler mellom `for` og `in`: én for prisen og én for antallet.
I hver runde ganger du prisen med antallet.
Legg produktet til totalen.
Skriv ut totalen etter løkken.
        """

        parsons_solution = True

        def solution(self, priser: List[int], antall: List[int]):
            total = 0
            for pris, mengde in zip(priser, antall):
                total = total + pris * mengde
            print(total)

        @classmethod
        def generate_inputs(cls):
            lengde = randint(1, 6)
            return {
                "priser": [randint(1, 100) for _ in range(lengde)],
                "antall": [choice([1, 1, 2, 3, 5]) for _ in range(lengde)],
            }

        tests = [
            (([20, 35, 10], [2, 1, 3]), "105"),
            (([99], [1]), "99"),
            (([5, 5, 5], [0, 0, 4]), "20"),
            (([], []), "0"),
        ]

    final_text = """
Supert! Nå kjenner du fire nye verktøy for løkker:

- `while` gjentar så lenge en betingelse er sann.
- `continue` hopper til neste runde.
- `enumerate` gir deg nummeret sammen med elementet.
- `zip` går gjennom flere lister samtidig.

Sammen med `break` og `for` har du nå alt du trenger for å skrive løkker for nesten alle slags problemer.
    """
