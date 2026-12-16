# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
import ast
from random import randint, choice, sample
from typing import List

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page, search_ast

TITTEL = "Klasser og prosjekt"
NIVAA = "Viderekommende"

NAVN = ["Nora", "Emil", "Sara", "Lukas", "Amina", "Jonas", "Ida", "Ali", "Maja", "Oskar"]
BOKER = [
    ("Sofies verden", "Jostein Gaarder"),
    ("Doppler", "Erlend Loe"),
    ("Naiv. Super.", "Erlend Loe"),
    ("Kongen av Os", "Jo Nesbø"),
    ("Brødrene Løvehjerte", "Astrid Lindgren"),
]
SPORSMAL = [
    {"tekst": "Hva heter hovedstaden i Norge?", "svar": "oslo"},
    {"tekst": "Hvilket språk lærer du i dette kurset?", "svar": "python"},
    {"tekst": "Hvilken planet er nærmest sola?", "svar": "merkur"},
    {"tekst": "Hva heter den lengste elva i Norge?", "svar": "glomma"},
    {"tekst": "Hvilket dyr er Norges nasjonaldyr?", "svar": "elg"},
]


def inndata(**verdier):
    return verdier


def inn(linje):
    return f"<input: {linje}>"


def samtale(*linjer):
    return "\n".join(linjer)


def bruker_klasse(tree, navn):
    return search_ast(tree, ast.ClassDef, lambda node: node.name == navn) > 0


class KlasserOgObjekter(Page):
    title = "Klasser og objekter"

    class forste_klasse(VerbatimStep):
        """
Til nå har du brukt typer som Python har fra før: tall, tekst, lister og ordbøker. Med en *klasse* kan du lage din egen type.

En klasse er en oppskrift. Fra oppskriften kan du lage så mange *objekter* du vil. Her er en klasse `Elev`, og et objekt laget fra den:

__program_indented__

Når du skriver `Elev("Nora", "1STA")`, kjører Python funksjonen `__init__` i klassen. Den setter opp det nye objektet. `self` er selve objektet, og `self.navn = navn` lagrer navnet *i* objektet. Verdier som er lagret slik, kalles *attributter*.

Hva skriver programmet ut?
        """

        predicted_output_choices = [
            "Nora\n1STA",
            "navn\nklasse",
            "Elev\nNora",
            "self.navn\nself.klasse",
        ]

        def program(self):
            class Elev:
                def __init__(self, navn, klasse):
                    self.navn = navn
                    self.klasse = klasse

            elev = Elev("Nora", "1STA")
            print(elev.navn)
            print(elev.klasse)

    class to_objekter(VerbatimStep):
        """
Du henter ut et attributt med punktum: `elev.navn`. Du kan også endre et attributt på samme måte.

Hvert objekt har sine egne attributter. Her lager vi to elever fra samme klasse og endrer poengene til den ene. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Nora 5\nEmil 0",
            "Nora 5\nEmil 5",
            "Nora 0\nEmil 0",
            "Nora 0\nEmil 5",
        ]

        def program(self):
            class Elev:
                def __init__(self, navn):
                    self.navn = navn
                    self.poeng = 0

            nora = Elev("Nora")
            emil = Elev("Emil")
            nora.poeng = 5
            print(nora.navn, nora.poeng)
            print(emil.navn, emil.poeng)

    class glemt_self(VerbatimStep):
        """
Legg merke til at `__init__` kan lage attributter som ikke kommer fra argumentene, slik som `self.poeng = 0`.

Den vanligste feilen med klasser er å glemme `self.` foran attributtet. Hva skjer da?

__program_indented__
        """

        predicted_output_choices = ["Ida", "navn", "None"]
        correct_output = "Error"

        def program(self):
            class Elev:
                def __init__(self, navn):
                    navn = navn

            elev = Elev("Ida")
            print(elev.navn)

    class bok(Oving):
        """
`AttributeError` betyr at objektet ikke har attributtet du ber om. Uten `self.` blir `navn = navn` bare en vanlig variabel inne i `__init__`, og den forsvinner når funksjonen er ferdig.

Nå skal du lage en klasse selv. Skriv en klasse `Bok` der `__init__` tar imot `tittel`, `forfatter` og `sider` og lagrer dem som attributter med de samme navnene.

Lag deretter et objekt `bok` fra klassen, og skriv ut en linje med verdiene fra attributtene til objektet. For eksempel skal

    __copyable__
    tittel = "Sofies verden"
    forfatter = "Jostein Gaarder"
    sider = 520

gi:

    Sofies verden av Jostein Gaarder, 520 sider

Programmet skal starte med `tittel`, `forfatter` og `sider`. Definer klassen på linjene under.
        """

        hints = """
Start klassen med `class Bok:`.
Inni klassen skriver du `def __init__(self, tittel, forfatter, sider):`.
Lagre hver verdi i objektet, for eksempel `self.tittel = tittel`.
Etter klassen lager du objektet med `bok = Bok(tittel, forfatter, sider)`.
Skriv ut med en f-streng som bruker `bok.tittel`, `bok.forfatter` og `bok.sider`.
        """

        parsons_solution = True

        def solution(self, tittel: str, forfatter: str, sider: int):
            class Bok:
                def __init__(self, tittel, forfatter, sider):
                    self.tittel = tittel
                    self.forfatter = forfatter
                    self.sider = sider

            bok = Bok(tittel, forfatter, sider)
            print(f"{bok.tittel} av {bok.forfatter}, {bok.sider} sider")

        @classmethod
        def generate_inputs(cls):
            tittel, forfatter = choice(BOKER)
            return {"tittel": tittel, "forfatter": forfatter, "sider": randint(50, 800)}

        tests = [
            (("Sofies verden", "Jostein Gaarder", 520), "Sofies verden av Jostein Gaarder, 520 sider"),
            (("Doppler", "Erlend Loe", 160), "Doppler av Erlend Loe, 160 sider"),
            (("Kongen av Os", "Jo Nesbø", 480), "Kongen av Os av Jo Nesbø, 480 sider"),
        ]

        class uten_klasse(MessageStep, ExerciseStep):
            """
Utskriften er riktig, men målet er å øve på klasser. Lag en klasse `Bok`, lag et objekt fra den, og skriv ut attributtene til objektet.
            """

            after_success = True

            def check(self):
                return not bruker_klasse(self.tree, "Bok")

            def solution(self, tittel: str, forfatter: str, sider: int):
                print(f"{tittel} av {forfatter}, {sider} sider")

    final_text = """
Bra! Du har laget din første klasse og ditt første objekt.

En klasse samler verdier som hører sammen, omtrent som en ordbok. Forskjellen er at en klasse også kan ha egne *funksjoner*. Det ser vi på neste side.
    """


class Metoder(Page):
    title = "Metoder"

    class forste_metode(VerbatimStep):
        """
En funksjon som står inni en klasse, kalles en *metode*. Du har brukt mange metoder før, for eksempel `tekst.upper()` og `liste.append(...)`. Nå skal du lage dine egne.

En metode har alltid `self` som første parameter. Gjennom `self` kommer metoden til attributtene til objektet. Du kaller metoden med punktum, og da gir Python objektet til `self` av seg selv.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Hei, jeg heter Sara.",
            "Hei, jeg heter navn.",
            "Hei, jeg heter self.navn.",
            "Hei, jeg heter Elev.",
        ]

        def program(self):
            class Elev:
                def __init__(self, navn):
                    self.navn = navn

                def hils(self):
                    return f"Hei, jeg heter {self.navn}."

            elev = Elev("Sara")
            print(elev.hils())

    class metode_endrer(VerbatimStep):
        """
En metode kan også endre attributtene til objektet. Metoden `gi_poeng` under tar imot et tall i tillegg til `self`. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["7", "4", "3", "0"]

        def program(self):
            class Elev:
                def __init__(self, navn):
                    self.navn = navn
                    self.poeng = 0

                def gi_poeng(self, antall):
                    self.poeng = self.poeng + antall

            elev = Elev("Ali")
            elev.gi_poeng(3)
            elev.gi_poeng(4)
            print(elev.poeng)

    class konto(Oving):
        """
Objektet husker poengene mellom hvert kall. Det er nettopp det som gjør klasser nyttige.

Skriv en klasse `Konto` for en bankkonto:

- `__init__` tar bare imot `self` og setter `self.saldo = 0`.
- Metoden `sett_inn(self, belop)` legger `belop` til saldoen.
- Metoden `ta_ut(self, belop)` trekker `belop` fra saldoen. Men hvis `belop` er større enn saldoen, skal metoden i stedet skrive ut `Ikke nok penger.` og la saldoen være som den er.

Lag så en konto, sett inn `innskudd`, ta ut `uttak`, og skriv til slutt ut saldoen. For eksempel skal

    __copyable__
    innskudd = 100
    uttak = 300

gi:

    Ikke nok penger.
    100

Programmet skal starte med `innskudd` og `uttak`. Definer klassen på linjene under.
        """

        hints = """
Start med `class Konto:` og `def __init__(self):`, der du setter `self.saldo = 0`.
I `sett_inn` skriver du `self.saldo = self.saldo + belop`.
I `ta_ut` sjekker du først `if belop > self.saldo:`.
Hvis det er sant, skriver du ut `Ikke nok penger.`. Ellers trekker du fra beløpet.
Etter klassen lager du kontoen med `konto = Konto()`.
Kall `konto.sett_inn(innskudd)` og `konto.ta_ut(uttak)`, og skriv ut `konto.saldo`.
        """

        parsons_solution = True

        def solution(self, innskudd: int, uttak: int):
            class Konto:
                def __init__(self):
                    self.saldo = 0

                def sett_inn(self, belop):
                    self.saldo = self.saldo + belop

                def ta_ut(self, belop):
                    if belop > self.saldo:
                        print("Ikke nok penger.")
                    else:
                        self.saldo = self.saldo - belop

            konto = Konto()
            konto.sett_inn(innskudd)
            konto.ta_ut(uttak)
            print(konto.saldo)

        @classmethod
        def generate_inputs(cls):
            return {"innskudd": randint(0, 20) * 50, "uttak": randint(0, 20) * 50}

        tests = [
            ((500, 200), "300"),
            ((100, 300), "Ikke nok penger.\n100"),
            ((250, 250), "0"),
            ((0, 50), "Ikke nok penger.\n0"),
        ]

        class ingen_sjekk(MessageStep, ExerciseStep):
            """
Saldoen kan bli negativ. Sjekk om `belop` er større enn `self.saldo` før du trekker fra.
            """

            def solution(self, innskudd: int, uttak: int):
                class Konto:
                    def __init__(self):
                        self.saldo = 0

                    def sett_inn(self, belop):
                        self.saldo = self.saldo + belop

                    def ta_ut(self, belop):
                        self.saldo = self.saldo - belop

                konto = Konto()
                konto.sett_inn(innskudd)
                konto.ta_ut(uttak)
                print(konto.saldo)

        class storre_eller_lik(MessageStep, ExerciseStep):
            """
Det skal gå an å ta ut hele saldoen. Bare når `belop` er *større enn* saldoen, er det ikke nok penger. Bruk `>` i stedet for `>=`.
            """

            def solution(self, innskudd: int, uttak: int):
                class Konto:
                    def __init__(self):
                        self.saldo = 0

                    def sett_inn(self, belop):
                        self.saldo = self.saldo + belop

                    def ta_ut(self, belop):
                        if belop >= self.saldo:
                            print("Ikke nok penger.")
                        else:
                            self.saldo = self.saldo - belop

                konto = Konto()
                konto.sett_inn(innskudd)
                konto.ta_ut(uttak)
                print(konto.saldo)

        class uten_klasse(MessageStep, ExerciseStep):
            """
Utskriften er riktig, men målet er å øve på klasser. Lag en klasse `Konto` med metodene `sett_inn` og `ta_ut`, og bruk dem.
            """

            after_success = True

            def check(self):
                return not bruker_klasse(self.tree, "Konto")

            def solution(self, innskudd: int, uttak: int):
                if uttak > innskudd:
                    print("Ikke nok penger.")
                    print(innskudd)
                else:
                    print(innskudd - uttak)

    class str_metode(VerbatimStep):
        """
Hva skjer hvis du skriver ut et objekt direkte, med `print(elev)`? Da skriver Python ut noe som `<__main__.Elev object at 0x7f3a2c>`. Det sier hvilken klasse objektet kommer fra og hvor i minnet det ligger, men ikke så mye mer.

Du kan bestemme selv hvordan objektet skal se ut som tekst. Lag en metode med det spesielle navnet `__str__` som returnerer en streng. Den bruker `print` automatisk.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Maja (14 poeng)",
            "Maja 14",
            "Elev",
            "{self.navn} ({self.poeng} poeng)",
        ]

        def program(self):
            class Elev:
                def __init__(self, navn, poeng):
                    self.navn = navn
                    self.poeng = poeng

                def __str__(self):
                    return f"{self.navn} ({self.poeng} poeng)"

            elev = Elev("Maja", 14)
            print(elev)

    final_text = """
Flott! Nå kan du lage klasser med både attributter og metoder.

Navn med to understreker foran og bak, som `__init__` og `__str__`, har en spesiell betydning i Python. Du skriver dem selv, men det er Python som kaller dem.

På neste side lager vi mange objekter og samler dem i en liste.
    """


class MangeObjekter(Page):
    title = "Mange objekter i en liste"

    class liste_med_objekter(VerbatimStep):
        """
Objekter kan ligge i lister, akkurat som tall og tekst. Med en `for`-løkke går du gjennom dem én etter én. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Nora 18\nEmil 25\nSara 12",
            "Nora\nEmil\nSara",
            "18\n25\n12",
            "Emil 25\nNora 18\nSara 12",
        ]

        def program(self):
            class Elev:
                def __init__(self, navn, poeng):
                    self.navn = navn
                    self.poeng = poeng

            elever = [Elev("Nora", 18), Elev("Emil", 25), Elev("Sara", 12)]
            for elev in elever:
                print(elev.navn, elev.poeng)

    class beste_elev(Oving):
        """
Skriv et program som lager ett `Elev`-objekt for hver elev og finner eleven med flest poeng. Du får to lister like lange, `navn` og `poeng`. Elev nummer `i` har navnet `navn[i]` og poengsummen `poeng[i]`. Ingen elever har like mange poeng.

Klassen `Elev` skal ha attributtene `navn` og `poeng`. For eksempel skal

    __copyable__
    navn = ["Nora", "Emil", "Sara"]
    poeng = [18, 25, 12]

gi:

    Best: Emil med 25 poeng.

Programmet skal starte med `navn` og `poeng`. Definer klassen på linjene under.
        """

        hints = """
Lag klassen `Elev` med `__init__(self, navn, poeng)`, som på forrige steg.
Lag en tom liste `elever = []`.
Gå gjennom begge listene samtidig med `for n, p in zip(navn, poeng):`, og legg til `Elev(n, p)` i listen.
Sett `beste = elever[0]` før en ny løkke over `elever`.
Hvis en elev har flere poeng enn `beste`, setter du `beste` til den eleven.
Skriv til slutt ut `Best: ... med ... poeng.` med attributtene til `beste`.
        """

        parsons_solution = True

        def solution(self, navn: List[str], poeng: List[int]):
            class Elev:
                def __init__(self, navn, poeng):
                    self.navn = navn
                    self.poeng = poeng

            elever = []
            for n, p in zip(navn, poeng):
                elever.append(Elev(n, p))

            beste = elever[0]
            for elev in elever:
                if elev.poeng > beste.poeng:
                    beste = elev
            print(f"Best: {beste.navn} med {beste.poeng} poeng.")

        @classmethod
        def generate_inputs(cls):
            antall = randint(1, 6)
            return {"navn": sample(NAVN, antall), "poeng": sample(range(0, 31), antall)}

        tests = [
            ((["Nora", "Emil", "Sara"], [18, 25, 12]), "Best: Emil med 25 poeng."),
            ((["Ali", "Maja"], [30, 4]), "Best: Ali med 30 poeng."),
            ((["Ida"], [7]), "Best: Ida med 7 poeng."),
            ((["Jonas", "Oskar", "Amina", "Lukas"], [3, 9, 11, 10]), "Best: Amina med 11 poeng."),
        ]

        class finner_svakeste(MessageStep, ExerciseStep):
            """
Programmet finner eleven med *færrest* poeng. Sjekk sammenligningen: `beste` skal byttes ut når eleven har *flere* poeng.
            """

            def solution(self, navn: List[str], poeng: List[int]):
                class Elev:
                    def __init__(self, navn, poeng):
                        self.navn = navn
                        self.poeng = poeng

                elever = []
                for n, p in zip(navn, poeng):
                    elever.append(Elev(n, p))

                beste = elever[0]
                for elev in elever:
                    if elev.poeng < beste.poeng:
                        beste = elev
                print(f"Best: {beste.navn} med {beste.poeng} poeng.")

        class uten_klasse(MessageStep, ExerciseStep):
            """
Utskriften er riktig, men målet er å øve på klasser. Lag en klasse `Elev`, lag ett objekt for hver elev, og finn den beste blant objektene.
            """

            after_success = True

            def check(self):
                return not bruker_klasse(self.tree, "Elev")

            def solution(self, navn: List[str], poeng: List[int]):
                i = poeng.index(max(poeng))
                print(f"Best: {navn[i]} med {poeng[i]} poeng.")

    class sortere_objekter(VerbatimStep):
        """
I kapittel 17 sorterte du med `sorted(..., key=...)`. Det virker like godt med objekter. Hjelpefunksjonen returnerer attributtet du vil sortere etter. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["Emil", "Nora", "Sara", "25"]

        def program(self):
            class Elev:
                def __init__(self, navn, poeng):
                    self.navn = navn
                    self.poeng = poeng

            def hent_poeng(elev):
                return elev.poeng

            elever = [Elev("Nora", 18), Elev("Emil", 25), Elev("Sara", 12)]
            rangert = sorted(elever, key=hent_poeng, reverse=True)
            print(rangert[0].navn)

    class resultatliste(Oving):
        """
Skriv et program som lager `Elev`-objekter fra `navn` og `poeng` slik som i forrige oppgave, og skriver ut en resultatliste sortert fra flest til færrest poeng. Hver linje skal ha plassen, navnet og poengene. Ingen elever har like mange poeng. For eksempel skal

    __copyable__
    navn = ["Nora", "Emil", "Sara"]
    poeng = [18, 25, 12]

gi:

    1. Emil 25
    2. Nora 18
    3. Sara 12

Programmet skal starte med `navn` og `poeng`. Definer klassen på linjene under.
        """

        hints = """
Lag klassen og listen med objekter slik som i forrige oppgave.
Lag en hjelpefunksjon `hent_poeng(elev)` som returnerer `elev.poeng`.
Sorter med `rangert = sorted(elever, key=hent_poeng, reverse=True)`.
Gå gjennom `rangert` med `for i, elev in enumerate(rangert):`.
Plassen er `i + 1`, fordi `enumerate` begynner å telle på `0`.
Bruk en f-streng med plassen, et punktum, navnet og poengene.
        """

        parsons_solution = True

        def solution(self, navn: List[str], poeng: List[int]):
            class Elev:
                def __init__(self, navn, poeng):
                    self.navn = navn
                    self.poeng = poeng

            def hent_poeng(elev):
                return elev.poeng

            elever = []
            for n, p in zip(navn, poeng):
                elever.append(Elev(n, p))

            rangert = sorted(elever, key=hent_poeng, reverse=True)
            for i, elev in enumerate(rangert):
                print(f"{i + 1}. {elev.navn} {elev.poeng}")

        @classmethod
        def generate_inputs(cls):
            antall = randint(1, 6)
            return {"navn": sample(NAVN, antall), "poeng": sample(range(0, 31), antall)}

        tests = [
            ((["Nora", "Emil", "Sara"], [18, 25, 12]), "1. Emil 25\n2. Nora 18\n3. Sara 12"),
            ((["Ali", "Maja"], [4, 30]), "1. Maja 30\n2. Ali 4"),
            ((["Ida"], [7]), "1. Ida 7"),
        ]

        class stigende(MessageStep, ExerciseStep):
            """
Listen starter med den som har færrest poeng. Legg til `reverse=True` i `sorted(...)`.
            """

            def solution(self, navn: List[str], poeng: List[int]):
                class Elev:
                    def __init__(self, navn, poeng):
                        self.navn = navn
                        self.poeng = poeng

                def hent_poeng(elev):
                    return elev.poeng

                elever = []
                for n, p in zip(navn, poeng):
                    elever.append(Elev(n, p))

                rangert = sorted(elever, key=hent_poeng)
                for i, elev in enumerate(rangert):
                    print(f"{i + 1}. {elev.navn} {elev.poeng}")

        class plass_fra_null(MessageStep, ExerciseStep):
            """
Plassene starter på `0`. `enumerate` begynner å telle på `0`, så du må skrive ut `i + 1`.
            """

            def solution(self, navn: List[str], poeng: List[int]):
                class Elev:
                    def __init__(self, navn, poeng):
                        self.navn = navn
                        self.poeng = poeng

                def hent_poeng(elev):
                    return elev.poeng

                elever = []
                for n, p in zip(navn, poeng):
                    elever.append(Elev(n, p))

                rangert = sorted(elever, key=hent_poeng, reverse=True)
                for i, elev in enumerate(rangert):
                    print(f"{i}. {elev.navn} {elev.poeng}")

        class uten_klasse(MessageStep, ExerciseStep):
            """
Utskriften er riktig, men målet er å øve på klasser. Lag en klasse `Elev`, lag ett objekt for hver elev, og sorter objektene.
            """

            after_success = True

            def check(self):
                return not bruker_klasse(self.tree, "Elev")

            def solution(self, navn: List[str], poeng: List[int]):
                par = sorted(zip(poeng, navn), reverse=True)
                for i in range(len(par)):
                    print(f"{i + 1}. {par[i][1]} {par[i][0]}")

    final_text = """
Bra jobbet! Når hver ting i programmet er et objekt, holder du sammen på det som hører sammen. Navn og poeng kan aldri havne i utakt, slik de kan i to separate lister.

På den siste siden setter du sammen det du har lært i hele den viderekommende delen til et quizspill.
    """


class QuizProsjekt(Page):
    title = "Prosjekt: quizspill"

    class sporsmal_i_liste(VerbatimStep):
        """
Nå skal du lage et quizspill. Hvert spørsmål har en tekst og et riktig svar. Vi lagrer spørsmålene som ordbøker i en liste, så er det lett å legge til flere.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Hva heter hovedstaden i Norge?\nHvilken planet er nærmest sola?",
            "oslo\nmerkur",
            "tekst\ntekst",
            "Hva heter hovedstaden i Norge? oslo\nHvilken planet er nærmest sola? merkur",
        ]

        def program(self):
            sporsmal = [
                {"tekst": "Hva heter hovedstaden i Norge?", "svar": "oslo"},
                {"tekst": "Hvilken planet er nærmest sola?", "svar": "merkur"},
            ]
            for s in sporsmal:
                print(s["tekst"])

    class ett_sporsmal(VerbatimStep):
        """
Brukere skriver svar på mange måter: `Oslo`, `OSLO` eller ` oslo ` med mellomrom. I kapittel 15 lærte du å rydde i svaret med `strip` og `lower` før du sammenligner.

Kjør programmet og svar ` Oslo` med et mellomrom foran:

__program_indented__
        """

        stdin_input = [" Oslo"]

        def program(self):
            sporsmal = {"tekst": "Hva heter hovedstaden i Norge?", "svar": "oslo"}
            print(sporsmal["tekst"])
            svar = input()
            if svar.strip().lower() == sporsmal["svar"]:
                print("Riktig!")
            else:
                print("Feil.")

    class quiz(Oving):
        """
Nå skal du lage hele quizen. Du får en liste `sporsmal` med ordbøker. Hvert riktige svar er skrevet med små bokstaver.

For hvert spørsmål skal programmet

- skrive ut teksten i spørsmålet,
- lese inn et svar med `input()`,
- skrive ut `Riktig!` hvis svaret er riktig etter `strip` og `lower`, og ellers `Feil. Svaret er <svar>.`

Til slutt skal programmet skrive ut `Du fikk <poeng> av <antall> poeng.` For eksempel skal

    __copyable__
    sporsmal = [
        {"tekst": "Hva heter hovedstaden i Norge?", "svar": "oslo"},
        {"tekst": "Hvilket dyr er Norges nasjonaldyr?", "svar": "elg"},
    ]

med svarene ` Oslo` og `rein` gi:

    Hva heter hovedstaden i Norge?
    Riktig!
    Hvilket dyr er Norges nasjonaldyr?
    Feil. Svaret er elg.
    Du fikk 1 av 2 poeng.

Programmet skal starte med `sporsmal`.
        """

        hints = """
Lag en teller `poeng = 0` før løkken.
Gå gjennom spørsmålene med `for s in sporsmal:`.
Skriv ut `s["tekst"]` og les inn et svar med `input()`.
Sammenlign `svar.strip().lower()` med `s["svar"]`.
Hvis svaret er riktig, skriver du ut `Riktig!` og øker `poeng` med 1.
Ellers skriver du ut `f"Feil. Svaret er {s['svar']}."`.
Etter løkken skriver du ut poengsummen. Antall spørsmål finner du med `len(sporsmal)`.
        """

        parsons_solution = True

        def solution(self, sporsmal: List[dict]):
            poeng = 0
            for s in sporsmal:
                print(s["tekst"])
                svar = input()
                if svar.strip().lower() == s["svar"]:
                    print("Riktig!")
                    poeng = poeng + 1
                else:
                    print(f"Feil. Svaret er {s['svar']}.")
            print(f"Du fikk {poeng} av {len(sporsmal)} poeng.")

        @classmethod
        def generate_inputs(cls):
            valgte = sample(SPORSMAL, randint(1, 3))
            svar = []
            for s in valgte:
                riktig = s["svar"]
                svar.append(choice([riktig, riktig.upper(), " " + riktig.capitalize(), riktig + " ", "vet ikke", "bergen"]))
            return {"sporsmal": valgte, "stdin_input": svar}

        tests = [
            (
                inndata(sporsmal=[SPORSMAL[0], SPORSMAL[4]], stdin_input=[" Oslo", "rein"]),
                samtale(
                    SPORSMAL[0]["tekst"], inn(" Oslo"), "Riktig!",
                    SPORSMAL[4]["tekst"], inn("rein"), "Feil. Svaret er elg.",
                    "Du fikk 1 av 2 poeng.",
                ),
            ),
            (
                inndata(sporsmal=[SPORSMAL[1]], stdin_input=["PYTHON"]),
                samtale(
                    SPORSMAL[1]["tekst"], inn("PYTHON"), "Riktig!",
                    "Du fikk 1 av 1 poeng.",
                ),
            ),
            (
                inndata(sporsmal=[SPORSMAL[2], SPORSMAL[3], SPORSMAL[0]], stdin_input=["Venus", "glomma", "oslo "]),
                samtale(
                    SPORSMAL[2]["tekst"], inn("Venus"), "Feil. Svaret er merkur.",
                    SPORSMAL[3]["tekst"], inn("glomma"), "Riktig!",
                    SPORSMAL[0]["tekst"], inn("oslo "), "Riktig!",
                    "Du fikk 2 av 3 poeng.",
                ),
            ),
        ]

        class uten_rydding(MessageStep, ExerciseStep):
            """
Et svar som ` Oslo` eller `PYTHON` blir regnet som feil. Bruk `.strip()` og `.lower()` på svaret før du sammenligner.
            """

            def solution(self, sporsmal: List[dict]):
                poeng = 0
                for s in sporsmal:
                    print(s["tekst"])
                    svar = input()
                    if svar == s["svar"]:
                        print("Riktig!")
                        poeng = poeng + 1
                    else:
                        print(f"Feil. Svaret er {s['svar']}.")
                print(f"Du fikk {poeng} av {len(sporsmal)} poeng.")

        class poeng_i_lokken(MessageStep, ExerciseStep):
            """
Poengsummen skrives ut etter hvert spørsmål. Flytt den siste `print` ut av løkken, så den kommer bare én gang til slutt.
            """

            def solution(self, sporsmal: List[dict]):
                poeng = 0
                for s in sporsmal:
                    print(s["tekst"])
                    svar = input()
                    if svar.strip().lower() == s["svar"]:
                        print("Riktig!")
                        poeng = poeng + 1
                    else:
                        print(f"Feil. Svaret er {s['svar']}.")
                    print(f"Du fikk {poeng} av {len(sporsmal)} poeng.")

    class mattequiz(Oving):
        """
I en mattequiz er svarene tall. Da må programmet gjøre om svaret til et tall med `int`, og det må tåle at brukeren skriver noe som ikke er et tall. Du lærte hvordan i kapittel 16.

Du får en liste `oppgaver`, der hvert `svar` er et heltall. For hver oppgave skal programmet

- skrive ut teksten i oppgaven,
- lese inn svar til brukeren skriver et helt tall, og skrive ut `Skriv et helt tall.` for hvert ugyldig svar,
- skrive ut `Riktig!` eller `Feil. Svaret er <svar>.`

Til slutt skal programmet skrive ut `Du fikk <poeng> av <antall> poeng.` For eksempel skal

    __copyable__
    oppgaver = [
        {"tekst": "Hva er 7 * 8?", "svar": 56},
        {"tekst": "Hva er 9 * 6?", "svar": 54},
    ]

med svarene `56`, `femtifire` og `45` gi:

    Hva er 7 * 8?
    Riktig!
    Hva er 9 * 6?
    Skriv et helt tall.
    Feil. Svaret er 54.
    Du fikk 1 av 2 poeng.

Programmet skal starte med `oppgaver`.
        """

        hints = """
Bygg videre på quizen fra forrige oppgave, og gå gjennom oppgavene med `for o in oppgaver:`.
Etter at du har skrevet ut oppgaveteksten, trenger du en `while True:`-løkke.
Inni løkken prøver du `svar = int(input())` i en `try`-blokk, og avslutter med `break` når det gikk bra.
Under `except ValueError:` skriver du ut `Skriv et helt tall.`.
Etter `while`-løkken sammenligner du `svar` med `o["svar"]`. Begge er nå tall.
Husk poengtelleren og den siste utskriften etter `for`-løkken.
        """

        parsons_solution = True

        def solution(self, oppgaver: List[dict]):
            poeng = 0
            for o in oppgaver:
                print(o["tekst"])
                while True:
                    try:
                        svar = int(input())
                        break
                    except ValueError:
                        print("Skriv et helt tall.")
                if svar == o["svar"]:
                    print("Riktig!")
                    poeng = poeng + 1
                else:
                    print(f"Feil. Svaret er {o['svar']}.")
            print(f"Du fikk {poeng} av {len(oppgaver)} poeng.")

        @classmethod
        def generate_inputs(cls):
            oppgaver = []
            svar = []
            for _ in range(randint(1, 3)):
                a = randint(2, 9)
                b = randint(2, 9)
                oppgaver.append({"tekst": f"Hva er {a} * {b}?", "svar": a * b})
                for _ in range(randint(0, 2)):
                    svar.append(choice(["vet ikke", "tolv", "4,5", "", "x"]))
                svar.append(str(a * b + choice([0, 0, 1, -1, 10])))
            return {"oppgaver": oppgaver, "stdin_input": svar}

        tests = [
            (
                inndata(
                    oppgaver=[{"tekst": "Hva er 7 * 8?", "svar": 56}, {"tekst": "Hva er 9 * 6?", "svar": 54}],
                    stdin_input=["56", "femtifire", "45"],
                ),
                samtale(
                    "Hva er 7 * 8?", inn("56"), "Riktig!",
                    "Hva er 9 * 6?", inn("femtifire"), "Skriv et helt tall.", inn("45"), "Feil. Svaret er 54.",
                    "Du fikk 1 av 2 poeng.",
                ),
            ),
            (
                inndata(
                    oppgaver=[{"tekst": "Hva er 3 * 4?", "svar": 12}],
                    stdin_input=["tolv", "12,0", "12"],
                ),
                samtale(
                    "Hva er 3 * 4?", inn("tolv"), "Skriv et helt tall.", inn("12,0"), "Skriv et helt tall.", inn("12"), "Riktig!",
                    "Du fikk 1 av 1 poeng.",
                ),
            ),
            (
                inndata(
                    oppgaver=[{"tekst": "Hva er 5 * 5?", "svar": 25}, {"tekst": "Hva er 6 * 7?", "svar": 42}],
                    stdin_input=["25", "42"],
                ),
                samtale(
                    "Hva er 5 * 5?", inn("25"), "Riktig!",
                    "Hva er 6 * 7?", inn("42"), "Riktig!",
                    "Du fikk 2 av 2 poeng.",
                ),
            ),
        ]

        class tekst_mot_tall(MessageStep, ExerciseStep):
            """
Svaret fra `input()` er tekst, mens det riktige svaret er et tall. `"56" == 56` er `False`. Gjør svaret om til et tall med `int(...)` inne i en `try`-blokk.
            """

            def solution(self, oppgaver: List[dict]):
                poeng = 0
                for o in oppgaver:
                    print(o["tekst"])
                    svar = input()
                    if svar == o["svar"]:
                        print("Riktig!")
                        poeng = poeng + 1
                    else:
                        print(f"Feil. Svaret er {o['svar']}.")
                print(f"Du fikk {poeng} av {len(oppgaver)} poeng.")

    final_text = """
Gratulerer! Du har fullført kapittel 20 og hele kurset.

I den viderekommende delen har du lært å

- bruke `while`, `break`, `enumerate` og `zip`,
- hente moduler som `random`, `math` og `statistics`,
- lese inn og rydde i tekst og tall fra brukeren,
- fange feil med `try` og `except`,
- bruke tupler, mengder, sortering med `key` og listeforståelse,
- løse matematikk og simulere tilfeldige forsøk,
- lage egne klasser med attributter og metoder.

Prøv å bygge videre på quizen. Du kan lage en klasse `Sporsmal` med en metode `sjekk(svar)`, blande rekkefølgen med `random.shuffle`, eller gi poeng etter hvor fort brukeren svarer. Det beste du kan gjøre nå, er å finne på et eget prosjekt og bygge det.
    """
