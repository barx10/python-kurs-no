# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
from random import randint, choice, shuffle

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page

TITTEL = "Når noe går galt"
NIVAA = "Viderekommende"

ORD = ["tre", "hei", "x", "fem", "2,5", "abc", "ti"]


def inndata(*linjer):
    return {"stdin_input": list(linjer)}


def med_ekko(linjer, utskrift):
    return "\n".join(f"<input: {linje}>" for linje in linjer) + "\n" + utskrift


def inn(linje):
    return f"<input: {linje}>"


def samtale(*linjer):
    return "\n".join(linjer)


class LeseFeilmeldinger(Page):
    title = "Lese en feilmelding"

    class forste_feilmelding(VerbatimStep):
        """
Alle som programmerer, får feilmeldinger hele tiden. En feilmelding er ikke et tegn på at du har gjort noe dumt. Den er Pythons måte å fortelle deg *hva* som gikk galt og *hvor*.

Hva tror du skjer når du kjører dette programmet?

__program_indented__
        """

        predicted_output_choices = [
            "8\n8",
            "8\nfirefire",
            "44\nfirefire",
            "8",
        ]
        correct_output = "Error"

        def program(self):
            def dobbel(tekst):
                tall = int(tekst)
                return tall * 2

            print(dobbel("4"))
            print(dobbel("fire"))

    class del_paa_null(VerbatimStep):
        """
Programmet skrev ut `8` og stoppet så med en feilmelding. Les feilmeldingen *nedenfra og opp*:

1. Den nederste linjen sier hvilken type feil det er, her `ValueError`, og gir en kort forklaring: `int()` fikk tekst som ikke kan gjøres om til et heltall, nemlig `'fire'`.
2. Linjene over viser hvor feilen skjedde. Den nederste av dem er linjen der det gikk galt, `tall = int(tekst)` inni `dobbel`.
3. Lenger opp står linjen som kalte funksjonen, `print(dobbel("fire"))`.

Start alltid med den nederste linjen. Den sier oftest mest.

Her er en annen feil. Hva skjer?

__program_indented__
        """

        predicted_output_choices = [
            "12",
            "0",
            "4.0",
            "12.0",
        ]
        correct_output = "Error"

        def program(self):
            poeng = [4, 7, 1]
            antall = 0
            print(sum(poeng) / antall)

    class indeks_utenfor(VerbatimStep):
        """
Denne gangen er det en `ZeroDivisionError`: programmet prøvde å dele på null.

Typen feil gir et godt hint om hva du skal se etter. Hva skjer her?

__program_indented__
        """

        predicted_output_choices = [
            "Cia",
            "Bo",
            "None",
            "['Ali', 'Bo', 'Cia']",
        ]
        correct_output = "Error"

        def program(self):
            navn = ["Ali", "Bo", "Cia"]
            print(navn[3])

    class snitt_tom_liste(Oving):
        """
`IndexError` betyr at du har bedt om en plass i listen som ikke finnes. Listen har tre elementer, med indeks `0`, `1` og `2`, så `navn[3]` finnes ikke.

Noen feil kan du unngå ved å sjekke først. Denne funksjonen regner ut gjennomsnittet av en liste med tall:

    __copyable__
    def snitt(tall):
        return sum(tall) / len(tall)

Den krasjer med en `ZeroDivisionError` hvis listen er tom, fordi `len([])` er `0`. Endre funksjonen slik at den returnerer `0` når listen er tom. Ellers skal den returnere gjennomsnittet som før.
        """

        requirements = "Funksjonen `snitt(tall)` skal *returnere* gjennomsnittet av tallene i listen, eller `0` hvis listen er tom."

        hints = """
Feilen skjer bare når listen er tom.
Sjekk om listen er tom før du deler.
En liste er tom når lengden er `0`.
Bruk `if len(tall) == 0:` øverst i funksjonen.
Inne i `if`-blokken returnerer du `0`.
Etter `if`-blokken lar du den gamle `return`-linjen stå.
        """

        def solution(self):
            def snitt(tall: list):
                if len(tall) == 0:
                    return 0
                return sum(tall) / len(tall)

            return snitt

        @classmethod
        def generate_inputs(cls):
            return {"tall": [randint(-10, 20) for _ in range(randint(0, 6))]}

        tests = [
            ([4, 7, 1], 4.0),
            ([], 0),
            ([5], 5.0),
            ([1, 2], 1.5),
        ]

    final_text = """
Bra! Her er noen feiltyper du kommer til å møte ofte:

| Feiltype | Betyr |
| --- | --- |
| `NameError` | Du bruker et navn som ikke finnes, ofte en skrivefeil. |
| `TypeError` | Du blander typer som ikke passer sammen, som `"3" + 1`. |
| `ValueError` | Typen er riktig, men verdien passer ikke, som `int("fire")`. |
| `IndexError` | Plassen i listen finnes ikke. |
| `KeyError` | Nøkkelen finnes ikke i ordboken. |
| `ZeroDivisionError` | Du deler på null. |

Ikke alle feil kan du sjekke for på forhånd. Du kan ikke vite hva brukeren skriver. På neste side lærer du å fange feilen når den skjer.
    """


class TryOgExcept(Page):
    title = "Fange feil med `try` og `except`"

    class forste_try(VerbatimStep):
        """
Med `try` og `except` kan programmet ditt fange en feil i stedet for å krasje:

- Koden under `try:` kjøres som vanlig.
- Hvis det skjer en feil av typen som står etter `except`, hopper Python rett ned til koden under `except`.
- Etterpå fortsetter programmet som før.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Det var ikke et tall.\nProgrammet fortsetter.",
            "Dobbelt så mye: tretre\nProgrammet fortsetter.",
            "Det var ikke et tall.",
            "Dobbelt så mye: 6\nDet var ikke et tall.\nProgrammet fortsetter.",
        ]

        def program(self):
            tekst = "tre"
            try:
                tall = int(tekst)
                print("Dobbelt så mye:", tall * 2)
            except ValueError:
                print("Det var ikke et tall.")
            print("Programmet fortsetter.")

    class try_uten_feil(VerbatimStep):
        """
`int("tre")` ga en `ValueError`, så Python hoppet over resten av `try`-blokken. Linjen med `Dobbelt så mye` ble aldri kjørt.

Hva skjer når det ikke blir noen feil? Her er det samme programmet med `tekst = "3"`:

__program_indented__
        """

        predicted_output_choices = [
            "Dobbelt så mye: 6\nProgrammet fortsetter.",
            "Dobbelt så mye: 6\nDet var ikke et tall.\nProgrammet fortsetter.",
            "Dobbelt så mye: 33\nProgrammet fortsetter.",
            "Det var ikke et tall.\nProgrammet fortsetter.",
        ]

        def program(self):
            tekst = "3"
            try:
                tall = int(tekst)
                print("Dobbelt så mye:", tall * 2)
            except ValueError:
                print("Det var ikke et tall.")
            print("Programmet fortsetter.")

    class dobbelt_tall(Oving):
        """
Når det ikke blir noen feil, kjøres hele `try`-blokken, og koden under `except` hoppes over.

Skriv et program som leser inn et helt tall fra brukeren og skriver ut det dobbelte. Hvis brukeren skriver noe som ikke er et helt tall, skal programmet skrive ut `Det var ikke et helt tall.` i stedet for å krasje.

For eksempel skal inndataene `4` gi:

    Dobbelt så mye er 8.

og inndataene `fire` skal gi:

    Det var ikke et helt tall.
        """

        requirements = "Programmet skal lese inn et helt tall og skrive ut `Dobbelt så mye er <tall * 2>.`, eller `Det var ikke et helt tall.` hvis svaret ikke er et helt tall."

        hints = """
Les inn svaret med `tekst = input()`.
Det er `int(tekst)` som kan gå galt.
Legg den inn i en `try`-blokk.
Utskriften av det dobbelte kan stå i samme `try`-blokk, rett under.
Etter `try`-blokken skriver du `except ValueError:`.
Under `except` skriver du ut `Det var ikke et helt tall.`.
        """

        parsons_solution = True

        def solution(self):
            tekst = input()
            try:
                tall = int(tekst)
                print(f"Dobbelt så mye er {tall * 2}.")
            except ValueError:
                print("Det var ikke et helt tall.")

        @classmethod
        def generate_inputs(cls):
            return inndata(choice([str(randint(-50, 50)), choice(ORD)]))

        tests = [
            (inndata("4"), med_ekko(["4"], "Dobbelt så mye er 8.")),
            (inndata("fire"), med_ekko(["fire"], "Det var ikke et helt tall.")),
            (inndata("-3"), med_ekko(["-3"], "Dobbelt så mye er -6.")),
            (inndata("2.5"), med_ekko(["2.5"], "Det var ikke et helt tall.")),
        ]

        class brukte_float(MessageStep, ExerciseStep):
            """
Oppgaven ber om et *helt* tall. Bruk `int(...)`, ikke `float(...)`. Da blir `2.5` regnet som ugyldig.
            """

            def solution(self):
                tekst = input()
                try:
                    tall = float(tekst)
                    print(f"Dobbelt så mye er {tall * 2}.")
                except ValueError:
                    print("Det var ikke et helt tall.")

    class summer_tall(Oving):
        """
Skriv en funksjon `summer_tall(linje)` som får en linje med tekst og returnerer summen av alle bitene som er hele tall. Bitene er skilt med mellomrom. Biter som ikke er hele tall, skal hoppes over.

For eksempel skal `summer_tall("3 x 7 tre 2")` returnere `12`, og `summer_tall("hei på deg")` skal returnere `0`.
        """

        requirements = "Funksjonen `summer_tall(linje)` skal *returnere* summen av bitene i `linje` som er hele tall, og hoppe over resten."

        hints = """
Lag en variabel for summen som starter på `0`.
Del opp linjen med `linje.split()` og gå gjennom bitene med en `for`-løkke.
For hver bit prøver du å gjøre den om til et tall med `int(...)`.
Legg `int(...)` inn i en `try`-blokk.
Hvis det går bra, legger du tallet til summen i samme `try`-blokk.
Under `except ValueError:` vil du bare gå videre til neste bit. Det kan du gjøre med `continue`, som du lærte i kapittel 13.
Returner summen etter løkken, uten innrykk under `for`.
        """

        parsons_solution = True

        def solution(self):
            def summer_tall(linje: str):
                summen = 0
                for bit in linje.split():
                    try:
                        summen = summen + int(bit)
                    except ValueError:
                        continue
                return summen

            return summer_tall

        @classmethod
        def generate_inputs(cls):
            biter = [choice([str(randint(-20, 50)), choice(ORD)]) for _ in range(randint(0, 7))]
            return {"linje": " ".join(biter)}

        tests = [
            ("3 x 7 tre 2", 12),
            ("1 2 3", 6),
            ("hei på deg", 0),
            ("", 0),
            ("-4 10 2,5", 6),
        ]

    class flere_except(VerbatimStep):
        """
Det kan gå galt på flere måter. Du kan ha flere `except`-blokker under samme `try`, én for hver type feil. Python bruker den første som passer.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "10.0\nKan ikke dele på null\nIkke et tall",
            "10.0\nIkke et tall\nIkke et tall",
            "10\nKan ikke dele på null\nIkke et tall",
            "10.0",
        ]

        def program(self):
            tekster = ["10", "0", "tre"]
            for tekst in tekster:
                try:
                    print(100 / int(tekst))
                except ValueError:
                    print("Ikke et tall")
                except ZeroDivisionError:
                    print("Kan ikke dele på null")

    class deling(Oving):
        """
Skriv et program som leser inn to tall og skriver ut det første delt på det andre, rundet av til to desimaler. Tallene kan være desimaltall, så bruk `float(...)`.

Les inn begge linjene først, med `tekst1 = input()` og `tekst2 = input()`, før `try`.

- Hvis et av svarene ikke er et tall, skal programmet skrive ut `Det var ikke et tall.`
- Hvis det andre tallet er `0`, skal programmet skrive ut `Kan ikke dele på null.`

For eksempel skal inndataene `7` og `2` gi:

    3.5
        """

        requirements = "Programmet skal lese inn to tall og skrive ut det første delt på det andre, rundet av til to desimaler, med egne meldinger for ugyldige tall og deling på null."

        hints = """
Les inn de to svarene som tekst med `input()` før `try`.
Inne i `try`-blokken gjør du dem om til tall med `float(...)` og deler.
Skriv ut svaret med `round(..., 2)`.
Etter `try`-blokken trenger du to `except`-blokker.
Den ene er `except ValueError:` og skriver ut `Det var ikke et tall.`.
Den andre er `except ZeroDivisionError:` og skriver ut `Kan ikke dele på null.`.
        """

        parsons_solution = True

        def solution(self):
            tekst1 = input()
            tekst2 = input()
            try:
                svar = float(tekst1) / float(tekst2)
                print(round(svar, 2))
            except ValueError:
                print("Det var ikke et tall.")
            except ZeroDivisionError:
                print("Kan ikke dele på null.")

        @classmethod
        def generate_inputs(cls):
            return inndata(
                choice([str(randint(-20, 20)), choice(ORD)]),
                choice([str(randint(-9, 9)), "0", choice(ORD)]),
            )

        tests = [
            (inndata("7", "2"), med_ekko(["7", "2"], "3.5")),
            (inndata("1", "0"), med_ekko(["1", "0"], "Kan ikke dele på null.")),
            (inndata("sju", "2"), med_ekko(["sju", "2"], "Det var ikke et tall.")),
            (inndata("1", "tre"), med_ekko(["1", "tre"], "Det var ikke et tall.")),
            (inndata("1", "3"), med_ekko(["1", "3"], "0.33")),
            (inndata("2.5", "0.5"), med_ekko(["2.5", "0.5"], "5.0")),
        ]

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Rund av svaret til to desimaler med `round(..., 2)`.
            """

            def solution(self):
                tekst1 = input()
                tekst2 = input()
                try:
                    svar = float(tekst1) / float(tekst2)
                    print(svar)
                except ValueError:
                    print("Det var ikke et tall.")
                except ZeroDivisionError:
                    print("Kan ikke dele på null.")

    final_text = """
Flott! Du kan også skrive `except:` uten noen feiltype. Da fanges *alle* feil, også skrivefeil i din egen kode, som en `NameError`. Det gjør feilene vanskelige å finne. Skriv derfor alltid hvilken feiltype du venter.

Hold også `try`-blokken kort. Legg bare inn den koden som kan gå galt, og det som skal skje hvis den går bra.
    """


class SporIgjen(Page):
    title = "Spør igjen til svaret er gyldig"

    class gyldig_alder(VerbatimStep):
        """
I kapittel 13 brukte du `while True` og `break` til å vente på riktig svar. Sammen med `try` og `except` gir det et program som spør igjen helt til brukeren skriver noe gyldig.

Kjør programmet. Skriv først noe som ikke er et helt tall, for eksempel `femten`, og deretter et helt tall:

__program_indented__
        """

        stdin_input = ["femten", "15,5", "15"]

        def program(self):
            while True:
                tekst = input()
                try:
                    alder = int(tekst)
                    break
                except ValueError:
                    print("Skriv et helt tall.")
            print(f"Du er {alder} år.")

    class terningvalg(Oving):
        """
Legg merke til hvor `break` står: rett etter `int(tekst)`, inne i `try`-blokken. Python kommer bare dit når `int(tekst)` gikk bra. Gikk den galt, hopper Python til `except`, og løkken går en runde til.

Skriv et program som ber brukeren velge et tall på en terning. Programmet skal spørre igjen helt til brukeren skriver et helt tall fra 1 til 6.

- Hvis svaret ikke er et helt tall, skriver programmet ut `Det er ikke et helt tall.`
- Hvis tallet er mindre enn 1 eller større enn 6, skriver programmet ut `Tallet må være fra 1 til 6.`
- Når svaret er gyldig, skriver programmet ut `Du valgte <tall>.` og stopper.

For eksempel skal inndataene `sju`, `7` og `4` gi:

    Det er ikke et helt tall.
    Tallet må være fra 1 til 6.
    Du valgte 4.
        """

        requirements = "Programmet skal spørre til brukeren skriver et helt tall fra 1 til 6, med egne meldinger for ugyldige svar, og til slutt skrive ut `Du valgte <tall>.`"

        hints = """
Bruk `while True:` og les inn et svar øverst i løkken.
Gjør svaret om til et heltall inne i en `try`-blokk.
Under `except ValueError:` skriver du ut `Det er ikke et helt tall.`.
Inne i `try`-blokken, etter `int(...)`, sjekker du om tallet er fra 1 til 6.
Betingelsen kan være `tall >= 1 and tall <= 6`.
Hvis tallet er gyldig, avslutter du løkken med `break`.
Ellers skriver du ut `Tallet må være fra 1 til 6.`.
Etter løkken skriver du ut hvilket tall brukeren valgte.
        """

        parsons_solution = True

        def solution(self):
            while True:
                tekst = input()
                try:
                    tall = int(tekst)
                    if tall >= 1 and tall <= 6:
                        break
                    print("Tallet må være fra 1 til 6.")
                except ValueError:
                    print("Det er ikke et helt tall.")
            print(f"Du valgte {tall}.")

        @classmethod
        def generate_inputs(cls):
            ugyldige = [choice([choice(ORD), str(randint(-5, 0)), str(randint(7, 20))]) for _ in range(randint(0, 3))]
            return inndata(*ugyldige, str(randint(1, 6)))

        tests = [
            (inndata("4"), samtale(inn("4"), "Du valgte 4.")),
            (
                inndata("sju", "7", "4"),
                samtale(
                    inn("sju"), "Det er ikke et helt tall.",
                    inn("7"), "Tallet må være fra 1 til 6.",
                    inn("4"), "Du valgte 4.",
                ),
            ),
            (
                inndata("0", "2,5", "6"),
                samtale(
                    inn("0"), "Tallet må være fra 1 til 6.",
                    inn("2,5"), "Det er ikke et helt tall.",
                    inn("6"), "Du valgte 6.",
                ),
            ),
            (
                inndata("-1", "1"),
                samtale(
                    inn("-1"), "Tallet må være fra 1 til 6.",
                    inn("1"), "Du valgte 1.",
                ),
            ),
        ]

        class glemt_grense(MessageStep, ExerciseStep):
            """
Programmet ditt godtar tall som `7` og `0`. Sjekk at tallet er fra 1 til 6 før du avslutter løkken med `break`.
            """

            def solution(self):
                while True:
                    tekst = input()
                    try:
                        tall = int(tekst)
                        break
                    except ValueError:
                        print("Det er ikke et helt tall.")
                print(f"Du valgte {tall}.")

    class snitt_til_ferdig(Oving):
        """
Nå skal du lage et program som regner ut gjennomsnittet av tall brukeren skriver inn, ett tall per linje. Til slutt skriver brukeren `ferdig`.

- Hvis en linje ikke er et tall, skriver programmet ut `Ugyldig: <linjen>` og fortsetter.
- Når brukeren skriver `ferdig`, skriver programmet ut `Snitt: <gjennomsnitt>`, rundet av til to desimaler.
- Hvis brukeren ikke har skrevet noen gyldige tall, skriver programmet ut `Ingen tall.` i stedet.

Bruk `float(...)`, slik at brukeren også kan skrive desimaltall. For eksempel skal inndataene `3`, `tre`, `2.5` og `ferdig` gi:

    Ugyldig: tre
    Snitt: 2.75
        """

        requirements = "Programmet skal lese inn tall til brukeren skriver `ferdig`, skrive ut `Ugyldig: <linjen>` for linjer som ikke er tall, og til slutt skrive ut `Snitt: <gjennomsnitt>` eller `Ingen tall.`"

        hints = """
Lag en tom liste for tallene før løkken.
Bruk `while True:` og les inn en linje øverst i løkken.
Sjekk først om linjen er `ferdig`. I så fall avslutter du løkken med `break`.
Ellers prøver du å gjøre linjen om til et tall med `float(...)` inne i en `try`-blokk, og legger tallet til i listen.
Under `except ValueError:` skriver du ut `Ugyldig:` og linjen med en f-streng.
Etter løkken sjekker du om listen er tom med `len(...)`.
Hvis den ikke er tom, regner du ut `sum(...) / len(...)` og runder av med `round(..., 2)`.
        """

        parsons_solution = True

        def solution(self):
            tall = []
            while True:
                tekst = input()
                if tekst == "ferdig":
                    break
                try:
                    tall.append(float(tekst))
                except ValueError:
                    print(f"Ugyldig: {tekst}")
            if len(tall) == 0:
                print("Ingen tall.")
            else:
                print(f"Snitt: {round(sum(tall) / len(tall), 2)}")

        @classmethod
        def generate_inputs(cls):
            linjer = [choice([str(randint(-10, 30)), f"{randint(0, 9)}.{randint(1, 9)}", choice(ORD)]) for _ in range(randint(0, 4))]
            linjer.append(str(randint(-10, 30)))
            shuffle(linjer)
            return inndata(*linjer, "ferdig")

        tests = [
            (
                inndata("3", "tre", "2.5", "ferdig"),
                samtale(
                    inn("3"), inn("tre"), "Ugyldig: tre",
                    inn("2.5"), inn("ferdig"), "Snitt: 2.75",
                ),
            ),
            (
                inndata("4", "5", "ferdig"),
                samtale(inn("4"), inn("5"), inn("ferdig"), "Snitt: 4.5"),
            ),
            (
                inndata("ferdig"),
                samtale(inn("ferdig"), "Ingen tall."),
            ),
            (
                inndata("hei", "ferdig"),
                samtale(inn("hei"), "Ugyldig: hei", inn("ferdig"), "Ingen tall."),
            ),
            (
                inndata("1", "2", "2", "ferdig"),
                samtale(inn("1"), inn("2"), inn("2"), inn("ferdig"), "Snitt: 1.67"),
            ),
        ]

        class glemt_tom_liste(MessageStep, ExerciseStep):
            """
Hva skjer hvis brukeren skriver `ferdig` med en gang? Da er listen tom, og du deler på null. Sjekk om listen er tom før du regner ut gjennomsnittet, og skriv i så fall ut `Ingen tall.`
            """

            def solution(self):
                tall = []
                while True:
                    tekst = input()
                    if tekst == "ferdig":
                        break
                    try:
                        tall.append(float(tekst))
                    except ValueError:
                        print(f"Ugyldig: {tekst}")
                print(f"Snitt: {round(sum(tall) / len(tall), 2)}")

            tests = [
                (inndata("3", "tre", "2.5", "ferdig"), None),
                (inndata("4", "5", "ferdig"), None),
            ]

    final_text = """
Bra jobbet! Mønsteret med `while True`, `try`, `except` og `break` er nyttig hver gang du leser inn noe fra brukeren. Nå krasjer ikke programmene dine lenger når noen skriver tull.

På den siste siden snur vi det rundt: Du lærer å lage dine egne feilmeldinger.
    """


class EgneFeil(Page):
    title = "Lage egne feil med `raise`"

    class forste_raise(VerbatimStep):
        """
Noen ganger er det koden *din* som bør si fra om at noe er galt. En alder kan for eksempel ikke være negativ, selv om `-3` er et gyldig heltall.

Med `raise` kan du lage en feil selv. Du skriver feiltypen og en melding i parentes. Hva skjer?

__program_indented__
        """

        predicted_output_choices = [
            "15\n-3",
            "15\nAlderen kan ikke være negativ.",
            "15\nNone",
            "15",
        ]
        correct_output = "Error"

        def program(self):
            def sjekk_alder(alder):
                if alder < 0:
                    raise ValueError("Alderen kan ikke være negativ.")
                return alder

            print(sjekk_alder(15))
            print(sjekk_alder(-3))

    class fange_egen_feil(VerbatimStep):
        """
Programmet stoppet med en `ValueError`, og meldingen din står nederst i feilmeldingen. Den som bruker funksjonen, får vite nøyaktig hva som er galt.

En feil du lager med `raise`, kan fanges med `try` og `except` som alle andre feil. Skriver du `except ValueError as feil:`, får du selve feilen i variabelen `feil`. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "Noe gikk galt: Alderen kan ikke være negativ.",
            "Noe gikk galt: ValueError",
            "Noe gikk galt: -3",
            "-3",
        ]

        def program(self):
            def sjekk_alder(alder):
                if alder < 0:
                    raise ValueError("Alderen kan ikke være negativ.")
                return alder

            try:
                print(sjekk_alder(-3))
            except ValueError as feil:
                print("Noe gikk galt:", feil)

    class rabatt(Oving):
        """
`print(sjekk_alder(-3))` ble aldri ferdig. Feilen skjedde inni funksjonen, og Python hoppet rett til `except`. Når du skriver ut `feil`, får du meldingen du ga til `raise`.

Skriv en funksjon `pris_med_rabatt(pris, rabatt)`. `rabatt` er i prosent. Funksjonen skal returnere prisen etter rabatt, rundet av til to desimaler. Hvis rabatten er mindre enn 0 eller større enn 100, skal funksjonen lage en feil med

    raise ValueError("Rabatten må være fra 0 til 100.")

For eksempel skal `pris_med_rabatt(200, 25)` returnere `150.0`.
        """

        requirements = "Funksjonen `pris_med_rabatt(pris, rabatt)` skal *returnere* prisen etter rabatt, rundet av til to desimaler, og lage en `ValueError` hvis rabatten ikke er fra 0 til 100."

        hints = """
Start med å sjekke rabatten øverst i funksjonen.
Rabatten er ugyldig hvis `rabatt < 0` eller `rabatt > 100`.
Bruk `or` for å sette sammen de to betingelsene.
Inne i `if`-blokken skriver du `raise`-linjen fra oppgaveteksten.
Etter `if`-blokken regner du ut prisen. Med 25 % rabatt betaler du 75 % av prisen.
Prisen etter rabatt er `pris * (100 - rabatt) / 100`.
Returner svaret med `round(..., 2)`.
        """

        def solution(self):
            def pris_med_rabatt(pris: int, rabatt: int):
                if rabatt < 0 or rabatt > 100:
                    raise ValueError("Rabatten må være fra 0 til 100.")
                return round(pris * (100 - rabatt) / 100, 2)

            return pris_med_rabatt

        @classmethod
        def generate_inputs(cls):
            return {"pris": randint(1, 1000), "rabatt": randint(0, 100)}

        tests = [
            ((200, 25), 150.0),
            ((99.9, 0), 99.9),
            ((50, 100), 0.0),
            ((10, 33), 6.7),
            ((100, 120), "ValueError: Rabatten må være fra 0 til 100."),
            ((100, -5), "ValueError: Rabatten må være fra 0 til 100."),
        ]

        class returnerer_melding(MessageStep, ExerciseStep):
            """
Du returnerer meldingen som tekst. Da kan den som bruker funksjonen, tro at alt gikk bra. Bruk `raise ValueError(...)` i stedet for `return`.
            """

            def solution(self):
                def pris_med_rabatt(pris: int, rabatt: int):
                    if rabatt < 0 or rabatt > 100:
                        return "Rabatten må være fra 0 til 100."
                    return round(pris * (100 - rabatt) / 100, 2)

                return pris_med_rabatt

        class glemt_negativ(MessageStep, ExerciseStep):
            """
Hva med en negativ rabatt, som `-5`? Den skal også gi en feil.
            """

            def solution(self):
                def pris_med_rabatt(pris: int, rabatt: int):
                    if rabatt > 100:
                        raise ValueError("Rabatten må være fra 0 til 100.")
                    return round(pris * (100 - rabatt) / 100, 2)

                return pris_med_rabatt

            tests = [
                ((200, 25), None),
                ((100, -5), None),
            ]

    final_text = """
Gratulerer! Du har fullført kapittel 16. Nå kan du

- lese en feilmelding nedenfra og opp,
- fange feil med `try` og `except`,
- spørre brukeren igjen til svaret er gyldig,
- lage dine egne feil med `raise`.

I kapittel 17 ser vi på flere måter å lagre data på: tupler, mengder og listeforståelse.
    """
