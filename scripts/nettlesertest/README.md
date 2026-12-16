# Nettlesertest for kapittel 13 til 20

Testen åpner kurset i Chromium med Playwright og går gjennom hvert steg slik en elev ville gjort. For hvert steg skriver den løsningen i editoren, trykker «Kjør», skriver inn inndata i skallet og svarer på «Hva tror du resultatet blir?». Testen sjekker at kurset går videre til neste steg.

Med `HELP=1` åpner testen også «Hint og løsning» på hver øving. Den viser alle hint, ber om løsningen, sjekker Parsons-oppgaven og avdekker én bit av løsningen.

## Slik kjører du testen

1. Bygg nettstedet: `FUTURECODER_LANGUAGE=no ./scripts/build.sh`
2. Start en webserver i `dist`: `cd dist && python3 -m http.server 8765`
3. Lag planen fra roten av repoet: `poetry run python scripts/nettlesertest/lag_plan.py nettlesertest-resultat/plan.json`
4. Kjør testen: `HELP=1 node scripts/nettlesertest/kjor.js`

Du kan begrense testen til ett kapittel eller én side: `node scripts/nettlesertest/kjor.js 18` eller `node scripts/nettlesertest/kjor.js Halveringsmetoden`.

Resultatet havner i `nettlesertest-resultat/results.json`, sammen med et skjermbilde av hver side og av steg som feilet. `TRACE=1` skriver ut tilstanden underveis.
