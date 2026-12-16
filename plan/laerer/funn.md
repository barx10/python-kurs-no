# Funn i kapitlene

- **Kapittel 14, side `TilfeldigeTallMedRandom`, steg `kast_til_sekser`:** Hint 6 sier at løkken er ferdig fordi `terning` ble `6`. Det passer bare med den første fremgangsmåten i hint 3, ikke med alternativet `while True` og `break`. Hintet bør dekke begge ved å si at `antall` skal returneres etter at løkken er avsluttet.
- **Kapittel 19, side: hele kapitlet, steg: filens toppnivå:** `core/chapters/c19_statistikk_og_simulering.py` mangler `TITTEL = "Statistikk og simulering"` og `NIVAA = "Viderekommende"`, i motsetning til de andre nye kapittelfilene. Deklarasjonene bør legges til slik at kapitteltittel og nivå blir registrert likt med resten av den viderekommende delen.

## Status

Begge funnene er rettet: hint 6 i `kast_til_sekser` dekker nå begge fremgangsmåtene, og kapittel 19 har fått `TITTEL` og `NIVAA`. Uten dem viste innholdsfortegnelsen kapitlet som «Statistikk Og Simulering» på nybegynnernivå.
