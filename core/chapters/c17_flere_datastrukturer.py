# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
from random import randint, choice, sample
from typing import List, Tuple

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page

TITTEL = "Flere datastrukturer"
NIVAA = "Viderekommende"

ORD = ["hei", "Hei", "python", "Python", "er", "gøy", "kode", "liste", "tuppel", "mengde"]
NAVN = ["Nora", "Emil", "Sara", "Lukas", "Amina", "Jonas", "Ida", "Ali", "Maja", "Oskar"]


class TuplerOgUtpakking(Page):
    title = "Tupler og utpakking"

    class forste_tuppel(VerbatimStep):
        """
Du har brukt lister mye for å samle verdier. Python har også en slektning av listen som heter *tuppel* (`tuple`).

En tuppel skrives med vanlige parenteser `(...)` i stedet for hakeparenteser `[...]`. Du henter ut elementer med indeks på akkurat samme måte som i en liste.

Hva tror du programmet skriver ut?

__program_indented__
        """

        predicted_output_choices = [
            "Nora\n15",
            "('Nora', 15)\n15",
            "Nora\n('Nora', 15)",
            "15\nNora",
        ]

        def program(self):
            elev = ("Nora", 15)
            print(elev[0])
            print(elev[1])

    class tuppel_kan_ikke_endres(VerbatimStep):
        """
Hva er forskjellen på en liste og en tuppel? En liste kan endres etter at du har laget den, men en tuppel er *uforanderlig*. Det betyr at du ikke kan bytte ut elementer i den.

Kjør programmet for å se hva som skjer når du prøver å endre en tuppel:

__program_indented__
        """

        predicted_output_choices = ["(10, 4)", "(3, 4)", "10"]
        correct_output = "Error"

        def program(self):
            punkt = (3, 4)
            punkt[0] = 10
            print(punkt)

    class utpakking(VerbatimStep):
        """
Du fikk `TypeError`, fordi tupler ikke kan endres. Det gjør dem nyttige for verdier som hører fast sammen, som koordinater `(x, y)` eller et par med `(navn, poeng)`.

En veldig praktisk egenskap ved tupler er *utpakking*. Du kan pakke ut alle verdiene i en tuppel rett inn i hver sin variabel på én linje:

__program_indented__
        """

        predicted_output_choices = [
            "Emil\n16",
            "('Emil', 16)\n16",
            "Emil\n('Emil', 16)",
            "16\nEmil",
        ]

        def program(self):
            elev = ("Emil", 16)
            navn, alder = elev
            print(navn)
            print(alder)

    class bytte_variabler(VerbatimStep):
        """
Når du skriver verdier skilt med komma, lager Python faktisk en tuppel selv uten parenteser. Det gir et smart triks for å bytte verdiene til to variabler samtidig: `a, b = b, a`.

Python regner ut høyre side først, og pakker deretter verdiene inn i variablene på venstre side. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "9 5",
            "5 9",
            "9 9",
            "5 5",
        ]

        def program(self):
            a = 5
            b = 9
            a, b = b, a
            print(a, b)

    class bytte_forste_og_siste(Oving):
        """
Samme triks fungerer også på elementer i en liste, for eksempel `liste[0], liste[-1] = liste[-1], liste[0]`.

Skriv en funksjon `bytt_ender(liste)` som tar imot en liste med minst to elementer, bytter plass på det første og det siste elementet, og returnerer listen.

For eksempel skal `bytt_ender([1, 2, 3, 4])` returnere `[4, 2, 3, 1]`.
        """

        requirements = "Funksjonen `bytt_ender(liste)` skal bytte plass på første og siste element i `liste` og *returnere* listen."

        hints = """
Start funksjonen med `def bytt_ender(liste):`.
Første element i listen er `liste[0]`, og siste element er `liste[-1]`.
Du kan bytte plass på dem samtidig på én linje, på samme måte som `a, b = b, a`.
Skriv `liste[0], liste[-1] = liste[-1], liste[0]`.
Til slutt returnerer du `liste` med `return liste`.
        """

        def solution(self):
            def bytt_ender(liste: List[int]):
                liste[0], liste[-1] = liste[-1], liste[0]
                return liste

            return bytt_ender

        @classmethod
        def generate_inputs(cls):
            lengde = randint(2, 6)
            return {"liste": [randint(0, 20) for _ in range(lengde)]}

        tests = [
            ([1, 2, 3, 4], [4, 2, 3, 1]),
            ([10, 20], [20, 10]),
            ([5, 5, 5], [5, 5, 5]),
            ([-3, 0, 7, 2], [2, 0, 7, -3]),
        ]

        class glemte_samtidig_bytte(MessageStep, ExerciseStep):
            """
Hvis du skriver `liste[0] = liste[-1]` først, blir den gamle verdien av `liste[0]` borte før du får flyttet den. Bytt begge samtidig med `liste[0], liste[-1] = liste[-1], liste[0]`.
            """

            def solution(self):
                def bytt_ender(liste: List[int]):
                    liste[0] = liste[-1]
                    liste[-1] = liste[0]
                    return liste

                return bytt_ender

    class finn_min_og_maks(Oving):
        """
En funksjon kan bare ha én `return`-verdi, men hvis den returnerer en tuppel, kan du likevel sende tilbake flere verdier samtidig.

Skriv en funksjon `min_og_maks(tall)` som tar imot en ikke-tom liste med tall og returnerer en tuppel `(minste, storste)` med det minste og det største tallet i listen.

For eksempel skal `min_og_maks([4, 1, 9, 2])` returnere `(1, 9)`.
        """

        requirements = "Funksjonen `min_og_maks(tall)` skal *returnere* en tuppel `(minste, storste)` med minste og største tall i `tall`."

        hints = """
Start funksjonen med `def min_og_maks(tall):`.
Du kan finne det minste tallet med `min(tall)`.
Du kan finne det største tallet med `max(tall)`.
Lag en tuppel av de to verdiene med parenteser og komma, slik som `("Nora", 15)`.
Pass på rekkefølgen: det minste tallet skal stå først i tuppelen.
        """

        def solution(self):
            def min_og_maks(tall: List[int]):
                return (min(tall), max(tall))

            return min_og_maks

        @classmethod
        def generate_inputs(cls):
            lengde = randint(1, 6)
            return {"tall": [randint(-20, 20) for _ in range(lengde)]}

        tests = [
            ([4, 1, 9, 2], (1, 9)),
            ([5], (5, 5)),
            ([-10, -3, -25, 0], (-25, 0)),
            ([7, 7, 2], (2, 7)),
        ]

        class feil_rekkefolge(MessageStep, ExerciseStep):
            """
Pass på rekkefølgen. Oppgaven ber om `(minste, storste)`, ikke `(storste, minste)`.
            """

            def solution(self):
                def min_og_maks(tall: List[int]):
                    return (max(tall), min(tall))

                return min_og_maks

        class returnerer_liste(MessageStep, ExerciseStep):
            """
Du returnerte en liste med `[...]`, men oppgaven ber om en tuppel med `(...)`.
            """

            def solution(self):
                def min_og_maks(tall: List[int]):
                    return [min(tall), max(tall)]

                return min_og_maks

    final_text = """
Flott! Nå kan du bruke tupler når verdier hører sammen og ikke skal endres, pakke dem ut i egne variabler og bytte verdier med `a, b = b, a`.

På neste side skal vi se på en datastruktur som automatisk fjerner duplikater.
    """


class MengderOgDuplikater(Page):
    title = "Mengder og duplikater"

    class forste_mengde(VerbatimStep):
        """
En *mengde* (`set`) er en samling der hver verdi bare kan finnes én gang. Duplikater blir automatisk fjernet, og elementene har ingen fast rekkefølge.

En mengde skrives med krøllparenteser `{...}`, som en ordbok, men med bare verdier og ingen kolon. Siden rekkefølgen i en mengde ikke er garantert, bruker vi `len(...)` og `sorted(...)` når vi vil se innholdet. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "3\n[1, 2, 3]",
            "5\n[3, 1, 3, 2, 1]",
            "3\n{1, 2, 3}",
            "5\n[1, 1, 2, 3, 3]",
        ]

        def program(self):
            tall = {3, 1, 3, 2, 1}
            print(len(tall))
            print(sorted(tall))

    class set_fra_liste(VerbatimStep):
        """
Ofte har du allerede en liste med duplikater, og vil finne de unike verdiene. Da kan du gjøre listen om til en mengde med `set(liste)`.

Merk: hvis du vil lage en helt tom mengde, må du skrive `set()`. Skriver du `{}`, lager Python nemlig en tom ordbok.

Hva skriver dette programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "3\nTrue",
            "4\nTrue",
            "3\nFalse",
            "4\nFalse",
        ]

        def program(self):
            farger = ["rød", "blå", "rød", "grønn"]
            unike = set(farger)
            print(len(unike))
            print("blå" in unike)

    class add_og_remove(VerbatimStep):
        """
Mengder kan endres etter at de er laget. Du legger til et element med `.add(verdi)` og fjerner med `.remove(verdi)`.

Hvis du legger til noe som allerede ligger i mengden, skjer det ingenting. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['Emil', 'Nora', 'Sara']",
            "['Emil', 'Nora', 'Nora', 'Sara']",
            "['Nora', 'Emil', 'Sara']",
            "['Nora', 'Sara']",
        ]

        def program(self):
            gjester = {"Nora", "Emil"}
            gjester.add("Sara")
            gjester.add("Nora")
            print(sorted(gjester))

    class unike_ord(Oving):
        """
Nå skal du bruke `set` til å finne alle unike ord i en tekst.

Skriv en funksjon `unike_ord(tekst)` som tar imot en streng `tekst`, gjør alle bokstavene små, deler teksten opp i ord med `.split()`, og returnerer en *sortert liste* med de unike ordene.

For eksempel skal `unike_ord("Hei hei Python er gøy")` returnere `["er", "gøy", "hei", "python"]`.
        """

        requirements = "Funksjonen `unike_ord(tekst)` skal *returnere* en sortert liste med unike ord i `tekst` med små bokstaver."

        hints = """
Start med `def unike_ord(tekst):`.
Gjør hele teksten om til små bokstaver med `tekst.lower()`.
Del teksten opp i en liste med ord ved å skrive `tekst.lower().split()`.
Fjern duplikater ved å pakke listen inn i `set(...)`.
Sorter de unike ordene til en liste med `sorted(...)`.
Du kan gjøre alt på én linje ved å sette funksjonene inni hverandre. Den innerste kjøres først.
        """

        def solution(self):
            def unike_ord(tekst: str):
                return sorted(set(tekst.lower().split()))

            return unike_ord

        @classmethod
        def generate_inputs(cls):
            ordliste = [choice(ORD) for _ in range(randint(0, 7))]
            return {"tekst": " ".join(ordliste)}

        tests = [
            ("Hei hei Python er gøy", ["er", "gøy", "hei", "python"]),
            ("en to en tre to en", ["en", "to", "tre"]),
            ("Kode", ["kode"]),
            ("", []),
        ]

        class glemt_lower(MessageStep, ExerciseStep):
            """
`"Hei"` og `"hei"` regnes som to forskjellige ord hvis du ikke gjør teksten om til små bokstaver med `.lower()` først.
            """

            def solution(self):
                def unike_ord(tekst: str):
                    return sorted(set(tekst.split()))

                return unike_ord

        class beholder_duplikater(MessageStep, ExerciseStep):
            """
Du sorterer ordene, men fjerner ikke duplikatene. Bruk `set(...)` på listen før du sorterer med `sorted(...)`.
            """

            def solution(self):
                def unike_ord(tekst: str):
                    return sorted(tekst.lower().split())

                return unike_ord

    class snitt_og_forskjell(VerbatimStep):
        """
Mengder er også veldig gode til å sammenligne to samlinger:

- `a & b` gir elementene som er i *begge* mengdene (snittet).
- `a - b` gir elementene som er i `a`, men *ikke* i `b`.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['Emil', 'Sara']\n['Nora']",
            "['Nora']\n['Emil', 'Sara']",
            "['Emil', 'Lukas', 'Nora', 'Sara']\n['Nora']",
            "['Emil', 'Sara']\n['Lukas', 'Nora']",
        ]

        def program(self):
            gruppe1 = {"Nora", "Emil", "Sara"}
            gruppe2 = {"Emil", "Lukas", "Sara"}
            print(sorted(gruppe1 & gruppe2))
            print(sorted(gruppe1 - gruppe2))

    class felles_elever(Oving):
        """
Skriv en funksjon `felles_elever(liste1, liste2)` som tar imot to lister med navn og returnerer en *sortert liste* med navnene som finnes i begge listene, uten duplikater.

For eksempel skal `felles_elever(["Nora", "Emil", "Nora"], ["Emil", "Sara"])` returnere `["Emil"]`.
        """

        requirements = "Funksjonen `felles_elever(liste1, liste2)` skal *returnere* en sortert liste med unike navn som finnes i både `liste1` og `liste2`."

        hints = """
Start funksjonen med `def felles_elever(liste1, liste2):`.
Gjør begge listene om til mengder med `set(liste1)` og `set(liste2)`.
Finn navnene som er i begge mengdene med `&`: `set(liste1) & set(liste2)`.
Bruk `sorted(...)` rundt resultatet for å få en sortert liste.
Husk `return` foran hele uttrykket.
        """

        def solution(self):
            def felles_elever(liste1: List[str], liste2: List[str]):
                return sorted(set(liste1) & set(liste2))

            return felles_elever

        @classmethod
        def generate_inputs(cls):
            return {
                "liste1": [choice(NAVN) for _ in range(randint(0, 5))],
                "liste2": [choice(NAVN) for _ in range(randint(0, 5))],
            }

        tests = [
            ((["Nora", "Emil", "Nora"], ["Emil", "Sara"]), ["Emil"]),
            ((["Nora", "Sara"], ["Lukas", "Ida"]), []),
            ((["Ali", "Maja", "Ali"], ["Maja", "Ali"]), ["Ali", "Maja"]),
            (([], ["Nora"]), []),
        ]

        class bruker_union(MessageStep, ExerciseStep):
            """
Operatoren `|` gir alle navn som er i minst én av mengdene. For å finne bare navnene som er i *begge* mengdene, bruker du `&`.
            """

            def solution(self):
                def felles_elever(liste1: List[str], liste2: List[str]):
                    return sorted(set(liste1) | set(liste2))

                return felles_elever

    final_text = """
Bra! Med mengder (`set`) kan du raskt fjerne duplikater, sjekke om noe finnes i en samling med `in`, og finne felles elementer med `&`.

Husk at du aldri kan stole på rekkefølgen i en mengde, så bruk `sorted(...)` når rekkefølgen betyr noe.
    """


class SorteringMedKey(Page):
    title = "Sortering med `key` og `reverse`"

    class sorted_og_reverse(VerbatimStep):
        """
Du har brukt `sorted(...)` for å sortere lister. Legg merke til at `sorted(poeng)` lager en *ny* liste og lar den opprinnelige listen være i fred.

Hvis du vil sortere i omvendt rekkefølge, fra størst til minst, legger du til `reverse=True`. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "[8, 11, 14, 22]\n[22, 14, 11, 8]\n[14, 8, 22, 11]",
            "[8, 11, 14, 22]\n[22, 14, 11, 8]\n[22, 14, 11, 8]",
            "[22, 14, 11, 8]\n[8, 11, 14, 22]\n[14, 8, 22, 11]",
            "[8, 11, 14, 22]\n[8, 11, 14, 22]\n[14, 8, 22, 11]",
        ]

        def program(self):
            poeng = [14, 8, 22, 11]
            print(sorted(poeng))
            print(sorted(poeng, reverse=True))
            print(poeng)

    class sorted_med_key_len(VerbatimStep):
        """
Vanligvis sorterer Python strenger alfabetisk. Men noen ganger vil vi sortere etter noe annet, for eksempel lengden på hvert ord.

Da kan vi gi `sorted` argumentet `key=len`. Python kaller da `len(...)` på hvert element og sorterer etter svaret. Legg merke til at vi skriver `len` *uten* parenteser etterpå.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['ki', 'eple', 'banan', 'appelsin']",
            "['appelsin', 'banan', 'eple', 'ki']",
            "['appelsin', 'banan', 'ki', 'eple']",
            "[2, 4, 5, 8]",
        ]

        def program(self):
            ordliste = ["banan", "ki", "appelsin", "eple"]
            print(sorted(ordliste, key=len))

    class sortere_ord_etter_lengde(Oving):
        """
Skriv en funksjon `sorter_etter_lengde(ordliste)` som returnerer en ny liste der ordene er sortert fra lengst til kortest.

For eksempel skal `sorter_etter_lengde(["ki", "appelsin", "eple"])` returnere `["appelsin", "eple", "ki"]`.

Ikke endre listen som sendes inn i funksjonen.
        """

        ikke_endre_argumenter = True
        requirements = "Funksjonen `sorter_etter_lengde(ordliste)` skal *returnere* en ny liste med ordene sortert fra lengst til kortest, uten å endre `ordliste`."

        hints = """
Start funksjonen med `def sorter_etter_lengde(ordliste):`.
Bruk `sorted(...)` for å lage en ny sortert liste uten å endre `ordliste`.
For å sortere etter lengde på ordene legger du til `key=len`.
For å få lengste ord først legger du også til `reverse=True`.
Argumentene til `sorted` skilles med komma, og listen skal stå først.
        """

        def solution(self):
            def sorter_etter_lengde(ordliste: List[str]):
                return sorted(ordliste, key=len, reverse=True)

            return sorter_etter_lengde

        @classmethod
        def generate_inputs(cls):
            return {"ordliste": [choice(ORD) for _ in range(randint(0, 6))]}

        tests = [
            (["ki", "appelsin", "eple"], ["appelsin", "eple", "ki"]),
            (["a", "bbb", "cc"], ["bbb", "cc", "a"]),
            (["en", "to"], ["en", "to"]),
            ([], []),
        ]

        class glemte_reverse(MessageStep, ExerciseStep):
            """
Du sorterer etter lengde, men fra kortest til lengst. Legg til `reverse=True` i `sorted(...)` for å få det lengste ordet først.
            """

            def solution(self):
                def sorter_etter_lengde(ordliste: List[str]):
                    return sorted(ordliste, key=len)

                return sorter_etter_lengde

    class egen_key_funksjon(VerbatimStep):
        """
Hva hvis vi har en liste med ordbøker eller tupler, og vil sortere etter ett bestemt felt? Da kan vi skrive vår egen lille hjelpefunksjon og gi den som `key`.

Her har hver elev en ordbok med `navn` og `poeng`. Funksjonen `hent_poeng(elev)` returnerer poengsummen. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Emil",
            "Nora",
            "Sara",
            "25",
        ]

        def program(self):
            def hent_poeng(elev):
                return elev["poeng"]

            elever = [
                {"navn": "Nora", "poeng": 18},
                {"navn": "Emil", "poeng": 25},
                {"navn": "Sara", "poeng": 12},
            ]
            rangert = sorted(elever, key=hent_poeng, reverse=True)
            print(rangert[0]["navn"])

    class sortere_elever_etter_poeng(Oving):
        """
Nå skal du lage en toppliste over elever. Du får inn en liste `elever` der hvert element er en tuppel `(navn, poeng)`, for eksempel `[("Nora", 18), ("Emil", 25), ("Sara", 12)]`.

Skriv en funksjon `toppliste(elever)` som returnerer en liste med bare *navnene* til elevene, sortert fra høyest til lavest poengsum.

For eksempel skal `toppliste([("Nora", 18), ("Emil", 25), ("Sara", 12)])` returnere `["Emil", "Nora", "Sara"]`.
        """

        ikke_endre_argumenter = True
        requirements = "Funksjonen `toppliste(elever)` skal *returnere* en liste med navnene sortert fra høyest til lavest poengsum."

        hints = """
Start funksjonen med `def toppliste(elever):`.
Inni `toppliste` kan du lage en hjelpefunksjon, for eksempel `def hent_poeng(elev):`, som returnerer `elev[1]`.
Sorter listen med `rangert = sorted(elever, key=hent_poeng, reverse=True)`.
Lag en tom liste `navn_liste = []`.
Bruk en `for`-løkke til å gå gjennom `rangert` og legg til `elev[0]` i `navn_liste` med `.append(...)`.
Returner `navn_liste`.
        """

        parsons_solution = True

        def solution(self):
            def toppliste(elever: List[Tuple[str, int]]):
                def hent_poeng(elev):
                    return elev[1]

                rangert = sorted(elever, key=hent_poeng, reverse=True)
                navn_liste = []
                for elev in rangert:
                    navn_liste.append(elev[0])
                return navn_liste

            return toppliste

        @classmethod
        def generate_inputs(cls):
            valgte = sample(NAVN, randint(0, 5))
            return {"elever": [(n, randint(0, 100)) for n in valgte]}

        tests = [
            ([("Nora", 18), ("Emil", 25), ("Sara", 12)], ["Emil", "Nora", "Sara"]),
            ([("Ali", 5), ("Maja", 50)], ["Maja", "Ali"]),
            ([("Ida", 10)], ["Ida"]),
            ([], []),
        ]

        class feil_vei(MessageStep, ExerciseStep):
            """
Du sorterer fra lavest til høyest poengsum. Legg til `reverse=True` i `sorted(...)` for å få høyest poeng først.
            """

            def solution(self):
                def toppliste(elever: List[Tuple[str, int]]):
                    def hent_poeng(elev):
                        return elev[1]

                    rangert = sorted(elever, key=hent_poeng)
                    navn_liste = []
                    for elev in rangert:
                        navn_liste.append(elev[0])
                    return navn_liste

                return toppliste

        class sorterer_pa_navn(MessageStep, ExerciseStep):
            """
Uten `key=` sorterer Python etter det første elementet i hver tuppel, altså navnet. Lag en hjelpefunksjon som returnerer `elev[1]` og gi den til `sorted(..., key=...)`.
            """

            def solution(self):
                def toppliste(elever: List[Tuple[str, int]]):
                    rangert = sorted(elever, reverse=True)
                    navn_liste = []
                    for elev in rangert:
                        navn_liste.append(elev[0])
                    return navn_liste

                return toppliste

        class returnerer_tupler(MessageStep, ExerciseStep):
            """
Funksjonen skal returnere en liste med bare navnene, ikke hele tuplene `(navn, poeng)`.
            """

            def solution(self):
                def toppliste(elever: List[Tuple[str, int]]):
                    def hent_poeng(elev):
                        return elev[1]

                    return sorted(elever, key=hent_poeng, reverse=True)

                return toppliste

    final_text = """
Kjempebra! Med `sorted`, `key` og `reverse` kan du sortere lister av både tall, tekst, tupler og ordbøker akkurat slik du vil.

På den siste siden skal du lære en kompakt og ryddig måte å bygge lister på: listeforståelse.
    """


class Listeforstaaelse(Page):
    title = "Listeforståelse"

    class forste_listeforstaaelse(VerbatimStep):
        """
Når du vil lage en ny liste ved å gjøre noe med hvert element i en annen liste, kan du bruke en vanlig `for`-løkke og `.append(...)`.

Python har også en kortere skrivemåte som heter *listeforståelse* (list comprehension). Den ser slik ut:

    [uttrykk for element in samling]

Hva tror du programmet skriver ut?

__program_indented__
        """

        predicted_output_choices = [
            "[1, 4, 9, 16]",
            "[2, 4, 6, 8]",
            "[1, 2, 3, 4]",
            "[1, 4, 9]",
        ]

        def program(self):
            tall = [1, 2, 3, 4]
            kvadrater = [x ** 2 for x in tall]
            print(kvadrater)

    class listeforstaaelse_tekst(VerbatimStep):
        """
Du kan bruke listeforståelse med alle slags samlinger og uttrykk, for eksempel funksjoner eller strengmetoder.

Her regner vi ut lengden på hvert navn i en liste. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "[4, 4, 4]",
            "[3]",
            "['nora', 'emil', 'sara']",
            "[4, 4]",
        ]

        def program(self):
            navn = ["nora", "emil", "sara"]
            lengder = [len(n) for n in navn]
            print(lengder)

    class doble_tall(Oving):
        """
Skriv en funksjon `doble_alle(tall)` som tar imot en liste med tall og returnerer en ny liste der hvert tall er ganget med `2`. Bruk listeforståelse.

For eksempel skal `doble_alle([3, -1, 5])` returnere `[6, -2, 10]`.
        """

        ikke_endre_argumenter = True
        requirements = "Funksjonen `doble_alle(tall)` skal *returnere* en ny liste der hvert tall i `tall` er ganget med `2`."

        hints = """
Start funksjonen med `def doble_alle(tall):`.
En listeforståelse starter og slutter med hakeparenteser `[...]`.
Inni hakeparentesene skriver du hva som skal inn i den nye listen, og deretter `for x in tall`.
Det som skal inn i den nye listen, er det dobbelte av `x`.
Husk `return` foran listeforståelsen.
        """

        def solution(self):
            def doble_alle(tall: List[int]):
                return [x * 2 for x in tall]

            return doble_alle

        @classmethod
        def generate_inputs(cls):
            return {"tall": [randint(-10, 10) for _ in range(randint(0, 6))]}

        tests = [
            ([3, -1, 5], [6, -2, 10]),
            ([0, 4], [0, 8]),
            ([], []),
        ]

        class kvadrerer_i_stedet(MessageStep, ExerciseStep):
            """
Du opphøyer tallene i andre med `** 2`. Oppgaven ber om å doble hvert tall med `* 2`.
            """

            def solution(self):
                def doble_alle(tall: List[int]):
                    return [x ** 2 for x in tall]

                return doble_alle

    class listeforstaaelse_med_if(VerbatimStep):
        """
Du kan også legge til `if` på slutten av en listeforståelse for å filtrere ut elementer:

    [uttrykk for element in samling if betingelse]

Da blir bare de elementene der betingelsen er sann med i den nye listen. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "[12, 15, 10]",
            "[12, 15]",
            "[False, True, False, True, False, True]",
            "[3, 7, 4]",
        ]

        def program(self):
            tall = [3, 12, 7, 15, 4, 10]
            store = [x for x in tall if x >= 10]
            print(store)

    class filtrer_partall(Oving):
        """
Skriv en funksjon `bare_partall(tall)` som tar imot en liste med heltall og returnerer en ny liste med bare partallene, i samme rekkefølge.

For eksempel skal `bare_partall([1, 4, 7, 8, 10, 3])` returnere `[4, 8, 10]`.

Operatoren `%` gir resten ved heltallsdivisjon. For eksempel er `7 % 2` lik `1`, og `8 % 2` lik `0`.
        """

        ikke_endre_argumenter = True
        requirements = "Funksjonen `bare_partall(tall)` skal *returnere* en ny liste med bare partallene fra `tall`."

        hints = """
Start funksjonen med `def bare_partall(tall):`.
Et heltall `x` er et partall hvis resten ved deling på `2` er `0`, altså `x % 2 == 0`.
Bruk en listeforståelse med `if` på slutten.
Skriv `[x for x in tall if ...]` og sett inn betingelsen for partall.
Husk `return` foran listeforståelsen.
        """

        def solution(self):
            def bare_partall(tall: List[int]):
                return [x for x in tall if x % 2 == 0]

            return bare_partall

        @classmethod
        def generate_inputs(cls):
            return {"tall": [randint(-10, 20) for _ in range(randint(0, 7))]}

        tests = [
            ([1, 4, 7, 8, 10, 3], [4, 8, 10]),
            ([1, 3, 5], []),
            ([0, -2, 7], [0, -2]),
            ([], []),
        ]

        class bare_oddetall(MessageStep, ExerciseStep):
            """
`x % 2 == 1` (eller `!= 0`) gir oddetallene. For å få partallene må resten være `0`: `x % 2 == 0`.
            """

            def solution(self):
                def bare_partall(tall: List[int]):
                    return [x for x in tall if x % 2 == 1]

                return bare_partall

        class returnerer_bool(MessageStep, ExerciseStep):
            """
Når du skriver `x % 2 == 0` *foran* `for`, lager du en liste med `True` og `False`. For å filtrere listen må du sette `if x % 2 == 0` *etter* `for x in tall`.
            """

            def solution(self):
                def bare_partall(tall: List[int]):
                    return [x % 2 == 0 for x in tall]

                return bare_partall

    class store_ord(Oving):
        """
Du kan kombinere begge deler i én listeforståelse: både endre hvert element og filtrere med `if`.

Skriv en funksjon `lange_ord_i_store(ordliste, min_lengde)` som tar imot en liste med ord og et heltall `min_lengde`. Funksjonen skal returnere en ny liste med alle ordene som har minst `min_lengde` tegn, gjort om til store bokstaver med `.upper()`.

For eksempel skal `lange_ord_i_store(["hei", "python", "er", "koding"], 4)` returnere `["PYTHON", "KODING"]`.
        """

        ikke_endre_argumenter = True
        requirements = "Funksjonen `lange_ord_i_store(ordliste, min_lengde)` skal *returnere* en liste med ordene på minst `min_lengde` tegn, i store bokstaver."

        hints = """
Start funksjonen med `def lange_ord_i_store(ordliste, min_lengde):`.
Bruk en listeforståelse med både `.upper()` foran `for` og `if` etter `for`.
Betingelsen for at et ord har minst `min_lengde` tegn er `len(ordet) >= min_lengde`.
For å gjøre et ord om til store bokstaver skriver du `ordet.upper()`.
Rekkefølgen inni hakeparentesene er: det som skal inn i listen, så `for`, så `if`.
        """

        def solution(self):
            def lange_ord_i_store(ordliste: List[str], min_lengde: int):
                return [ordet.upper() for ordet in ordliste if len(ordet) >= min_lengde]

            return lange_ord_i_store

        @classmethod
        def generate_inputs(cls):
            return {
                "ordliste": [choice(ORD) for _ in range(randint(0, 6))],
                "min_lengde": randint(2, 6),
            }

        tests = [
            ((["hei", "python", "er", "koding"], 4), ["PYTHON", "KODING"]),
            ((["sol", "måne", "stjerne"], 4), ["MÅNE", "STJERNE"]),
            ((["a", "bb"], 5), []),
            (([], 3), []),
        ]

        class strengt_storre(MessageStep, ExerciseStep):
            """
Oppgaven ber om ord som har *minst* `min_lengde` tegn, altså også ord med lengde lik `min_lengde`. Bruk `>=` i stedet for `>`.
            """

            def solution(self):
                def lange_ord_i_store(ordliste: List[str], min_lengde: int):
                    return [ordet.upper() for ordet in ordliste if len(ordet) > min_lengde]

                return lange_ord_i_store

        class glemt_upper(MessageStep, ExerciseStep):
            """
Du filtrerer riktig på lengde, men husk at alle ordene i den nye listen skal gjøres om til store bokstaver med `.upper()`.
            """

            def solution(self):
                def lange_ord_i_store(ordliste: List[str], min_lengde: int):
                    return [ordet for ordet in ordliste if len(ordet) >= min_lengde]

                return lange_ord_i_store

    final_text = """
Gratulerer, du er ferdig med kapittel 17!

Nå kan du bruke flere av Pythons viktigste datastrukturer og verktøy:

- **Tupler** og utpakking (`a, b = b, a`).
- **Mengder** (`set`) for unike verdier og sammenligninger med `&` og `-`.
- **Sortering** med `sorted(..., key=..., reverse=...)`.
- **Listeforståelse** med og uten `if`.
    """
