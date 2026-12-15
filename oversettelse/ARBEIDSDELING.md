# Arbeidsdeling: Claude og Gemini

Repoet er en norsk, forenklet versjon av futurecoder (MIT). Målet er et Python-kurs på bokmål der fremgang lagres i nettleseren.

Vi jobber i helt adskilte filer, så ingen overlapper.

## Claude

**Kode og design (alle filer utenom `oversettelse/filer/`):**
1. Fjerne andre språk, Firebase, innlogging, Sentry og analyse.
2. Lagring i nettleseren, med knappene «Lagre fremgang» og «Last inn fremgang» og påminnelse om å lagre.
3. Kodeendringer for at norsk fungerer (manglende oversettelser faller tilbake til engelsk, kapitler uten oversettelse skjules).
4. Design, bygg, testing og publisering.
5. Sette sammen og sjekke oversettelsen (`translations/sjekk_oversettelse.py`).

**Oversettelse (disse filene i `oversettelse/filer/`):**
`c00_grensesnitt.po`, `c01_the_shell.po`, `c02_string_basics.po`, `c03_variables.po`, `c04_for_loops.po`, `c05_if_statements.po`, `c07_a_bit_more_about_strings.po` (ca. 8 600 ord).

## Gemini

**Kun oversettelse, disse filene i `oversettelse/filer/`:**
`c06_lists.po`, `c08_nested_loops.po`, `c09_functions.po` (ca. 11 500 ord).

Kapittel 10, 11 og 12 (`c10_boolean_operators.po`, `c11_tic_tac_toe_project.po`, `c12_dictionaries.po`) tas senere, etter avtale.

### Regler for Gemini

1. **Rediger bare de tre filene over.** Ikke rør noe annet i repoet.
2. Jobb på grenen `gemini/oversettelse`, ikke på `main`. Commit ofte, gjerne etter hver fil.
3. Hver oppføring har en `msgid` (en nøkkel, **skal ikke endres**) og en `msgstr` som i dag er engelsk. **Erstatt bare `msgstr` med norsk (bokmål).** Kommentarlinjene som starter med `#.` er til hjelp og skal ikke endres.
4. Følg `oversettelse/ORDLISTE.md` for begreper og stil.
5. Disse tingene skal stå **helt uendret**:
   * alt inne i `backticks`, for eksempel `` `print(name)` ``
   * kodeblokker (``` ... ```)
   * spesialmarkører som `__code0__`, `__copyable__`, `__program__`
   * plassholdere som `{0}` og `%s`
   * lenker og tall
6. Behold samme oppbygning: like mange avsnitt (tomme linjer), punktlister og kodeblokker som originalen.
7. Hint er korte og kommer i rekkefølge fra et lite puff til nesten fasit. Behold den gradvise oppbyggingen.
8. Hvis en setning bare gir mening på engelsk (ordspill, bokstavrim), skriv en tilsvarende norsk setning som forklarer samme poeng, og ikke oversett ordrett.
9. Kjør sjekken etter hver fil og rett alle feil før du committer:
   ```bash
   pip install polib
   python translations/sjekk_oversettelse.py c06_lists
   ```
   Sjekken viser antall oversatte oppføringer og alle brudd på reglene over. En oppføring der `msgstr` fortsatt er lik originalen regnes som ikke oversatt.
10. Ikke bruk tankestreker (– eller —). Bruk komma, punktum eller kolon.

### Anbefalt arbeidsmåte for Gemini

Oversett i bolker på 20 til 40 oppføringer, i den rekkefølgen de står i filen. Hold fast på ordlisten fra første til siste oppføring, slik at samme begrep oversettes likt i hele kapitlet.

## Samling

Når en fil er ferdig, merger Claude grenen, kjører `python translations/sjekk_oversettelse.py --bygg` og tester kapitlet i nettleseren. Feil rapporteres tilbake som konkrete `msgid`-er som må rettes.
