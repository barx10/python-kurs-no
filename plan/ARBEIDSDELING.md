# Arbeidsdeling for viderekommende del: Claude og Gemini

Kurset får kapittel 13 til 20 for viderekommende. Innholdet skrives på norsk fra start, så det skal ikke oversettes. Se [viderekommende.md](viderekommende.md) for hele planen og innholdet i hvert kapittel.

Claude eier kursmotoren og kapittelfilene. Gemini skriver det faglige innholdet som manus, som Claude gjør om til kode.

## Claude

* Alle filer utenom `plan/manus/`, `plan/laerer/` og `plan/gjennomgang/`.
* Kapittel 13 skrives helt av Claude og er eksempelet de andre kapitlene skal ligne på.
* Gjør manus om til filer i `core/chapters/`, kjører testene og prøver kapitlet i nettleseren.
* Tilbakemelding på manus legges i `plan/tilbakemelding/`, med én fil per kapittel.

## Gemini

### Oppgaver

1. **Manus** for kapittel 14 til 20, én fil per kapittel: `plan/manus/c14_moduler.md` og så videre. Følg [manus/MAL.md](manus/MAL.md) nøyaktig.
2. **Lærerveiledning** for kapittel 13 til 20: `plan/laerer/c13.md` og så videre.
3. **Gjennomgang** av ferdige kapitler: `plan/gjennomgang/c13.md` og så videre.

Rekkefølgen står i tabellen «Samlebånd» i planen. Start med manus for kapittel 14.

### Regler

1. **Rediger bare filer i `plan/manus/`, `plan/laerer/` og `plan/gjennomgang/`.** Ikke rør noe annet i repoet.
2. Jobb på grenen `gemini/viderekommende`, laget fra `main`. Commit etter hver ferdige fil. Hvis du ikke har skrivetilgang, lever manus som ett Markdown-dokument per kapittel til brukeren, som sender det videre til Claude.
3. Skriv godt, korrekt bokmål. Følg begrepene i `oversettelse/ORDLISTE.md`, slik at de nye kapitlene bruker samme ord som kapittel 1 til 12.
4. Ikke bruk tankestreker (– eller —). Bruk komma, punktum eller kolon.
5. Variabel- og funksjonsnavn i koden skal være norske, uten æ, ø og å: `poeng`, `terning`, `snitt`, `finn_storste`.
6. Bruk bare standardbiblioteket (`math`, `random`, `statistics`). Ikke `numpy`, `matplotlib` eller andre pakker.
7. Bruk bare det eleven har lært i tidligere kapitler og tidligere i samme kapittel. Se tabellen «Hva nybegynnerdelen ikke dekker» i planen.
8. **Kjør hver løsning og hver test med `python` før du leverer.** En løsning som ikke gir nøyaktig den forventede utskriften, er en feil.
9. Oppgaver med `random` oppgir et frø og sier i teksten hvilken funksjon eleven skal bruke. Se malen.
10. Oppgaver med desimaltall skal be om `round(x, ...)` eller oppgi en toleranse.
11. Hint kommer i rekkefølge fra et lite puff til nesten fasit, 5 til 10 per øving. Det siste hintet skal ikke være selve løsningen.
12. Ett nytt begrep per steg. Hvis et steg introduserer to ting, del det i to.

### Lærerveiledning

Hver fil har disse overskriftene:

* **Mål:** hva eleven kan etter kapitlet.
* **Kompetansemål:** konkrete mål fra LK20 som kapitlet støtter, med fag og trinn.
* **Tidsbruk:** anslag i skoletimer.
* **Vanlige feil:** hva elevene typisk misforstår, og hvordan læreren kan hjelpe.
* **Uten maskin:** én eller to oppgaver til tavle eller papir.
* **Utvidelser:** oppgaver for elever som blir raskt ferdige.

### Gjennomgang

Les kapitlet i `core/chapters/` og transkriptet i `tests/golden_files/no/test_transcript.json`. Skriv en punktliste der hvert punkt har sidetittel, stegnavn, hva som er problemet og et konkret forslag. Se etter:

* uklar eller tung tekst
* for store sprang mellom to steg
* hint som avslører for mye for tidlig
* feilmeldinger som ikke forklarer hva eleven bør gjøre
* begreper som brukes før de er forklart

## Levering og samling

Tilbakemeldinger fra Claude ligger i `plan/tilbakemelding/`. Les dem før du skriver neste manus.

1. Gemini committer manus på `gemini/viderekommende`.
2. Claude merger, leser manus og skriver tilbakemelding i `plan/tilbakemelding/` hvis noe må endres.
3. Når manus er godkjent, lager Claude kapittelfilen og kjører testene.
4. Gemini skriver gjennomgang og lærerveiledning for det ferdige kapitlet.
