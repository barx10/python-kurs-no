"""Sjekker og setter sammen oversettelsene i oversettelse/filer/ til norsk .po og .mo.

Kjør:
  python translations/sjekk_oversettelse.py            # sjekker alle filer
  python translations/sjekk_oversettelse.py c06_lists  # sjekker én fil
  python translations/sjekk_oversettelse.py --bygg     # sjekker og bygger translations/locales/no/

Sjekker for hver oppføring (msgid er alltid uendret):
  * spesialmarkører (__code0__, __copyable__ osv.) er identiske og i samme rekkefølge
  * tekst i `backticks` er identisk med originalen
  * plassholdere som {0} og %s er identiske
  * antall kodeblokker (```) er likt
  * linjeskift: har originalen flere avsnitt, må oversettelsen ha like mange
Oppføringer der msgstr er lik originalen regnes som ikke oversatt og telles opp.
"""
import re
import sys
from pathlib import Path

import polib

root = Path(__file__).parent.parent
filer = root / "oversettelse" / "filer"
english = {e.msgid: e.msgstr for e in polib.pofile(str(root / "translations" / "english.po"))}


def mal(regex, s):
    return re.findall(regex, s)


def sjekk_oppforing(msgid, ny):
    gammel = english[msgid]
    feil = []
    if mal(r"__\w+__", gammel) != mal(r"__\w+__", ny):
        feil.append("spesialmarkører (__...__) er endret")
    if mal(r"`[^`\n]+`", gammel) != mal(r"`[^`\n]+`", ny):
        feil.append("tekst i `backticks` er endret")
    if mal(r"\{[^{}]*\}|%[sd]", gammel) != mal(r"\{[^{}]*\}|%[sd]", ny):
        feil.append("plassholdere ({0}, %s) er endret")
    if gammel.count("```") != ny.count("```"):
        feil.append("antall kodeblokker (```) er endret")
    if gammel.count("\n\n") != ny.count("\n\n"):
        feil.append("antall avsnitt (tomme linjer) er endret")
    if "—" in ny or "–" in ny:
        feil.append("tankestrek funnet (bruk komma, punktum eller kolon)")
    return feil


def sjekk_fil(path):
    po = polib.pofile(str(path))
    antall = ikke_oversatt = 0
    problemer = []
    for e in po:
        if e.msgid not in english:
            problemer.append((e.msgid, ["msgid finnes ikke i english.po"]))
            continue
        antall += 1
        if e.msgstr == english[e.msgid]:
            ikke_oversatt += 1
            continue
        feil = sjekk_oppforing(e.msgid, e.msgstr)
        if feil:
            problemer.append((e.msgid, feil))
    return po, antall, ikke_oversatt, problemer


def main():
    args = sys.argv[1:]
    bygg = "--bygg" in args
    navn = [a for a in args if not a.startswith("--")]
    filer_ = [filer / f"{n}.po" for n in navn] if navn else sorted(filer.glob("*.po"))
    alle = {}
    totalt_feil = 0
    for p in filer_:
        po, antall, ikke, problemer = sjekk_fil(p)
        print(f"{p.stem}: {antall - ikke}/{antall} oversatt, {len(problemer)} med feil")
        for msgid, feil in problemer:
            print(f"  {msgid}\n    " + "; ".join(feil))
        totalt_feil += len(problemer)
        for e in po:
            if e.msgid in english and e.msgstr != english[e.msgid]:
                alle[e.msgid] = e.msgstr
    if bygg:
        if totalt_feil:
            sys.exit("Retter feilene over først.")
        ut = polib.POFile(wrapwidth=0)
        ut.metadata = {
            "Language": "nb",
            "MIME-Version": "1.0",
            "Content-Type": "text/plain; charset=utf-8",
            "Content-Transfer-Encoding": "8bit",
        }
        for msgid, msgstr in alle.items():
            ut.append(polib.POEntry(msgid=msgid, msgstr=msgstr))
        mappe = root / "translations" / "locales" / "no" / "LC_MESSAGES"
        mappe.mkdir(parents=True, exist_ok=True)
        ut.save(str(mappe / "futurecoder.po"))
        ut.save_as_mofile(str(mappe / "futurecoder.mo"))
        print(f"Bygget {len(alle)} oppføringer til {mappe}")
    elif totalt_feil:
        sys.exit(1)


main()
