<p align="center">
  <img src="homepage/static/img/logo.svg" width="120" height="120" alt="Logo for Python-kurset">
</p>

<h1 align="center">Python-kurset</h1>

Et gratis og interaktivt Python-kurs på bokmål for elever i ungdomsskolen og videregående. Kurset kjører helt i nettleseren: eleven skriver ekte kode fra første minutt, får hint underveis og lagrer fremgangen lokalt uten innlogging.

## Innhold

Kurset har 20 kapitler på to nivåer:

* **Nybegynner (kapittel 1 til 12):** fra de første linjene i skallet til et eget tre på rad-spill og arbeid med ordbøker.
* **Viderekommende (kapittel 13 til 20):** while-løkker, moduler og tilfeldige tall, inndata, feilhåndtering, flere datastrukturer, matematikk og statistikk med Python, klasser og et avsluttende quizprosjekt.

Kapittel 18 og 19 er laget for programmering i matematikk 1T, R1 og S1 og i naturfag. Se siden *For lærere* for en oversikt over kapitler etter fag.

Hvert steg sjekkes automatisk, og eleven kan få hint, avdekke løsningen bit for bit eller løse oppgaven som et Parsons-problem.

Eleven kan feilsøke med feilmeldinger tilpasset nybegynnere og med de visuelle verktøyene [snoop](https://github.com/alexmojaki/snoop), [birdseye](https://github.com/alexmojaki/birdseye) og [Python Tutor](https://pythontutor.com/).

## Personvern

Kurset har ingen innlogging, ingen sporing og ingen analyseverktøy. Koden kjøres i nettleseren med [Pyodide](https://pyodide.org/), og fremgangen lagres i nettleserens lokale lagring.

## Mappestruktur

| Mappe | Innhold |
| --- | --- |
| `core/` | Kursinnholdet (kapitler og steg) og logikken som sjekker elevens kode |
| `frontend/` | React-appen som serveres under `/course/` |
| `homepage/` | Forsiden og sidene *For lærere*, *Om* og *Personvern*, og lærerveiledningene under `for-laerere/kapittel-NN/` |
| `translations/` | Den norske oversettelsen (`locales/no`) |
| `scripts/` | Skript for å generere filer og bygge hele nettstedet |
| `tests/` | Tester som går gjennom alle stegene i kurset |

## Kjøre lokalt

Du trenger Python 3.12.1, [Poetry](https://python-poetry.org/docs/#installation) og Node 22.17.0 eller nyere.

1. Installer Python-avhengighetene: `poetry install`
2. Generer statiske filer og kjør stegtestene: `./scripts/generate.sh`. Gjenta dette når du endrer Python-filer eller oversettelsen.
3. Gå til `frontend`, kjør `npm ci` og deretter `npm run build`.
4. Kopier `service-worker.js` fra `frontend/course` til `frontend/public`. Den trengs for `input()` og `time.sleep` i kurset.
5. Start utviklingsserveren med `npm start` og åpne http://localhost:3000/course/

## Publisering

Nettstedet publiseres på Vercel. Oppsettet står i `vercel.json`: Vercel installerer verktøyene med `scripts/vercel-install.sh` og bygger med `scripts/vercel-build.sh`. Du trenger ikke å bygge selv for å publisere.

For å bygge hele nettstedet lokalt, kjør:

```bash
./scripts/build.sh
```

Resultatet havner i `dist/`: forsiden ligger i roten og kurset under `/course/`. Kurset er bare på norsk, så du trenger ikke å oppgi språk.

## Lærerveiledninger

Veiledningene skrives i `plan/laerer/c13.md` til `c20.md`. Etter en endring lager du nettsidene på nytt og sjekker dem inn:

```bash
uv run --no-project --with markdown-it-py python scripts/lag_veiledninger.py
```

Sidene havner i `homepage/for-laerere/kapittel-13/` til `kapittel-20/`. Topp og bunn hentes fra `homepage/for-laerere/index.html`, så kjør skriptet også når den siden endres.

## Teste i nettleseren

`scripts/nettlesertest/` går gjennom alle steg i kapittel 13 til 20 i nettleseren. Se [README-filen](scripts/nettlesertest/README.md) der.

## Lisens og opphav

Kurset bygger på det åpne prosjektet [futurecoder](https://github.com/alexmojaki/futurecoder), laget av Alex Hall og utgitt under MIT-lisensen. Norsk oversettelse og tilpasning er gjort i dette repoet. Se [LICENSE.txt](LICENSE.txt).
