# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
import ast
import math
from random import randint, choice
from typing import List

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page, Disallowed

TITTEL = "Matematikk med Python"
NIVAA = "Viderekommende"


def er_kvadratrot(node):
    if isinstance(node, ast.Attribute):
        return node.attr == "sqrt"
    if isinstance(node, ast.Name):
        return node.id == "sqrt"
    return (
        isinstance(node, ast.BinOp)
        and isinstance(node.op, ast.Pow)
        and isinstance(node.right, ast.Constant)
        and node.right.value == 0.5
    )


class Verditabeller(Page):
    title = "Funksjoner og verditabeller"

    class funksjon_i_python(VerbatimStep):
        """
I matematikken skriver vi funksjoner som `f(x) = x² - 3x`. I Python skriver vi den samme funksjonen med `def` og `return`, slik du lærte i kapittel 9.

Legg merke til to ting:

- `x²` skrives `x ** 2`.
- `3x` må skrives `3 * x`. Python gjetter aldri at to ting skal ganges.

Hva tror du programmet skriver ut?

__program_indented__
        """

        predicted_output_choices = [
            "0\n4",
            "0\n-4",
            "-2\n4",
            "0\n28",
        ]

        def program(self):
            def f(x):
                return x ** 2 - 3 * x

            print(f(0))
            print(f(4))

    class andregradsfunksjon(Oving):
        """
Skriv en funksjon `f(x)` som returnerer verdien av

    f(x) = x² - 4x + 3

For eksempel skal `f(0)` returnere `3`, og `f(2)` skal returnere `-1`.
        """

        requirements = "Funksjonen `f(x)` skal *returnere* verdien av `x² - 4x + 3`."

        hints = """
Start med `def f(x):`.
`x²` skrives `x ** 2` i Python.
`4x` skrives `4 * x`.
Sett sammen hele uttrykket: `x ** 2 - 4 * x + 3`.
Husk `return` foran uttrykket.
        """

        def solution(self):
            def f(x: int):
                return x ** 2 - 4 * x + 3

            return f

        @classmethod
        def generate_inputs(cls):
            return {"x": randint(-10, 10)}

        tests = [
            (0, 3),
            (1, 0),
            (2, -1),
            (5, 8),
            (-2, 15),
        ]

        class hatt_i_stedet_for_potens(MessageStep, ExerciseStep):
            """
I Python betyr `^` ikke «opphøyd i». Det er en helt annen operasjon. Bruk `**` for potenser.
            """

            def solution(self):
                def f(x: int):
                    return x ^ 2 - 4 * x + 3

                return f

        class skriver_ut(MessageStep, ExerciseStep):
            """
Funksjonen skal *returnere* verdien med `return`, ikke skrive den ut med `print`.
            """

            def solution(self):
                def f(x: int):
                    print(x ** 2 - 4 * x + 3)

                return f

    class verditabell_eksempel(VerbatimStep):
        """
En *verditabell* viser funksjonsverdien for mange `x`-verdier. Med en `for`-løkke kan Python lage tabellen for deg.

Hva skriver dette programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "-2 -3\n-1 -1\n0 1\n1 3\n2 5",
            "-2 -3\n-1 -1\n0 1\n1 3",
            "-2 -4\n-1 -2\n0 0\n1 2\n2 4",
            "-3\n-1\n1\n3\n5",
        ]

        def program(self):
            def f(x):
                return 2 * x + 1

            for x in range(-2, 3):
                print(x, f(x))

    class verditabell(Oving):
        """
Nå skal du lage en verditabell selv.

Skriv et program som skriver ut `x` og `f(x)` for alle heltall `x` fra og med `start` til og med `slutt`, der

    f(x) = x² - 4x + 3

Skriv ut én linje for hver `x`, med `x` og `f(x)` skilt med et mellomrom. For eksempel skal

    __copyable__
    start = 0
    slutt = 4

gi:

    0 3
    1 0
    2 -1
    3 0
    4 3

Programmet skal starte med `start` og `slutt`. Definer funksjonen `f` på linjene under.
        """

        hints = """
Definer først funksjonen `f(x)` slik du gjorde i forrige oppgave.
Bruk en `for`-løkke med `range`.
Husk at `range(start, slutt)` stopper *før* `slutt`.
For å få med `slutt` må du skrive `range(start, slutt + 1)`.
Inni løkken skriver du ut `x` og `f(x)` med `print(x, f(x))`.
        """

        def solution(self, start: int, slutt: int):
            def f(x):
                return x ** 2 - 4 * x + 3

            for x in range(start, slutt + 1):
                print(x, f(x))

        @classmethod
        def generate_inputs(cls):
            start = randint(-5, 3)
            return {"start": start, "slutt": start + randint(0, 6)}

        tests = [
            ((0, 4), "0 3\n1 0\n2 -1\n3 0\n4 3"),
            ((-2, 1), "-2 15\n-1 8\n0 3\n1 0"),
            ((3, 3), "3 0"),
        ]

        class mangler_slutt(MessageStep, ExerciseStep):
            """
Den siste linjen mangler. `range(start, slutt)` stopper før `slutt`, så du må legge til `1`.
            """

            def solution(self, start: int, slutt: int):
                def f(x):
                    return x ** 2 - 4 * x + 3

                for x in range(start, slutt):
                    print(x, f(x))

    class flyttall_unoyaktig(VerbatimStep):
        """
I matematikken trenger vi ofte `x`-verdier som ikke er heltall. Før vi går videre, må du vite én ting om desimaltall i Python.

Kjør programmet under:

__program_indented__
        """

        predicted_output_choices = [
            "0.3\n0.3",
            "0.30000000000000004\n0.3",
            "0.3\n0.30000000000000004",
            "0.30000000000000004\n0.30000000000000004",
        ]

        def program(self):
            print(0.1 + 0.2)
            print(round(0.1 + 0.2, 4))

    class halve_steg(VerbatimStep):
        """
Datamaskinen lagrer desimaltall i totallsystemet, og `0.1` kan ikke lagres helt nøyaktig der, på samme måte som `1/3` ikke kan skrives nøyaktig med desimaler. Feilen er bitte liten, men den kan synes i utskriften. Derfor runder vi av svarene med `round` i dette kapitlet.

`range` fungerer bare med heltall. Vil du ha `x`-verdier med halve steg, kan du la løkken telle med heltall og regne ut `x` fra telleren. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "0.0 0.0\n0.5 0.25\n1.0 1.0\n1.5 2.25\n2.0 4.0",
            "0 0\n1 1\n2 4\n3 9\n4 16",
            "0.0 0.0\n0.5 0.25\n1.0 1.0\n1.5 2.25",
            "0.0 0.0\n0.5 1.0\n1.0 2.0\n1.5 3.0\n2.0 4.0",
        ]

        def program(self):
            for i in range(5):
                x = i * 0.5
                print(x, x ** 2)

    final_text = """
Bra! Nå kan du skrive matematiske funksjoner i Python og lage verditabeller.

Husk de to vanligste feilene: `x²` skrives `x ** 2`, og `3x` skrives `3 * x`.

På neste side bruker vi løkker til å regne ut summer og følger.
    """


class SummerOgFolger(Page):
    title = "Summer og følger"

    class summere_i_lokke(VerbatimStep):
        """
For å regne ut en sum som `1 + 2 + 3 + 4 + 5` starter vi med en variabel som er `0`, og legger til ett ledd om gangen i en løkke.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["15", "10", "5", "120"]

        def program(self):
            summen = 0
            for k in range(1, 6):
                summen = summen + k
            print(summen)

    class innebygd_sum(VerbatimStep):
        """
Python har også den innebygde funksjonen `sum`, som legger sammen alle tallene i en liste eller en `range`.

Det fortelles at matematikeren Gauss fikk i oppgave på skolen å legge sammen alle tallene fra 1 til 100. Han var ferdig nesten med en gang. Hva blir svaret?

__program_indented__
        """

        predicted_output_choices = ["5050", "4950", "10100", "100"]

        def program(self):
            tall = range(1, 101)
            print(sum(tall))

    class sum_kvadrater(Oving):
        """
Ikke alle summer har en så enkel formel. Skriv en funksjon `sum_kvadrater(n)` som returnerer summen

    1² + 2² + 3² + ... + n²

For eksempel skal `sum_kvadrater(3)` returnere `14`, fordi `1 + 4 + 9 = 14`. Hvis `n` er `0`, skal funksjonen returnere `0`.
        """

        requirements = "Funksjonen `sum_kvadrater(n)` skal *returnere* summen av kvadratene av alle heltall fra 1 til og med `n`."

        hints = """
Lag en variabel `summen = 0` før løkken.
Bruk en `for`-løkke over tallene fra 1 til og med `n`.
`range(1, n)` stopper før `n`. Du trenger `range(1, n + 1)`.
Inni løkken legger du til `k ** 2` i `summen`.
Returner `summen` etter løkken.
        """

        parsons_solution = True

        def solution(self):
            def sum_kvadrater(n: int):
                summen = 0
                for k in range(1, n + 1):
                    summen = summen + k ** 2
                return summen

            return sum_kvadrater

        @classmethod
        def generate_inputs(cls):
            return {"n": randint(0, 30)}

        tests = [
            (1, 1),
            (3, 14),
            (10, 385),
            (0, 0),
        ]

        class ett_ledd_for_lite(MessageStep, ExerciseStep):
            """
Det siste leddet mangler. `range(1, n)` stopper før `n`.
            """

            def solution(self):
                def sum_kvadrater(n: int):
                    summen = 0
                    for k in range(1, n):
                        summen = summen + k ** 2
                    return summen

                return sum_kvadrater

        class ikke_kvadrert(MessageStep, ExerciseStep):
            """
Du legger sammen tallene, men hvert ledd skal opphøyes i andre først.
            """

            def solution(self):
                def sum_kvadrater(n: int):
                    summen = 0
                    for k in range(1, n + 1):
                        summen = summen + k
                    return summen

                return sum_kvadrater

    class aritmetisk_folge(Oving):
        """
I en *aritmetisk følge* øker hvert ledd med det samme tallet `d`. Følgen 2, 5, 8, 11, 14 har første ledd `a1 = 2` og differanse `d = 3`.

Skriv en funksjon `aritmetisk_folge(a1, d, n)` som returnerer en liste med de `n` første leddene.

For eksempel skal `aritmetisk_folge(2, 3, 5)` returnere `[2, 5, 8, 11, 14]`.
        """

        requirements = "Funksjonen `aritmetisk_folge(a1, d, n)` skal *returnere* en liste med de `n` første leddene i den aritmetiske følgen."

        hints = """
Lag en tom liste `folge = []` og en variabel `ledd` som starter på `a1`.
Bruk en `for`-løkke som går `n` ganger, for eksempel `for _ in range(n):`. Navnet `_` er vanlig for en variabel du ikke trenger å bruke.
Inni løkken legger du `ledd` til i listen med `.append(...)`.
Etterpå øker du `ledd` med `d`.
Returner listen etter løkken.
        """

        parsons_solution = True

        def solution(self):
            def aritmetisk_folge(a1: int, d: int, n: int):
                folge = []
                ledd = a1
                for _ in range(n):
                    folge.append(ledd)
                    ledd = ledd + d
                return folge

            return aritmetisk_folge

        @classmethod
        def generate_inputs(cls):
            return {"a1": randint(-10, 10), "d": randint(-5, 5), "n": randint(0, 8)}

        tests = [
            ((2, 3, 5), [2, 5, 8, 11, 14]),
            ((10, -2, 4), [10, 8, 6, 4]),
            ((1, 1, 1), [1]),
            ((7, 4, 0), []),
        ]

        class okte_for_forste(MessageStep, ExerciseStep):
            """
Det første leddet i listen skal være `a1`. Legg leddet til i listen *før* du øker det med `d`.
            """

            def solution(self):
                def aritmetisk_folge(a1: int, d: int, n: int):
                    folge = []
                    ledd = a1
                    for _ in range(n):
                        ledd = ledd + d
                        folge.append(ledd)
                    return folge

                return aritmetisk_folge

    class delsum(Oving):
        """
Noen summer med uendelig mange ledd har likevel en endelig verdi. Se på summen

    1/2 + 1/4 + 1/8 + 1/16 + ...

Skriv en funksjon `delsum(n)` som returnerer summen av de `n` første leddene, rundet av til seks desimaler. Ledd nummer `k` er `1 / 2 ** k`.

For eksempel skal `delsum(3)` returnere `0.875`, fordi `0.5 + 0.25 + 0.125 = 0.875`.
        """

        requirements = "Funksjonen `delsum(n)` skal *returnere* summen av `1 / 2 ** k` for `k` fra 1 til og med `n`, rundet av til seks desimaler."

        hints = """
Lag en variabel `summen = 0` før løkken.
La `k` gå fra 1 til og med `n` med `range(1, n + 1)`.
Inni løkken legger du til `1 / 2 ** k`.
Python regner ut `2 ** k` før delingen, så du trenger ingen ekstra parentes.
Rund av med `round(summen, 6)` når du returnerer.
        """

        parsons_solution = True

        def solution(self):
            def delsum(n: int):
                summen = 0
                for k in range(1, n + 1):
                    summen = summen + 1 / 2 ** k
                return round(summen, 6)

            return delsum

        @classmethod
        def generate_inputs(cls):
            return {"n": randint(1, 30)}

        tests = [
            (1, 0.5),
            (2, 0.75),
            (3, 0.875),
            (10, 0.999023),
            (30, 1.0),
        ]

        class starter_paa_null(MessageStep, ExerciseStep):
            """
Første ledd skal være `1/2`, altså `k = 1`. Når `k` starter på `0`, kommer `1 / 2 ** 0 = 1` med i summen.
            """

            def solution(self):
                def delsum(n: int):
                    summen = 0
                    for k in range(n):
                        summen = summen + 1 / 2 ** k
                    return round(summen, 6)

                return delsum

    class harmonisk_rekke(Oving):
        """
Summen nærmer seg 1 uten å komme over. Slik er det ikke for alle rekker. Se på

    1/1 + 1/2 + 1/3 + 1/4 + ...

Leddene blir mindre og mindre, men summen vokser likevel forbi ethvert tall, bare veldig sakte.

Skriv et program som finner hvor mange ledd du må ta med før summen blir *større enn* `grense`. Du vet ikke på forhånd hvor mange ledd det blir, så bruk en `while`-løkke.

For eksempel skal

    __copyable__
    grense = 2

gi:

    4

fordi `1 + 1/2 + 1/3 ≈ 1.83` ikke er nok, mens `1 + 1/2 + 1/3 + 1/4 ≈ 2.08` er større enn 2.
        """

        hints = """
Du trenger to variabler før løkken: `summen = 0` og en teller `n = 0`.
Løkken skal gå så lenge summen *ikke* er større enn `grense`, altså `while summen <= grense:`.
Inni løkken øker du først `n` med 1.
Deretter legger du `1 / n` til summen.
Etter løkken skriver du ut `n`.
        """

        parsons_solution = True

        def solution(self, grense: int):
            summen = 0
            n = 0
            while summen <= grense:
                n = n + 1
                summen = summen + 1 / n
            print(n)

        @classmethod
        def generate_inputs(cls):
            return {"grense": randint(1, 6)}

        tests = {
            2: "4",
            1: "2",
            3: "11",
            5: "83",
        }

        class mindre_enn(MessageStep, ExerciseStep):
            """
Summen skal bli *større enn* `grense`. Med `while summen < grense:` stopper løkken allerede når summen er lik `grense`. Prøv med `grense = 1`.
            """

            def solution(self, grense: int):
                summen = 0
                n = 0
                while summen < grense:
                    n = n + 1
                    summen = summen + 1 / n
                print(n)

    final_text = """
Flott! Du har regnet med summer og følger på to måter: med en `for`-løkke når antall ledd er kjent, og med en `while`-løkke når du leter etter et antall ledd.

Den siste rekken heter den *harmoniske rekken*. Prøv `grense = 10` og se hvor mange ledd som trengs.

På neste side bruker vi en løkke til å løse likninger.
    """


class Halveringsmetoden(Page):
    title = "Halveringsmetoden"

    class fortegn(VerbatimStep):
        """
Mange likninger kan ikke løses med en formel. Da kan Python finne en tilnærmet løsning.

Å løse likningen `x² = 2` er det samme som å finne et *nullpunkt* til funksjonen `f(x) = x² - 2`, altså en `x` der `f(x) = 0`.

Hvis `f(a)` og `f(b)` har ulikt fortegn, må grafen krysse `x`-aksen et sted mellom `a` og `b` (så lenge grafen henger sammen). Ulikt fortegn kan vi sjekke ved å gange verdiene: produktet er negativt bare når den ene er positiv og den andre negativ.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "-1 2\nTrue",
            "-1 2\nFalse",
            "1 2\nFalse",
            "-1 -2\nTrue",
        ]

        def program(self):
            def f(x):
                return x ** 2 - 2

            print(f(1), f(2))
            print(f(1) * f(2) < 0)

    class fortegnsskifte(Oving):
        """
Funksjonen `f(x) = x² - 2` skifter altså fortegn mellom 1 og 2, så det finnes et nullpunkt der.

Skriv et program som går gjennom alle heltall `x` fra og med `start` og opp til `slutt`, og skriver ut `x` og `x + 1` hver gang `f(x)` og `f(x + 1)` har ulikt fortegn.

For eksempel skal

    __copyable__
    start = -3
    slutt = 3

gi:

    -2 -1
    1 2

Programmet skal starte med `start` og `slutt`. Definer funksjonen `f` på linjene under.
        """

        hints = """
Definer `f(x)` som returnerer `x ** 2 - 2`.
Bruk `for x in range(start, slutt):`. Da blir `x + 1` aldri større enn `slutt`.
Inni løkken sjekker du om `f(x) * f(x + 1) < 0`.
Hvis det er sant, skriver du ut `x` og `x + 1` med `print(x, x + 1)`.
        """

        parsons_solution = True

        def solution(self, start: int, slutt: int):
            def f(x):
                return x ** 2 - 2

            for x in range(start, slutt):
                if f(x) * f(x + 1) < 0:
                    print(x, x + 1)

        @classmethod
        def generate_inputs(cls):
            start = randint(-6, 1)
            return {"start": start, "slutt": start + randint(2, 7)}

        tests = [
            ((-3, 3), "-2 -1\n1 2"),
            ((0, 5), "1 2"),
            ((-6, -1), "-2 -1"),
            ((-2, 2), "-2 -1\n1 2"),
        ]

        class storre_enn_null(MessageStep, ExerciseStep):
            """
Produktet `f(x) * f(x + 1)` er *negativt* når fortegnene er ulike. Sjekk om det er mindre enn `0`.
            """

            def solution(self, start: int, slutt: int):
                def f(x):
                    return x ** 2 - 2

                for x in range(start, slutt):
                    if f(x) * f(x + 1) > 0:
                        print(x, x + 1)

    class en_halvering(VerbatimStep):
        """
Nå vet vi at et nullpunkt ligger mellom `a = 1` og `b = 2`. Idéen i *halveringsmetoden* er å se på midtpunktet `m` mellom `a` og `b`:

- Hvis `f(a)` og `f(m)` har ulikt fortegn, ligger nullpunktet mellom `a` og `m`. Da flytter vi `b` til `m`.
- Ellers ligger nullpunktet mellom `m` og `b`. Da flytter vi `a` til `m`.

Uansett er intervallet blitt halvparten så langt. Kjør programmet og se hvor nullpunktet havner etter én halvering:

__program_indented__
        """

        predicted_output_choices = [
            "1 1.5",
            "1.5 2",
            "1 2",
            "1.25 1.5",
        ]

        def program(self):
            def f(x):
                return x ** 2 - 2

            a = 1
            b = 2
            m = (a + b) / 2
            if f(a) * f(m) < 0:
                b = m
            else:
                a = m
            print(a, b)

    class halveringslokke(VerbatimStep):
        """
`f(1.5) = 0.25` er positiv, så nullpunktet ligger mellom `1` og `1.5`.

Nå gjentar vi halveringen i en løkke. Kjør programmet og se hvordan `a` og `b` kommer nærmere hverandre:

__program_indented__
        """

        def program(self):
            def f(x):
                return x ** 2 - 2

            a = 1
            b = 2
            for i in range(10):
                m = (a + b) / 2
                if f(a) * f(m) < 0:
                    b = m
                else:
                    a = m
                print(a, b)

    class halvering(Oving):
        """
Etter ti halveringer er intervallet bare `1/1024` langt. Både `a` og `b` nærmer seg `√2 ≈ 1.41421`.

Nå skal du skrive halveringsmetoden selv, med en `while`-løkke i stedet for et fast antall runder.

Skriv et program som finner nullpunktet til `f(x) = x² - 2` mellom `a` og `b`:

- Halver intervallet så lenge `b - a > 0.000001`.
- Skriv til slutt ut midtpunktet `(a + b) / 2`, rundet av til fire desimaler.

Du kan anta at `f(a)` og `f(b)` har ulikt fortegn. For eksempel skal

    __copyable__
    a = 1
    b = 2

gi:

    1.4142

Programmet skal starte med `a` og `b`. Definer funksjonen `f` på linjene under.
        """

        hints = """
Programmet ligner veldig på det forrige. Bytt ut `for`-løkken med en `while`-løkke.
Betingelsen er `while b - a > 0.000001:`.
Inni løkken regner du ut `m = (a + b) / 2`.
Hvis `f(a) * f(m) < 0`, setter du `b = m`. Ellers setter du `a = m`.
Etter løkken skriver du ut `round((a + b) / 2, 4)`.
        """

        parsons_solution = True

        def solution(self, a: float, b: float):
            def f(x):
                return x ** 2 - 2

            while b - a > 0.000001:
                m = (a + b) / 2
                if f(a) * f(m) < 0:
                    b = m
                else:
                    a = m
            print(round((a + b) / 2, 4))

        @classmethod
        def generate_inputs(cls):
            a = randint(-1, 1)
            b = randint(2, 5)
            if choice([True, False]):
                a, b = -b, -a
            return {"a": a, "b": b}

        tests = [
            ((1, 2), "1.4142"),
            ((0, 3), "1.4142"),
            ((-2, -1), "-1.4142"),
            ((-3, 0), "-1.4142"),
        ]

        class byttet_om(MessageStep, ExerciseStep):
            """
Når `f(a)` og `f(m)` har ulikt fortegn, ligger nullpunktet mellom `a` og `m`. Da er det `b` som skal flyttes til `m`, ikke `a`.
            """

            def solution(self, a: float, b: float):
                def f(x):
                    return x ** 2 - 2

                while b - a > 0.000001:
                    m = (a + b) / 2
                    if f(a) * f(m) < 0:
                        a = m
                    else:
                        b = m
                print(round((a + b) / 2, 4))

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Rund av svaret til fire desimaler med `round(..., 4)`.
            """

            def solution(self, a: float, b: float):
                def f(x):
                    return x ** 2 - 2

                while b - a > 0.000001:
                    m = (a + b) / 2
                    if f(a) * f(m) < 0:
                        b = m
                    else:
                        a = m
                print((a + b) / 2)

    class tredjegradslikning(Oving):
        """
Svaret stemmer med `math.sqrt(2)`. Men halveringsmetoden virker også der vi ikke har noen formel.

Bruk metoden til å løse likningen

    x³ + x = 5

Skriv likningen om slik at høyre side er `0`, og la `f(x)` være venstre side. Ellers skal programmet gjøre det samme som i forrige oppgave: halver så lenge `b - a > 0.000001`, og skriv ut midtpunktet rundet av til fire desimaler. For eksempel skal

    __copyable__
    a = 1
    b = 2

gi:

    1.516

(`round` tar ikke med nuller til slutt, så `1.5160` skrives `1.516`.)
        """

        hints = """
Trekk `5` fra begge sider: `x³ + x - 5 = 0`.
Da er `f(x) = x ** 3 + x - 5`.
Resten av programmet er det samme som i forrige oppgave.
Du kan kopiere løkken og bare bytte ut funksjonen.
        """

        parsons_solution = True

        def solution(self, a: float, b: float):
            def f(x):
                return x ** 3 + x - 5

            while b - a > 0.000001:
                m = (a + b) / 2
                if f(a) * f(m) < 0:
                    b = m
                else:
                    a = m
            print(round((a + b) / 2, 4))

        @classmethod
        def generate_inputs(cls):
            return {"a": randint(-3, 1), "b": randint(2, 6)}

        tests = [
            ((1, 2), "1.516"),
            ((0, 5), "1.516"),
            ((-1, 3), "1.516"),
        ]

        class glemt_minus_fem(MessageStep, ExerciseStep):
            """
Husk at likningen må skrives om slik at høyre side er `0`. Da blir `f(x) = x³ + x - 5`.
            """

            def solution(self, a: float, b: float):
                def f(x):
                    return x ** 3 + x

                while b - a > 0.000001:
                    m = (a + b) / 2
                    if f(a) * f(m) < 0:
                        b = m
                    else:
                        a = m
                print(round((a + b) / 2, 4))

    final_text = """
Bra jobbet! Halveringsmetoden er treg, men sikker: så lenge `f(a)` og `f(b)` har ulikt fortegn og grafen henger sammen, finner den et nullpunkt.

Legg merke til at antall halveringer ikke avhenger av funksjonen, bare av hvor langt intervallet er og hvor nøyaktig svaret skal bli. Et intervall med lengde 1 må halveres 20 ganger før lengden er under `0.000001`.

På neste side ser vi på en metode som er mye raskere.
    """


class NewtonsMetode(Page):
    title = "Newtons metode"

    class ett_newtonsteg(VerbatimStep):
        """
*Newtons metode* bruker den deriverte. Vi starter med en gjetning `x`, tegner tangenten i punktet `(x, f(x))` og ser hvor den krysser `x`-aksen. Det punktet er den nye gjetningen. Formelen er

    x_ny = x - f(x) / f'(x)

For `f(x) = x² - 2` er den deriverte `f'(x) = 2x`. I Python kaller vi den deriverte `fder`, fordi `'` ikke kan brukes i et navn.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["1.5", "0.5", "2.0", "1.0"]

        def program(self):
            def f(x):
                return x ** 2 - 2

            def fder(x):
                return 2 * x

            x = 1
            x = x - f(x) / fder(x)
            print(x)

    class newtonlokke(VerbatimStep):
        """
Etter ett steg er vi allerede på `1.5`. Kjør fem steg og se hvor fort det går:

__program_indented__
        """

        def program(self):
            def f(x):
                return x ** 2 - 2

            def fder(x):
                return 2 * x

            x = 1
            for i in range(5):
                x = x - f(x) / fder(x)
                print(x)

    class kvadratrot(Oving):
        """
Antall riktige desimaler omtrent dobles for hvert steg. Etter fem steg er svaret så nøyaktig som Python kan regne.

Den samme idéen kan finne kvadratroten av et hvilket som helst positivt tall `a`. Kvadratroten er nullpunktet til `f(x) = x² - a`, og den deriverte er `f'(x) = 2x`.

Skriv en funksjon `kvadratrot(a)` som

- starter med gjetningen `x = a`,
- gjør 20 Newton-steg `x = x - (x ** 2 - a) / (2 * x)`,
- returnerer `x` rundet av til seks desimaler.

For eksempel skal `kvadratrot(2)` returnere `1.414214`. Du skal ikke bruke `math.sqrt` eller `** 0.5`.
        """

        requirements = "Funksjonen `kvadratrot(a)` skal finne kvadratroten med 20 steg av Newtons metode, og *returnere* svaret rundet av til seks desimaler."

        hints = """
Start funksjonen med `def kvadratrot(a):` og sett `x = a`.
Bruk `for _ in range(20):` for å gjøre 20 steg.
Inni løkken skriver du `x = x - (x ** 2 - a) / (2 * x)`.
Parentesene er viktige: hele `x ** 2 - a` skal deles på hele `2 * x`.
Etter løkken returnerer du `round(x, 6)`.
        """

        disallowed = Disallowed(
            (ast.Attribute, ast.Name, ast.BinOp),
            predicate=er_kvadratrot,
            message="Målet er å regne ut kvadratroten med Newtons metode. Ikke bruk `sqrt` eller `** 0.5`.",
        )

        parsons_solution = True

        def solution(self):
            def kvadratrot(a: int):
                x = a
                for _ in range(20):
                    x = x - (x ** 2 - a) / (2 * x)
                return round(x, 6)

            return kvadratrot

        @classmethod
        def generate_inputs(cls):
            return {"a": randint(1, 100)}

        tests = [
            (2, 1.414214),
            (9, 3.0),
            (10, 3.162278),
            (1, 1.0),
            (100, 10.0),
        ]

        class return_i_lokken(MessageStep, ExerciseStep):
            """
Pass på innrykket til `return`. Nå stopper funksjonen etter bare ett steg.
            """

            def solution(self):
                def kvadratrot(a: int):
                    x = a
                    for _ in range(20):
                        x = x - (x ** 2 - a) / (2 * x)
                        return round(x, 6)

                return kvadratrot

    class newton_likning(Oving):
        """
Isaac Newton prøvde selv metoden på likningen

    x³ - 2x - 5 = 0

Her er `f(x) = x³ - 2x - 5` og `f'(x) = 3x² - 2`.

Skriv et program som starter med gjetningen `x0` og gjør Newton-steg så lenge `abs(f(x)) > 0.000001`, altså så lenge funksjonsverdien ikke er nær nok `0`. Skriv til slutt ut `x` rundet av til fire desimaler. For eksempel skal

    __copyable__
    x0 = 2

gi:

    2.0946

Programmet skal starte med `x0`. Definer `f` og `fder` på linjene under.
        """

        hints = """
Definer `f(x)` som returnerer `x ** 3 - 2 * x - 5`.
Definer `fder(x)` som returnerer `3 * x ** 2 - 2`.
Sett `x = x0` før løkken.
Bruk `while abs(f(x)) > 0.000001:`.
Inni løkken skriver du `x = x - f(x) / fder(x)`.
Etter løkken skriver du ut `round(x, 4)`.
        """

        parsons_solution = True

        def solution(self, x0: int):
            def f(x):
                return x ** 3 - 2 * x - 5

            def fder(x):
                return 3 * x ** 2 - 2

            x = x0
            while abs(f(x)) > 0.000001:
                x = x - f(x) / fder(x)
            print(round(x, 4))

        @classmethod
        def generate_inputs(cls):
            return {"x0": randint(2, 20)}

        tests = {
            2: "2.0946",
            3: "2.0946",
            10: "2.0946",
        }

    class newton_feiler(VerbatimStep):
        """
Newtons metode er rask, men den har en svakhet. Hva skjer hvis tangenten er vannrett, altså hvis `f'(x) = 0`?

Kjør programmet og se:

__program_indented__
        """

        predicted_output_choices = ["0", "1.4142", "-2.0"]
        correct_output = "Error"

        def program(self):
            def f(x):
                return x ** 2 - 2

            def fder(x):
                return 2 * x

            x = 0
            x = x - f(x) / fder(x)
            print(x)

    final_text = """
`ZeroDivisionError` betyr at programmet prøvde å dele på `0`. En vannrett tangent krysser aldri `x`-aksen, så metoden har ingen ny gjetning å gå til.

Sammenlignet med halveringsmetoden:

- **Halvering** er treg, men finner alltid et nullpunkt når du har et fortegnsskifte.
- **Newton** er svært rask, men trenger den deriverte og en god startgjetning, og kan feile.

På den siste siden regner vi ut den deriverte med Python i stedet for for hånd.
    """


class NumeriskDerivasjon(Page):
    title = "Numerisk derivasjon"

    class stigningstall(VerbatimStep):
        """
Den deriverte `f'(a)` er stigningstallet til tangenten i punktet `x = a`. Vi kan finne den tilnærmet ved å se på en *sekant* gjennom to punkter som ligger tett: `(a, f(a))` og `(a + h, f(a + h))`. Stigningstallet til sekanten er

    (f(a + h) - f(a)) / h

For `f(x) = x²` er `f'(3) = 6`. Hva gir sekanten med `h = 1`?

__program_indented__
        """

        predicted_output_choices = ["7.0", "6.0", "9.0", "16.0"]

        def program(self):
            def f(x):
                return x ** 2

            a = 3
            h = 1
            print((f(a + h) - f(a)) / h)

    class mindre_h(VerbatimStep):
        """
`7.0` er ikke `6`, men det er heller ikke langt unna. Hva skjer når `h` blir mindre?

__program_indented__
        """

        predicted_output_choices = [
            "1 7.0\n0.1 6.1\n0.01 6.01\n0.001 6.001",
            "1 7.0\n0.1 7.0\n0.01 7.0\n0.001 7.0",
            "1 6.0\n0.1 6.0\n0.01 6.0\n0.001 6.0",
            "1 7.0\n0.1 6.9\n0.01 6.99\n0.001 6.999",
        ]

        def program(self):
            def f(x):
                return x ** 2

            a = 3
            for h in [1, 0.1, 0.01, 0.001]:
                print(h, round((f(a + h) - f(a)) / h, 4))

    class derivert_tredjegrad(Oving):
        """
Jo mindre `h` er, jo nærmere kommer vi `f'(3) = 6`. Dette er nettopp definisjonen av den deriverte: grenseverdien når `h` går mot `0`.

Skriv et program som regner ut en tilnærmet verdi for `f'(a)` når `f(x) = x³`. Bruk `h = 0.0001` og skriv ut svaret rundet av til to desimaler. For eksempel skal

    __copyable__
    a = 2

gi:

    12.0

(Den eksakte verdien er `f'(2) = 3 · 2² = 12`.)

Programmet skal starte med `a`. Definer funksjonen `f` på linjene under.
        """

        hints = """
Definer `f(x)` som returnerer `x ** 3`.
Sett `h = 0.0001`.
Regn ut `(f(a + h) - f(a)) / h`.
Pass på parentesene: hele differansen skal deles på `h`.
Skriv ut svaret med `round(..., 2)`.
        """

        def solution(self, a: int):
            def f(x):
                return x ** 3

            h = 0.0001
            print(round((f(a + h) - f(a)) / h, 2))

        @classmethod
        def generate_inputs(cls):
            return {"a": randint(-5, 5)}

        tests = {
            2: "12.0",
            1: "3.0",
            -1: "3.0",
            0: "0.0",
            3: "27.0",
        }

        class mangler_parentes(MessageStep, ExerciseStep):
            """
Sjekk parentesene. Python deler før det trekker fra, så du må ha parentes rundt `f(a + h) - f(a)`.
            """

            def solution(self, a: int):
                def f(x):
                    return x ** 3

                h = 0.0001
                print(round(f(a + h) - f(a) / h, 2))

    class symmetrisk_differanse(VerbatimStep):
        """
Sekanten fra `a` til `a + h` ligger litt skjevt i forhold til tangenten. Vi får et bedre svar med den *symmetriske differansen*, der vi bruker ett punkt på hver side av `a`:

    (f(a + h) - f(a - h)) / (2h)

Sammenlign de to metodene for `f(x) = x³` i `a = 2` med `h = 0.1`. Husk at det riktige svaret er `12`.

__program_indented__
        """

        predicted_output_choices = [
            "12.61\n12.01",
            "12.01\n12.61",
            "12.61\n12.61",
            "12.0\n12.0",
        ]

        def program(self):
            def f(x):
                return x ** 3

            a = 2
            h = 0.1
            print(round((f(a + h) - f(a)) / h, 4))
            print(round((f(a + h) - f(a - h)) / (2 * h), 4))

    class derivert_kvadratrot(Oving):
        """
Den symmetriske differansen er mye nærmere `12` med samme `h`.

Nå skal du derivere `f(x) = √x` numerisk. Bruk den symmetriske differansen med `h = 0.001`, og skriv ut svaret rundet av til fire desimaler. For eksempel skal

    __copyable__
    a = 4

gi:

    0.25

Du kan sjekke svaret med derivasjonsregelen `f'(x) = 1 / (2√x)`.

Programmet skal starte med `a`. Skriv `import math` på linjen rett under, og bruk `math.sqrt` i funksjonen `f`.
        """

        hints = """
Skriv `import math` rett under `a = ...`.
Definer `f(x)` som returnerer `math.sqrt(x)`.
Sett `h = 0.001`.
Regn ut `(f(a + h) - f(a - h)) / (2 * h)`.
Husk parentes rundt `2 * h`. Ellers deler du på 2 og ganger med `h`.
Skriv ut svaret med `round(..., 4)`.
        """

        parsons_solution = True

        def solution(self, a: int):
            import math

            def f(x):
                return math.sqrt(x)

            h = 0.001
            print(round((f(a + h) - f(a - h)) / (2 * h), 4))

        @classmethod
        def generate_inputs(cls):
            return {"a": randint(1, 25)}

        tests = {
            4: "0.25",
            1: "0.5",
            9: "0.1667",
            2: "0.3536",
        }

        class mangler_parentes_nevner(MessageStep, ExerciseStep):
            """
Sett parentes rundt `2 * h`. Uten parentes deler Python på `2` og ganger deretter med `h`.
            """

            def solution(self, a: int):
                import math

                def f(x):
                    return math.sqrt(x)

                h = 0.001
                print(round((f(a + h) - f(a - h)) / 2 * h, 4))

    class fart_fritt_fall(Oving):
        """
Den deriverte forteller hvor fort noe endrer seg. Slipper du en stein, har den falt omtrent

    s(t) = 4.9 · t²

meter etter `t` sekunder. Farten etter `t` sekunder er den deriverte `s'(t)`.

Skriv en funksjon `fart(t)` som returnerer farten i meter per sekund etter `t` sekunder, rundet av til to desimaler. Bruk den symmetriske differansen med `h = 0.001`. Du kan regne ut `s` direkte i uttrykket eller lage en egen hjelpefunksjon.

For eksempel skal `fart(1)` returnere `9.8`.
        """

        requirements = "Funksjonen `fart(t)` skal *returnere* den numerisk deriverte av `4.9 * t ** 2` i punktet `t`, regnet med symmetrisk differanse og rundet av til to desimaler."

        hints = """
Start med `def fart(t):` og sett `h = 0.001`.
Strekningen ved tiden `t + h` er `4.9 * (t + h) ** 2`.
Strekningen ved tiden `t - h` er `4.9 * (t - h) ** 2`.
Trekk dem fra hverandre og del på `(2 * h)`.
Returner svaret med `round(..., 2)`.
        """

        def solution(self):
            def fart(t: int):
                h = 0.001
                return round((4.9 * (t + h) ** 2 - 4.9 * (t - h) ** 2) / (2 * h), 2)

            return fart

        @classmethod
        def generate_inputs(cls):
            return {"t": randint(0, 10)}

        tests = [
            (1, 9.8),
            (2, 19.6),
            (0, 0.0),
            (3, 29.4),
        ]

        class strekning_ikke_fart(MessageStep, ExerciseStep):
            """
Funksjonen returnerer strekningen `s(t)`, men oppgaven spør etter farten, altså den deriverte.
            """

            def solution(self):
                def fart(t: int):
                    return round(4.9 * t ** 2, 2)

                return fart

    final_text = """
Gratulerer! Du har fullført kapittel 18. Nå kan du

- skrive matematiske funksjoner i Python og lage verditabeller,
- regne ut summer og finne ut når en rekke passerer en grense,
- løse likninger med halveringsmetoden og Newtons metode,
- finne den deriverte numerisk med sekant og symmetrisk differanse.

Farten øker med 9.8 m/s hvert sekund. Det tallet er tyngdeakselerasjonen, og det er den deriverte av farten.
    """
