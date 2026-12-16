# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
from random import randint, choice, sample

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page

TITTEL = "Tekst og tall fra brukeren"
NIVAA = "Viderekommende"

ORD = ["hei", "Hei", "python", "er", "gøy", "og", "lett", "HEI", "kode"]


def inndata(*linjer):
    return {"stdin_input": list(linjer)}


def med_ekko(linjer, utskrift):
    return "\n".join(f"<input: {linje}>" for linje in linjer) + "\n" + utskrift


class TekstEllerTall(Page):
    title = "Tekst eller tall?"

    class tekst_pluss_tekst(VerbatimStep):
        """
I Python er `"3"` og `3` to forskjellige ting. Det første er en streng, altså tekst, og det andre er et heltall. Det har stor betydning for hva `+` gjør.

Hva tror du programmet skriver ut?

__program_indented__
        """

        predicted_output_choices = ["34", "7", "3 4", "12"]

        def program(self):
            a = "3"
            b = "4"
            print(a + b)

    class int_og_float(VerbatimStep):
        """
For tekst betyr `+` å sette sammen. For å regne må vi først gjøre teksten om til et tall:

- `int(tekst)` gir et heltall.
- `float(tekst)` gir et desimaltall.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "7\n5.0",
            "34\n5.0",
            "7\n2.52.5",
            "7\n5",
        ]

        def program(self):
            print(int("3") + int("4"))
            print(float("2.5") * 2)

    class input_er_tekst(VerbatimStep):
        """
`input()` gir *alltid* en streng, også når brukeren skriver et tall. Kjør programmet og skriv inn alderen din:

__program_indented__
        """

        stdin_input = ["15"]
        predicted_output_choices = ["16", "151", "15"]
        correct_output = "Error"

        def program(self):
            alder = input()
            print(alder + 1)

    class neste_aar(Oving):
        """
Du fikk `TypeError`, fordi Python ikke kan legge sammen en streng og et tall. Løsningen er å gjøre svaret om til et tall med en gang: `alder = int(input())`.

Skriv et program som leser inn alderen til brukeren og skriver ut hvor gammel brukeren blir neste år. Hvis brukeren skriver `15`, skal programmet skrive ut:

    Neste år er du 16 år.
        """

        requirements = "Programmet skal lese inn en alder med `input()` og skrive ut `Neste år er du <alder + 1> år.`"

        hints = """
Les inn svaret med `input()`.
Gjør svaret om til et heltall med `int(...)`.
Du kan skrive begge deler på én linje: `alder = int(input())`.
Bruk en f-streng til utskriften: `f"Neste år er du {alder + 1} år."`.
        """

        def solution(self):
            alder = int(input())
            print(f"Neste år er du {alder + 1} år.")

        @classmethod
        def generate_inputs(cls):
            return inndata(str(randint(1, 99)))

        tests = [
            (inndata("15"), med_ekko(["15"], "Neste år er du 16 år.")),
            (inndata("0"), med_ekko(["0"], "Neste år er du 1 år.")),
            (inndata("42"), med_ekko(["42"], "Neste år er du 43 år.")),
        ]

    class kalkulator(Oving):
        """
Nå skal du lage en liten kalkulator. Programmet skal lese inn tre linjer:

1. et tall,
2. en regneart, som er ett av tegnene `+`, `-`, `*` eller `/`,
3. et tall til.

Programmet skal skrive ut svaret. Bruk `float(input())` for tallene, slik at brukeren også kan skrive desimaltall. For eksempel skal inndataene `3`, `*` og `4` gi:

    12.0

Du kan anta at brukeren aldri deler på `0`.
        """

        requirements = "Programmet skal lese inn et tall, en regneart (`+`, `-`, `*` eller `/`) og et tall til, og skrive ut svaret som et desimaltall."

        hints = """
Les inn første tall med `tall1 = float(input())`.
Regnearten er tekst, så den leser du inn med bare `regneart = input()`.
Les inn andre tall på samme måte som det første.
Bruk `if`, `elif` og `else` for å sjekke hvilken regneart brukeren skrev, for eksempel `if regneart == "+":`.
Under hver betingelse skriver du ut svaret, for eksempel `print(tall1 + tall2)`.
        """

        parsons_solution = True

        def solution(self):
            tall1 = float(input())
            regneart = input()
            tall2 = float(input())
            if regneart == "+":
                print(tall1 + tall2)
            elif regneart == "-":
                print(tall1 - tall2)
            elif regneart == "*":
                print(tall1 * tall2)
            else:
                print(tall1 / tall2)

        @classmethod
        def generate_inputs(cls):
            return inndata(str(randint(-20, 20)), choice("+-*/"), str(randint(1, 20)))

        tests = [
            (inndata("3", "*", "4"), med_ekko(["3", "*", "4"], "12.0")),
            (inndata("7", "+", "2.5"), med_ekko(["7", "+", "2.5"], "9.5")),
            (inndata("10", "-", "15"), med_ekko(["10", "-", "15"], "-5.0")),
            (inndata("9", "/", "2"), med_ekko(["9", "/", "2"], "4.5")),
        ]

        class brukte_int(MessageStep, ExerciseStep):
            """
Bruk `float(input())` for tallene. Da blir svaret et desimaltall, og brukeren kan også skrive tall som `2.5`.
            """

            def solution(self):
                tall1 = int(input())
                regneart = input()
                tall2 = int(input())
                if regneart == "+":
                    print(tall1 + tall2)
                elif regneart == "-":
                    print(tall1 - tall2)
                elif regneart == "*":
                    print(tall1 * tall2)
                else:
                    print(tall1 / tall2)

            tests = [
                (inndata("3", "*", "4"), None),
                (inndata("10", "-", "15"), None),
            ]

    final_text = """
Bra! Husk regelen: `input()` gir alltid tekst. Skal du regne med svaret, må du bruke `int(...)` eller `float(...)`.

Hva skjer hvis brukeren skriver `tre` i stedet for `3`? Prøv i kalkulatoren din. Det ser vi nærmere på i kapittel 16.
    """


class RyddeITekst(Page):
    title = "Rydde i tekst"

    class mellomrom(VerbatimStep):
        """
Brukere skriver ikke alltid slik vi forventer. Noen trykker mellomrom før eller etter svaret, og noen skriver med store bokstaver.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "False\nTrue",
            "True\nTrue",
            "False\nFalse",
            "True\nFalse",
        ]

        def program(self):
            svar = "  ja "
            print(svar == "ja")
            print(svar.strip() == "ja")

    class strip_og_lower(VerbatimStep):
        """
For Python er `"  ja "` og `"ja"` to forskjellige strenger. Metoden `strip()` fjerner mellomrom i starten og slutten av en streng.

I kapittel 5 så du `lower()`, som gjør alle bokstavene små. Vi kan bruke flere metoder etter hverandre. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "[ja]",
            "[  ja ]",
            "[  JA ]",
            "[Ja]",
        ]

        def program(self):
            svar = "  JA "
            svar = svar.strip().lower()
            print("[" + svar + "]")

    class ja_eller_nei(Oving):
        """
Klammeparentesene i utskriften viser hvor strengen starter og slutter, så du ser at mellomrommene er borte.

Skriv et program som leser inn et svar fra brukeren. Hvis svaret er `ja`, uansett mellomrom før og etter og uansett store eller små bokstaver, skal programmet skrive ut `Du svarte ja.` Ellers skal det skrive ut `Du svarte nei.`

For eksempel skal både `ja`, ` Ja` og `JA ` gi:

    Du svarte ja.
        """

        requirements = "Programmet skal lese inn et svar og skrive ut `Du svarte ja.` hvis svaret er `ja` etter at mellomrom og store bokstaver er ryddet bort, ellers `Du svarte nei.`"

        hints = """
Les inn svaret med `input()`.
Rydd opp i svaret med `.strip()` og `.lower()`.
Lagre det ryddede svaret i en variabel, for eksempel `svar = input().strip().lower()`.
Sjekk med `if svar == "ja":`.
Bruk `else` for alle andre svar.
        """

        parsons_solution = True

        def solution(self):
            svar = input().strip().lower()
            if svar == "ja":
                print("Du svarte ja.")
            else:
                print("Du svarte nei.")

        @classmethod
        def generate_inputs(cls):
            return inndata(choice([" ja", "JA", "Ja ", "nei", "  NEI", "kanskje", "jaa"]))

        tests = [
            (inndata("ja"), med_ekko(["ja"], "Du svarte ja.")),
            (inndata(" Ja"), med_ekko([" Ja"], "Du svarte ja.")),
            (inndata("JA "), med_ekko(["JA "], "Du svarte ja.")),
            (inndata("nei"), med_ekko(["nei"], "Du svarte nei.")),
            (inndata("kanskje"), med_ekko(["kanskje"], "Du svarte nei.")),
        ]

        class glemt_strip(MessageStep, ExerciseStep):
            """
Hva skjer hvis brukeren skriver et mellomrom før `ja`? Bruk `strip()` for å fjerne mellomrommene.
            """

            def solution(self):
                svar = input().lower()
                if svar == "ja":
                    print("Du svarte ja.")
                else:
                    print("Du svarte nei.")

        class glemt_lower(MessageStep, ExerciseStep):
            """
Hva skjer hvis brukeren skriver `JA` med store bokstaver? Bruk `lower()` for å gjøre bokstavene små.
            """

            def solution(self):
                svar = input().strip()
                if svar == "ja":
                    print("Du svarte ja.")
                else:
                    print("Du svarte nei.")

    class desimalkomma(VerbatimStep):
        """
I Norge skriver vi desimaltall med komma, som `3,5`. Python bruker punktum, og `float("3,5")` gir en feilmelding.

Metoden `replace(gammel, ny)` gir en ny streng der all `gammel` tekst er byttet ut med `ny`. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "3.5\n7.0",
            "3,5\n7.0",
            "3.5\n3.53.5",
            "3.5\n7",
        ]

        def program(self):
            tekst = "3,5"
            tekst = tekst.replace(",", ".")
            print(tekst)
            print(float(tekst) * 2)

    class norsk_desimaltall(Oving):
        """
Skriv et program som leser inn prisen for én vare og skriver ut hva tre slike varer koster til sammen, rundet av til to desimaler. Brukeren kan skrive prisen med komma eller punktum.

For eksempel skal inndataene `99,90` gi:

    299.7
        """

        requirements = "Programmet skal lese inn en pris som kan ha desimalkomma, og skrive ut tre ganger prisen, rundet av til to desimaler."

        hints = """
Les inn prisen med `input()`.
Bytt ut komma med punktum med `.replace(",", ".")`.
Gjør teksten om til et desimaltall med `float(...)`.
Gang med `3`.
Skriv ut svaret med `round(..., 2)`.
        """

        def solution(self):
            tekst = input()
            pris = float(tekst.replace(",", "."))
            print(round(pris * 3, 2))

        @classmethod
        def generate_inputs(cls):
            kroner = randint(1, 999)
            ore = randint(0, 99)
            return inndata(f"{kroner}{choice(',.')}{ore:02d}")

        tests = [
            (inndata("99,90"), med_ekko(["99,90"], "299.7")),
            (inndata("100"), med_ekko(["100"], "300.0")),
            (inndata("12.40"), med_ekko(["12.40"], "37.2")),
            (inndata("0,1"), med_ekko(["0,1"], "0.3")),
        ]

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Rund av svaret til to desimaler med `round(..., 2)`. Desimaltall er ikke helt nøyaktige i Python, så uten avrunding kan du få svar som `0.30000000000000004`.
            """

            def solution(self):
                tekst = input()
                pris = float(tekst.replace(",", "."))
                print(pris * 3)

    final_text = """
Flott! `strip`, `lower` og `replace` gir alle en *ny* streng. Den gamle strengen endres ikke. Derfor må du skrive `tekst = tekst.replace(",", ".")` og ikke bare `tekst.replace(",", ".")`.

På neste side deler vi opp tekst i biter.
    """


class DeleOppTekst(Page):
    title = "Dele opp tekst med `split`"

    class forste_split(VerbatimStep):
        """
Metoden `split()` deler en streng opp i en liste av ord. Den deler der det er mellomrom. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['Python', 'er', 'gøy']\n3",
            "Python er gøy\n3",
            "['Python er gøy']\n1",
            "['Python', 'er', 'gøy']\n13",
        ]

        def program(self):
            setning = "Python er gøy"
            ordliste = setning.split()
            print(ordliste)
            print(len(ordliste))

    class antall_ord(Oving):
        """
Skriv en funksjon `antall_ord(tekst)` som returnerer hvor mange ord det er i `tekst`. Ordene er skilt med ett eller flere mellomrom.

For eksempel skal `antall_ord("Python er gøy")` returnere `3`, og `antall_ord("  mange   mellomrom ")` skal returnere `2`.
        """

        requirements = "Funksjonen `antall_ord(tekst)` skal *returnere* antall ord i `tekst`."

        hints = """
Del teksten opp i en liste med `tekst.split()`.
Antall ord er lengden av listen.
Bruk `len(...)` og returner svaret.
Ikke skriv noe mellom parentesene i `split()`. Da håndterer Python flere mellomrom på rad for deg.
        """

        def solution(self):
            def antall_ord(tekst: str):
                return len(tekst.split())

            return antall_ord

        @classmethod
        def generate_inputs(cls):
            ordliste = [choice(ORD) for _ in range(randint(0, 6))]
            return {"tekst": choice([" ", "  ", " "]).join(ordliste) + choice(["", " "])}

        tests = [
            ("Python er gøy", 3),
            ("  mange   mellomrom ", 2),
            ("hei", 1),
            ("", 0),
        ]

        class split_mellomrom(MessageStep, ExerciseStep):
            """
Med `split(" ")` blir hvert enkelt mellomrom et skille, så du får tomme strenger i listen. Skriv `split()` uten noe mellom parentesene.
            """

            def solution(self):
                def antall_ord(tekst: str):
                    return len(tekst.split(" "))

                return antall_ord

    class split_med_skilletegn(VerbatimStep):
        """
Du kan også gi `split` et annet skilletegn. En dato som `17.05.2026` kan deles ved punktumene. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['17', '05', '2026']\n212",
            "['17.05.2026']\n212",
            "['17', '05', '2026']\n2026",
            "[17, 5, 2026]\n212",
        ]

        def program(self):
            dato = "17.05.2026"
            deler = dato.split(".")
            print(deler)
            print(int(deler[2]) - 1814)

    class tell_ord(Oving):
        """
Bitene fra `split` er alltid strenger, så vi brukte `int(...)` for å regne med årstallet. 2026 er 212 år etter 1814.

Skriv en funksjon `tell_ord(tekst, ordet)` som returnerer hvor mange ganger `ordet` forekommer i `tekst`. Store og små bokstaver skal ikke ha noe å si.

For eksempel skal `tell_ord("Hei hei sa han", "hei")` returnere `2`.
        """

        requirements = "Funksjonen `tell_ord(tekst, ordet)` skal *returnere* hvor mange ganger `ordet` forekommer i `tekst`, uten å skille mellom store og små bokstaver."

        hints = """
Gjør både `tekst` og `ordet` om til små bokstaver med `.lower()`.
Del teksten opp i ord med `.split()`.
Lag en teller som starter på `0`.
Gå gjennom ordene med en `for`-løkke.
Øk telleren hver gang et ord er likt `ordet`.
Returner telleren.
        """

        parsons_solution = True

        def solution(self):
            def tell_ord(tekst: str, ordet: str):
                antall = 0
                for del_ord in tekst.lower().split():
                    if del_ord == ordet.lower():
                        antall = antall + 1
                return antall

            return tell_ord

        @classmethod
        def generate_inputs(cls):
            ordliste = [choice(ORD) for _ in range(randint(0, 8))]
            return {"tekst": " ".join(ordliste), "ordet": choice(["hei", "HEI", "python", "kode"])}

        tests = [
            (("Hei hei sa han", "hei"), 2),
            (("Python er gøy og python er lett", "PYTHON"), 2),
            (("hei", "hallo"), 0),
            (("ja JA Ja jA", "ja"), 4),
        ]

        class glemt_lower(MessageStep, ExerciseStep):
            """
`"Hei"` og `"hei"` er forskjellige strenger. Gjør både teksten og ordet om til små bokstaver med `.lower()` før du sammenligner.
            """

            def solution(self):
                def tell_ord(tekst: str, ordet: str):
                    antall = 0
                    for del_ord in tekst.split():
                        if del_ord == ordet:
                            antall = antall + 1
                    return antall

                return tell_ord

        class bare_teksten_lower(MessageStep, ExerciseStep):
            """
Du gjør teksten om til små bokstaver, men ikke ordet du leter etter. Bruk `.lower()` på `ordet` også.
            """

            def solution(self):
                def tell_ord(tekst: str, ordet: str):
                    antall = 0
                    for del_ord in tekst.lower().split():
                        if del_ord == ordet:
                            antall = antall + 1
                    return antall

                return tell_ord

    final_text = """
Bra jobbet! Med `split` kan du gjøre om en linje tekst til en liste du kan gå gjennom med en løkke.

Prøv `"Hei, hei!".split()` i skallet. Tegnsettingen blir med i ordene, så `"Hei,"` og `"hei!"` er ikke like. Det kan du rydde bort med `replace`.

På den siste siden leser vi inn mange tall på én linje.
    """


class EnLinjeMedTall(Page):
    title = "En linje med tall"

    class tall_som_tekst(VerbatimStep):
        """
Ofte er det lettere for brukeren å skrive alle tallene på én linje, som `3 7 2 9`, enn å trykke Enter etter hvert tall. Da kan vi bruke `split`.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "['3', '7', '2', '9']\n37",
            "[3, 7, 2, 9]\n10",
            "['3', '7', '2', '9']\n10",
            "['3 7 2 9']\n37",
        ]

        def program(self):
            linje = "3 7 2 9"
            deler = linje.split()
            print(deler)
            print(deler[0] + deler[1])

    class gjor_om_til_tall(VerbatimStep):
        """
Bitene er fortsatt tekst, så `+` setter dem sammen til `"37"`. Vi må gjøre hver bit om til et tall. Det kan vi gjøre i en løkke som bygger en ny liste.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["[3, 7, 2, 9]\n21", "['3', '7', '2', '9']\n21", "[3, 7, 2, 9]\n3729", "21\n21"]

        def program(self):
            linje = "3 7 2 9"
            tall = []
            for bit in linje.split():
                tall.append(int(bit))
            print(tall)
            print(sum(tall))

    class gjennomsnitt_linje(Oving):
        """
Nå er det ekte tall i listen, uten anførselstegn, og `sum` fungerer.

Skriv et program som leser inn én linje med hele tall skilt med mellomrom, og skriver ut gjennomsnittet av tallene, rundet av til to desimaler. Du kan anta at brukeren skriver minst ett tall.

For eksempel skal inndataene `3 7 2 9` gi:

    5.25
        """

        requirements = "Programmet skal lese inn én linje med hele tall skilt med mellomrom og skrive ut gjennomsnittet, rundet av til to desimaler."

        hints = """
Les inn hele linjen med `linje = input()`.
Lag en tom liste `tall = []`.
Gå gjennom `linje.split()` med en `for`-løkke.
Gjør hver bit om til et heltall med `int(...)` og legg den til i listen med `.append(...)`.
Gjennomsnittet er `sum(tall) / len(tall)`.
Skriv ut svaret med `round(..., 2)`.
        """

        parsons_solution = True

        def solution(self):
            linje = input()
            tall = []
            for bit in linje.split():
                tall.append(int(bit))
            print(round(sum(tall) / len(tall), 2))

        @classmethod
        def generate_inputs(cls):
            return inndata(" ".join(str(randint(-5, 20)) for _ in range(randint(1, 8))))

        tests = [
            (inndata("3 7 2 9"), med_ekko(["3 7 2 9"], "5.25")),
            (inndata("10"), med_ekko(["10"], "10.0")),
            (inndata("1 2 2"), med_ekko(["1 2 2"], "1.67")),
        ]

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Rund av svaret til to desimaler med `round(..., 2)`.
            """

            def solution(self):
                linje = input()
                tall = []
                for bit in linje.split():
                    tall.append(int(bit))
                print(sum(tall) / len(tall))

    class storst_og_minst(Oving):
        """
Skriv et program som leser inn én linje med hele tall skilt med mellomrom, og skriver ut det største og det minste tallet på to linjer. For eksempel skal inndataene `3 10 2` gi:

    Største: 10
    Minste: 2
        """

        requirements = "Programmet skal lese inn én linje med hele tall og skrive ut `Største: <tall>` og `Minste: <tall>`."

        hints = """
Gjør linjen om til en liste med heltall, slik som i forrige oppgave.
Det største tallet finner du med `max(tall)`.
Det minste tallet finner du med `min(tall)`.
Skriv ut svarene med f-strenger, for eksempel `print(f"Største: {max(tall)}")`.
        """

        parsons_solution = True

        def solution(self):
            linje = input()
            tall = []
            for bit in linje.split():
                tall.append(int(bit))
            print(f"Største: {max(tall)}")
            print(f"Minste: {min(tall)}")

        @classmethod
        def generate_inputs(cls):
            return inndata(" ".join(str(t) for t in sample(range(1, 200), randint(1, 6))))

        tests = [
            (inndata("3 10 2"), med_ekko(["3 10 2"], "Største: 10\nMinste: 2")),
            (inndata("5"), med_ekko(["5"], "Største: 5\nMinste: 5")),
            (inndata("9 100 25 1"), med_ekko(["9 100 25 1"], "Største: 100\nMinste: 1")),
        ]

        class sammenligner_tekst(MessageStep, ExerciseStep):
            """
Tallene er fortsatt tekst. Tekst sammenlignes tegn for tegn, så `"3"` regnes som større enn `"10"`. Gjør hver bit om til et tall med `int(...)` først.
            """

            def solution(self):
                deler = input().split()
                print(f"Største: {max(deler)}")
                print(f"Minste: {min(deler)}")

    final_text = """
Gratulerer! Du har fullført kapittel 15. Nå kan du

- gjøre tekst om til tall med `int` og `float`,
- rydde i tekst med `strip`, `lower` og `replace`,
- dele opp tekst med `split`,
- lese inn mange tall på én linje.

Programmene dine krasjer fortsatt hvis brukeren skriver noe som ikke er et tall. I kapittel 16 lærer du å håndtere slike feil.
    """
