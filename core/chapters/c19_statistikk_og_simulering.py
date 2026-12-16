# flake8: NOQA E501
# Kapittel skrevet direkte på norsk av Claude, uten manus.
# Teksten står i kildefilen og skal ikke oversettes.
import math
import random
from random import randint, sample, shuffle
from typing import List

from core.text import MessageStep, ExerciseStep, Oving, VerbatimStep, Page

TITTEL = "Statistikk og simulering"
NIVAA = "Viderekommende"


def tilfeldige_tall(minst=1, mest=9):
    return [randint(1, 10) for _ in range(randint(minst, mest))]


class Sentralmaal(Page):
    title = "Gjennomsnitt og median"

    class gjennomsnitt_eksempel(VerbatimStep):
        """
I statistikk beskriver vi et datasett med noen få tall. Det mest kjente er *gjennomsnittet*: summen av alle verdiene delt på antall verdier.

Du kjenner allerede `sum`, og `len` gir antall elementer i en liste. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["4.4", "22", "4", "5"]

        def program(self):
            karakterer = [4, 5, 3, 6, 4]
            print(sum(karakterer) / len(karakterer))

    class gjennomsnitt(Oving):
        """
Skriv en funksjon `gjennomsnitt(tall)` som tar imot en ikke-tom liste med tall og returnerer gjennomsnittet, rundet av til to desimaler.

For eksempel skal `gjennomsnitt([2, 3, 3])` returnere `2.67`.
        """

        requirements = "Funksjonen `gjennomsnitt(tall)` skal *returnere* gjennomsnittet av tallene i listen, rundet av til to desimaler."

        hints = """
Summen av tallene finner du med `sum(tall)`.
Antall tall finner du med `len(tall)`.
Del summen på antallet.
Rund av med `round(..., 2)` og returner svaret.
        """

        def solution(self):
            def gjennomsnitt(tall: List[int]):
                return round(sum(tall) / len(tall), 2)

            return gjennomsnitt

        @classmethod
        def generate_inputs(cls):
            return {"tall": tilfeldige_tall()}

        tests = [
            ([4, 5, 3, 6, 4], 4.4),
            ([2, 3, 3], 2.67),
            ([1, 2], 1.5),
            ([7], 7.0),
        ]

        class ikke_avrundet(MessageStep, ExerciseStep):
            """
Husk å runde av svaret til to desimaler med `round(..., 2)`.
            """

            def solution(self):
                def gjennomsnitt(tall: List[int]):
                    return sum(tall) / len(tall)

                return gjennomsnitt

    class heltallsdivisjon(VerbatimStep):
        """
Gjennomsnittet kan bli trukket mye opp eller ned av én ekstrem verdi. Derfor bruker vi ofte *medianen* i tillegg: den midterste verdien når tallene står i stigende rekkefølge.

For å finne midten trenger vi et heltall vi kan bruke som indeks. Operatoren `//` deler og runder *ned* til et heltall. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["3\n3", "3.5\n3", "4\n3", "3.5\n3.0"]

        def program(self):
            print(7 // 2)
            print(6 // 2)

    class midterste_element(VerbatimStep):
        """
Med fem tall har de indeksene `0`, `1`, `2`, `3` og `4`. Midten er indeks `2`, som er nettopp `5 // 2`.

Husk at `sorted` fra kapittel 6 gir en ny liste i stigende rekkefølge. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = ["5", "3", "7", "9"]

        def program(self):
            tall = [9, 1, 3, 7, 5]
            sortert = sorted(tall)
            print(sortert[len(sortert) // 2])

    class median(Oving):
        """
Skriv en funksjon `median(tall)` som returnerer medianen av en ikke-tom liste med tall.

- Hvis antallet er *oddetall*, er medianen det midterste tallet i den sorterte listen.
- Hvis antallet er *partall*, finnes det to midterste tall. Da er medianen gjennomsnittet av dem.

For eksempel skal `median([9, 1, 3, 7, 5])` returnere `5`, og `median([4, 8, 6, 5, 3, 7])` skal returnere `5.5`. Den sorterte listen er `[3, 4, 5, 6, 7, 8]`, og de to midterste tallene er `5` og `6`.

Du kan sjekke om et tall `n` er et partall med `n % 2 == 0`.
        """

        requirements = "Funksjonen `median(tall)` skal *returnere* medianen av tallene i listen."

        hints = """
Start med å sortere listen: `sortert = sorted(tall)`.
Lagre `n = len(sortert)` og `midt = n // 2`.
Hvis `n` er et oddetall, er medianen `sortert[midt]`.
Med for eksempel seks tall er `midt = 3`. De to midterste tallene har da indeks `2` og `3`.
De to midterste tallene er altså `sortert[midt - 1]` og `sortert[midt]`.
Når `n` er et partall, er medianen gjennomsnittet av de to midterste tallene. Bruk `if` og `else` for å velge mellom de to tilfellene.
        """

        parsons_solution = True

        def solution(self):
            def median(tall: List[int]):
                sortert = sorted(tall)
                n = len(sortert)
                midt = n // 2
                if n % 2 == 0:
                    return (sortert[midt - 1] + sortert[midt]) / 2
                else:
                    return sortert[midt]

            return median

        @classmethod
        def generate_inputs(cls):
            return {"tall": tilfeldige_tall()}

        tests = [
            ([9, 1, 3, 7, 5], 5),
            ([4, 8, 6, 5, 3, 7], 5.5),
            ([2, 4], 3.0),
            ([10], 10),
            ([3, 1, 2], 2),
        ]

        class ikke_sortert(MessageStep, ExerciseStep):
            """
Medianen er det midterste tallet etter at tallene er *sortert*. Bruk `sorted(tall)` først.
            """

            def solution(self):
                def median(tall: List[int]):
                    n = len(tall)
                    midt = n // 2
                    if n % 2 == 0:
                        return (tall[midt - 1] + tall[midt]) / 2
                    else:
                        return tall[midt]

                return median

        class bare_ett_midttall(MessageStep, ExerciseStep):
            """
Når antallet er et partall, skal medianen være gjennomsnittet av de *to* midterste tallene.
            """

            def solution(self):
                def median(tall: List[int]):
                    sortert = sorted(tall)
                    return sortert[len(sortert) // 2]

                return median

    final_text = """
Bra! Gjennomsnitt og median er to *sentralmål*. De sier noe om hvor midten av dataene ligger.

Prøv selv i skallet: hva er gjennomsnittet og medianen av `[1, 2, 3, 4, 100]`? Hvilket av dem beskriver de fleste tallene best?

På neste side finner vi typetallet og ser på hvor mye tallene sprer seg.
    """


class TypetallOgSpredning(Page):
    title = "Typetall og spredning"

    class telle_med_ordbok(VerbatimStep):
        """
*Typetallet* er verdien som forekommer flest ganger. For å finne det må vi telle hvor mange ganger hver verdi forekommer. En ordbok fra kapittel 12 passer godt: nøklene er verdiene, og verdiene i ordboken er antallet.

Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "{'ja': 3, 'nei': 1}",
            "{'ja': 1, 'nei': 1}",
            "{'ja': 3, 'nei': 1, 'ja': 3}",
            "{'nei': 1, 'ja': 3}",
        ]

        def program(self):
            svar = ["ja", "nei", "ja", "ja"]
            antall = {}
            for valg in svar:
                if valg in antall:
                    antall[valg] = antall[valg] + 1
                else:
                    antall[valg] = 1
            print(antall)

    class typetall(Oving):
        """
Skriv en funksjon `typetall(tall)` som returnerer den verdien som forekommer flest ganger i listen `tall`. Du kan anta at det bare finnes én slik verdi.

For eksempel skal `typetall([2, 3, 3, 5, 3, 2])` returnere `3`.
        """

        requirements = "Funksjonen `typetall(tall)` skal *returnere* den verdien som forekommer flest ganger i listen."

        hints = """
Tell først hvor mange ganger hver verdi forekommer, i en ordbok slik som i forrige steg.
Deretter må du finne nøkkelen med størst antall.
Lag to variabler før en ny løkke: `beste = None` og `flest = 0`.
Gå gjennom ordboken med `for verdi in antall:`.
Hvis `antall[verdi] > flest`, oppdaterer du både `flest` og `beste`.
Returner `beste` til slutt.
        """

        parsons_solution = True

        def solution(self):
            def typetall(tall: List[int]):
                antall = {}
                for verdi in tall:
                    if verdi in antall:
                        antall[verdi] = antall[verdi] + 1
                    else:
                        antall[verdi] = 1
                beste = None
                flest = 0
                for verdi in antall:
                    if antall[verdi] > flest:
                        flest = antall[verdi]
                        beste = verdi
                return beste

            return typetall

        @classmethod
        def generate_inputs(cls):
            # Ulike antall for hver verdi, så typetallet er entydig.
            verdier = sample(range(1, 10), randint(1, 4))
            antall = sample(range(1, 6), len(verdier))
            tall = [v for v, a in zip(verdier, antall) for _ in range(a)]
            shuffle(tall)
            return {"tall": tall}

        tests = [
            ([2, 3, 3, 5, 3, 2], 3),
            ([7], 7),
            ([1, 1, 2], 1),
            ([4, 5, 5, 6, 6, 6], 6),
        ]

        class returnerer_antallet(MessageStep, ExerciseStep):
            """
Funksjonen returnerer *hvor mange ganger* typetallet forekommer. Den skal returnere selve verdien.
            """

            def solution(self):
                def typetall(tall: List[int]):
                    antall = {}
                    for verdi in tall:
                        if verdi in antall:
                            antall[verdi] = antall[verdi] + 1
                        else:
                            antall[verdi] = 1
                    flest = 0
                    for verdi in antall:
                        if antall[verdi] > flest:
                            flest = antall[verdi]
                    return flest

                return typetall

    class standardavvik(Oving):
        """
To klasser kan ha samme gjennomsnitt på en prøve, men i den ene ligger alle nær snittet og i den andre er det store forskjeller. *Standardavviket* måler hvor mye verdiene sprer seg rundt gjennomsnittet.

Slik regner du det ut:

1. Finn gjennomsnittet `snitt`.
2. Regn ut `(x - snitt) ** 2` for hver verdi `x`, og legg sammen.
3. Del summen på antall verdier.
4. Ta kvadratroten av svaret.

Skriv en funksjon `standardavvik(tall)` som returnerer standardavviket, rundet av til to desimaler. For eksempel skal `standardavvik([4, 8, 6, 5, 3, 7])` returnere `1.71`.
        """

        importer = "import math"
        requirements = "Funksjonen `standardavvik(tall)` skal *returnere* standardavviket av tallene i listen, der summen av kvadrerte avvik deles på antall verdier, rundet av til to desimaler."

        hints = """
Importer `math` øverst i programmet.
Regn ut `snitt = sum(tall) / len(tall)`.
Lag en variabel `summen = 0` og gå gjennom alle verdiene i `tall`.
For hver verdi `x` legger du `(x - snitt) ** 2` til `summen`.
Etter løkken deler du `summen` på `len(tall)`.
Ta kvadratroten med `math.sqrt(...)` og rund av med `round(..., 2)`.
        """

        parsons_solution = True

        def solution(self):
            def standardavvik(tall: List[int]):
                snitt = sum(tall) / len(tall)
                summen = 0
                for x in tall:
                    summen = summen + (x - snitt) ** 2
                return round(math.sqrt(summen / len(tall)), 2)

            return standardavvik

        @classmethod
        def generate_inputs(cls):
            return {"tall": tilfeldige_tall(2, 8)}

        tests = [
            ([4, 8, 6, 5, 3, 7], 1.71),
            ([2, 4, 4, 4, 5, 5, 7, 9], 2.0),
            ([5, 5, 5], 0.0),
            ([1, 3], 1.0),
        ]

        class glemt_rot(MessageStep, ExerciseStep):
            """
Du har regnet ut gjennomsnittet av de kvadrerte avvikene. Det siste steget er å ta kvadratroten med `math.sqrt`.
            """

            def solution(self):
                def standardavvik(tall: List[int]):
                    snitt = sum(tall) / len(tall)
                    summen = 0
                    for x in tall:
                        summen = summen + (x - snitt) ** 2
                    return round(summen / len(tall), 2)

                return standardavvik

        class delt_paa_n_minus_en(MessageStep, ExerciseStep):
            """
Du deler på `len(tall) - 1`. Det er standardavviket for et *utvalg*, som du får vite mer om etter denne oppgaven. I denne oppgaven skal du dele på `len(tall)`.
            """

            def solution(self):
                def standardavvik(tall: List[int]):
                    snitt = sum(tall) / len(tall)
                    summen = 0
                    for x in tall:
                        summen = summen + (x - snitt) ** 2
                    return round(math.sqrt(summen / (len(tall) - 1)), 2)

                return standardavvik

            tests = [
                ([4, 8, 6, 5, 3, 7], None),
                ([1, 3], None),
            ]

    class statistics_modul(VerbatimStep):
        """
Nå har du skrevet alt selv. I praksis bruker vi ofte modulen `statistics` fra standardbiblioteket, som har ferdige funksjoner for det samme. Sammenlign med svarene dine:

__program_indented__
        """

        predicted_output_choices = [
            "5.5\n5.5\n1.71",
            "5.5\n5\n1.71",
            "5.5\n5.5\n1.87",
            "5\n5.5\n1.71",
        ]

        def program(self):
            import statistics

            data = [4, 8, 6, 5, 3, 7]
            print(statistics.mean(data))
            print(statistics.median(data))
            print(round(statistics.pstdev(data), 2))

    final_text = """
Svarene stemmer med dine egne funksjoner.

`statistics` har også `statistics.mode` for typetall og `statistics.stdev`. `stdev` deler på `n - 1` i stedet for `n`, og brukes når dataene er et *utvalg* fra en større gruppe. For dataene over gir den `1.87`. Regneark og GeoGebra viser ofte begge variantene, så sjekk hvilken du bruker.

På neste side lager vi våre egne data med tilfeldige tall.
    """


class Simulering(Page):
    title = "Simulering med tilfeldige tall"

    class random_random(VerbatimStep):
        """
I kapittel 14 brukte du `random.randint` og `random.choice`. Til simuleringer trenger vi også `random.random()`, som gir et tilfeldig desimaltall fra og med `0` og opp til (men ikke med) `1`.

Kjør programmet et par ganger:

__program_indented__
        """

        def program(self):
            import random

            print(random.random())
            print(random.random())

    class andel_kron(Oving):
        """
Et tall fra `random.random()` er mindre enn `0.5` i halvparten av tilfellene. Det kan vi bruke til å simulere et myntkast: under `0.5` er kron, ellers mynt.

Skriv en funksjon `andel_kron(antall)` som kaster en mynt `antall` ganger på denne måten og returnerer *andelen* kron, rundet av til tre desimaler. Bruk `random.random() < 0.5` for hvert kast.

Testene setter et fast frø før de kaller funksjonen din. Ikke kall `random.seed` selv.
        """

        fro = 19
        importer = "import random"
        requirements = "Funksjonen `andel_kron(antall)` skal kaste en mynt `antall` ganger med `random.random() < 0.5` og *returnere* andelen kron, rundet av til tre desimaler."

        hints = """
Lag en teller `kron = 0` før løkken.
Bruk `for _ in range(antall):` for å kaste `antall` ganger.
Inni løkken øker du `kron` med 1 hvis `random.random() < 0.5`.
Andelen er antall kron delt på antall kast.
Husk å runde av til tre desimaler før du returnerer.
        """

        parsons_solution = True

        def solution(self):
            def andel_kron(antall: int):
                kron = 0
                for _ in range(antall):
                    if random.random() < 0.5:
                        kron = kron + 1
                return round(kron / antall, 3)

            return andel_kron

        @classmethod
        def generate_inputs(cls):
            return {"antall": randint(1, 500)}

        tests = [(10, None), (100, None), (1000, None)]

        class returnerer_antall(MessageStep, ExerciseStep):
            """
Funksjonen returnerer *antall* kron. Andelen får du ved å dele på antall kast.
            """

            def solution(self):
                def andel_kron(antall: int):
                    kron = 0
                    for _ in range(antall):
                        if random.random() < 0.5:
                            kron = kron + 1
                    return kron

                return andel_kron

    class store_talls_lov(VerbatimStep):
        """
Sannsynligheten for å få seks på en terning er `1/6 ≈ 0.167`. Hvor nær kommer en simulering? Programmet under kaster terningen 10, 100, 1000 og 10 000 ganger og skriver ut andelen seksere. Frøet er satt, så du får samme tall hver gang.

__program_indented__
        """

        def program(self):
            import random

            random.seed(3)
            for antall in [10, 100, 1000, 10000]:
                seksere = 0
                for _ in range(antall):
                    if random.randint(1, 6) == 6:
                        seksere = seksere + 1
                print(antall, round(seksere / antall, 3))

    class sum_sju(Oving):
        """
Med få kast kan andelen bomme mye, men med mange kast kommer den nær sannsynligheten. Dette kalles *store talls lov*.

Nå skal du simulere to terninger. Skriv en funksjon `andel_sju(antall)` som kaster to terninger `antall` ganger og returnerer andelen kast der summen av øynene er `7`, rundet av til tre desimaler.

Kast hver terning med `random.randint(1, 6)`, den første terningen først.

Svaret bør ligge nær `6/36 ≈ 0.167`, fordi 6 av de 36 mulige utfallene gir sum 7.
        """

        fro = 77
        importer = "import random"
        requirements = "Funksjonen `andel_sju(antall)` skal kaste to terninger `antall` ganger med `random.randint(1, 6)` og *returnere* andelen kast med sum 7, rundet av til tre desimaler."

        hints = """
Lag en teller `sju = 0` før løkken.
Inni løkken kaster du to terninger: `terning1 = random.randint(1, 6)` og `terning2 = random.randint(1, 6)`.
Øk telleren hvis `terning1 + terning2 == 7`.
Etter løkken returnerer du `round(sju / antall, 3)`.
        """

        parsons_solution = True

        def solution(self):
            def andel_sju(antall: int):
                sju = 0
                for _ in range(antall):
                    terning1 = random.randint(1, 6)
                    terning2 = random.randint(1, 6)
                    if terning1 + terning2 == 7:
                        sju = sju + 1
                return round(sju / antall, 3)

            return andel_sju

        @classmethod
        def generate_inputs(cls):
            return {"antall": randint(1, 500)}

        tests = [(10, None), (100, None), (1000, None)]

        class en_terning_dobbel(MessageStep, ExerciseStep):
            """
Du kaster én terning og dobler den. Da kan summen aldri bli 7. Kast to terninger hver for seg.
            """

            def solution(self):
                def andel_sju(antall: int):
                    sju = 0
                    for _ in range(antall):
                        terning = random.randint(1, 6)
                        if terning * 2 == 7:
                            sju = sju + 1
                    return round(sju / antall, 3)

                return andel_sju

    final_text = """
Flott! Simulering er nyttig når sannsynligheten er vanskelig å regne ut for hånd. Du lar datamaskinen gjøre forsøket mange ganger og ser på andelen.

Prøv gjerne å endre programmet ditt så det finner andelen for sum 12. Hva forventer du?

På neste side bruker vi tilfeldige tall til å finne et tall som ikke har noe med sannsynlighet å gjøre: π.
    """


class MonteCarloPi(Page):
    title = "Et anslag for π"

    class tilfeldig_punkt(VerbatimStep):
        """
Tenk deg et kvadrat med sider `1`, og en kvartsirkel med radius `1` inni kvadratet, med sentrum i hjørnet `(0, 0)`.

Kvadratet har areal `1`, og kvartsirkelen har areal `π/4`. Hvis vi kaster mange tilfeldige punkter i kvadratet, vil derfor omtrent `π/4` av dem havne inni kvartsirkelen.

Et punkt `(x, y)` ligger inni sirkelen når avstanden til sentrum er høyst `1`, altså når `x² + y² <= 1`. Kjør programmet noen ganger:

__program_indented__
        """

        def program(self):
            import random

            x = random.random()
            y = random.random()
            print(x, y)
            print(x ** 2 + y ** 2 <= 1)

    class anslag_pi(Oving):
        """
Andelen punkter inni kvartsirkelen er omtrent `π/4`. Ganger vi andelen med `4`, får vi et anslag for π.

Skriv en funksjon `anslag_pi(antall)` som trekker `antall` tilfeldige punkter og returnerer `4` ganger andelen som havner inni kvartsirkelen, rundet av til tre desimaler.

Trekk `x` først og deretter `y`, begge med `random.random()`. Ikke kall `random.seed` selv.
        """

        fro = 314
        importer = "import random"
        requirements = "Funksjonen `anslag_pi(antall)` skal trekke `antall` punkter med `random.random()` (først `x`, så `y`) og *returnere* 4 ganger andelen med `x ** 2 + y ** 2 <= 1`, rundet av til tre desimaler."

        hints = """
Lag en teller `inne = 0` før løkken.
For hvert punkt trekker du `x = random.random()` og deretter `y = random.random()`.
Hvis `x ** 2 + y ** 2 <= 1`, øker du `inne` med 1.
Andelen inne er `inne / antall`.
Andelen er et anslag for `π/4`. Hva må du gjøre for å få et anslag for π?
        """

        parsons_solution = True

        def solution(self):
            def anslag_pi(antall: int):
                inne = 0
                for _ in range(antall):
                    x = random.random()
                    y = random.random()
                    if x ** 2 + y ** 2 <= 1:
                        inne = inne + 1
                return round(4 * inne / antall, 3)

            return anslag_pi

        @classmethod
        def generate_inputs(cls):
            return {"antall": randint(1, 2000)}

        tests = [(10, None), (100, None), (1000, None)]

        class glemt_fire(MessageStep, ExerciseStep):
            """
Andelen er et anslag for `π/4`. Gang med `4` for å få et anslag for π.
            """

            def solution(self):
                def anslag_pi(antall: int):
                    inne = 0
                    for _ in range(antall):
                        x = random.random()
                        y = random.random()
                        if x ** 2 + y ** 2 <= 1:
                            inne = inne + 1
                    return round(inne / antall, 3)

                return anslag_pi

    class konvergens(VerbatimStep):
        """
Hvor mange punkter trengs for et godt anslag? Kjør programmet og sammenlign med `math.pi = 3.14159...`:

__program_indented__
        """

        def program(self):
            import random

            random.seed(7)
            for antall in [100, 1000, 10000, 100000]:
                inne = 0
                for _ in range(antall):
                    x = random.random()
                    y = random.random()
                    if x ** 2 + y ** 2 <= 1:
                        inne = inne + 1
                print(antall, round(4 * inne / antall, 4))

    final_text = """
Anslaget blir bedre med flere punkter, men sakte. For å få én desimal til riktig må du omtrent gange antallet punkter med 100.

Metoden kalles *Monte Carlo-metoden*, etter kasinoet i Monaco. Den brukes i fysikk, økonomi og værvarsling, der det finnes for mange muligheter til å regne ut alt nøyaktig.

På den siste siden lager vi modeller for vekst.
    """


class Vekstmodeller(Page):
    title = "Vekstmodeller"

    class renteeksempel(VerbatimStep):
        """
Når du setter penger i banken, får du rente hvert år. Med 5 % rente blir beløpet ganget med *vekstfaktoren* `1.05` hvert år. Hva skriver programmet ut?

__program_indented__
        """

        predicted_output_choices = [
            "1 1050.0\n2 1102.5\n3 1157.62",
            "1 1050.0\n2 1100.0\n3 1150.0",
            "1 1050.0\n2 1102.5",
            "1 1005.0\n2 1010.03\n3 1015.08",
        ]

        def program(self):
            belop = 1000
            for aar in range(1, 4):
                belop = belop * 1.05
                print(aar, round(belop, 2))

    class rentetabell(Oving):
        """
Etter tre år er beløpet `1157.62` kroner. Det er mer enn `1150`, fordi du også får rente på rentene. Det kalles *renters rente*.

Skriv et program som skriver ut år og saldo for hvert år fra `1` til og med `aar`, når du setter inn `belop` kroner med `rente` prosent rente. Gang med vekstfaktoren `1 + rente / 100` én gang for hvert år, og rund av saldoen til to desimaler i utskriften. For eksempel skal

    __copyable__
    belop = 1000
    rente = 5
    aar = 3

gi:

    1 1050.0
    2 1102.5
    3 1157.62

Programmet skal starte med `belop`, `rente` og `aar`.
        """

        hints = """
Regn ut vekstfaktoren `faktor = 1 + rente / 100` før løkken.
Bruk `for i in range(1, aar + 1):` slik at årene starter på 1.
Inni løkken ganger du `belop` med `faktor`.
Skriv ut årstallet og `round(belop, 2)` på samme linje.
        """

        parsons_solution = True

        def solution(self, belop: int, rente: int, aar: int):
            faktor = 1 + rente / 100
            for i in range(1, aar + 1):
                belop = belop * faktor
                print(i, round(belop, 2))

        @classmethod
        def generate_inputs(cls):
            return {"belop": randint(1, 100) * 100, "rente": randint(1, 10), "aar": randint(1, 8)}

        tests = [
            ((1000, 5, 3), "1 1050.0\n2 1102.5\n3 1157.62"),
            ((2000, 3, 2), "1 2060.0\n2 2121.8"),
            ((500, 10, 1), "1 550.0"),
        ]

        class rente_som_faktor(MessageStep, ExerciseStep):
            """
Renten er i prosent. Vekstfaktoren for 5 % er `1.05`, ikke `5`. Bruk `1 + rente / 100`.
            """

            def solution(self, belop: int, rente: int, aar: int):
                for i in range(1, aar + 1):
                    belop = belop * rente
                    print(i, round(belop, 2))

        class bare_renten(MessageStep, ExerciseStep):
            """
Du ganger med `rente / 100`, som bare gir selve renten. Vekstfaktoren er `1 + rente / 100`, slik at det gamle beløpet også blir med.
            """

            def solution(self, belop: int, rente: int, aar: int):
                for i in range(1, aar + 1):
                    belop = belop * (rente / 100)
                    print(i, round(belop, 2))

    class doblingstid(Oving):
        """
Hvor mange år tar det før pengene er doblet? Her vet du ikke antall år på forhånd, så bruk en `while`-løkke.

Skriv et program som starter med `1000` kroner og finner hvor mange hele år det tar før beløpet er *minst* `2000` kroner med `rente` prosent rente. Skriv ut antall år. For eksempel skal

    __copyable__
    rente = 5

gi:

    15

Programmet skal starte med `rente`.
        """

        hints = """
Sett `belop = 1000` og en teller `aar = 0` før løkken.
Løkken skal gå så lenge `belop < 2000`.
Inni løkken ganger du `belop` med `1 + rente / 100`.
I samme runde øker du `aar` med 1.
Etter løkken skriver du ut `aar`.
        """

        parsons_solution = True

        def solution(self, rente: int):
            belop = 1000
            aar = 0
            while belop < 2000:
                belop = belop * (1 + rente / 100)
                aar = aar + 1
            print(aar)

        @classmethod
        def generate_inputs(cls):
            return {"rente": randint(1, 15)}

        tests = {
            5: "15",
            2: "36",
            7: "11",
            10: "8",
        }

    class smittemodell(VerbatimStep):
        """
En tommelfingerregel sier at doblingstiden er omtrent `72 / rente` år. Sjekk med `rente = 5`!

Penger kan vokse i det uendelige, men en sykdom på en skole kan ikke smitte flere elever enn det finnes. Da passer en *logistisk modell* bedre:

    ny = smittet + r · smittet · (1 - smittet / elever)

Når få er smittet, er parentesen nær `1`, og veksten er nesten eksponentiell. Når nesten alle er smittet, går parentesen mot `0`, og veksten stopper.

Hva blir antallet etter én dag, med én smittet, `r = 0.5` og 500 elever?

__program_indented__
        """

        predicted_output_choices = ["1.499", "1.5", "1.0", "0.5"]

        def program(self):
            elever = 500
            smittet = 1
            smittet = smittet + 0.5 * smittet * (1 - smittet / elever)
            print(smittet)

    class logistisk_vekst(Oving):
        """
Skriv et program som bruker modellen med `r = 0.5`, starter med `1` smittet og regner ut ett nytt antall per dag i `dager` dager. Skriv til slutt ut antallet smittede, rundet av til et heltall med `round`. For eksempel skal

    __copyable__
    elever = 500
    dager = 10

gi:

    54

Programmet skal starte med `elever` og `dager`.
        """

        hints = """
Sett `smittet = 1` før løkken.
Bruk `for _ in range(dager):`.
Inni løkken regner du ut `smittet = smittet + 0.5 * smittet * (1 - smittet / elever)`.
Etter løkken skriver du ut `round(smittet)`.
        """

        parsons_solution = True

        def solution(self, elever: int, dager: int):
            smittet = 1
            for _ in range(dager):
                smittet = smittet + 0.5 * smittet * (1 - smittet / elever)
            print(round(smittet))

        @classmethod
        def generate_inputs(cls):
            return {"elever": randint(5, 100) * 10, "dager": randint(0, 40)}

        tests = [
            ((500, 10), "54"),
            ((500, 20), "478"),
            ((500, 30), "500"),
            ((100, 5), "7"),
        ]

        class eksponentiell(MessageStep, ExerciseStep):
            """
Du har glemt faktoren `(1 - smittet / elever)`. Uten den vokser antallet smittede forbi antall elever på skolen.
            """

            def solution(self, elever: int, dager: int):
                smittet = 1
                for _ in range(dager):
                    smittet = smittet + 0.5 * smittet
                print(round(smittet))

    final_text = """
Gratulerer! Du har fullført kapittel 19. Nå kan du

- regne ut gjennomsnitt, median, typetall og standardavvik selv, og med `statistics`,
- simulere myntkast og terningkast og se store talls lov i praksis,
- anslå π med Monte Carlo-metoden,
- lage modeller for eksponentiell og logistisk vekst.

Prøv å skrive ut antallet smittede for hver dag i den logistiske modellen. Da ser du den typiske S-formen: sakte start, rask vekst og så en flat topp.
    """
