"""Deler translations/english.po i én fil per kapittel i oversettelse/.

Kjør: python translations/split_for_translation.py
Filene får engelsk tekst i msgstr. Oversetter erstatter msgstr med norsk (bokmål).
Oppføringer som er kode og ikke skal oversettes, tas ikke med.
"""
import re
from pathlib import Path

import polib

root = Path(__file__).parent.parent
out = root / "oversettelse" / "filer"
out.mkdir(parents=True, exist_ok=True)

# Side (klasse) -> kapittelfil
page_to_chapter = {}
for f in sorted((root / "core" / "chapters").glob("c[0-9][0-9]_*.py")):
    for name in re.findall(r"^class (\w+)\(Page\)", f.read_text(), flags=re.M):
        page_to_chapter[name] = f.stem.replace(" ", "_")


def skip(msgid):
    return (
        msgid.startswith("code_bits.")
        or "output_prediction_choices" in msgid
        or msgid.endswith(".program")
    )


po = polib.pofile(str(root / "translations" / "english.po"))
groups = {}
for e in po:
    if skip(e.msgid):
        continue
    if e.msgid.startswith("pages."):
        key = page_to_chapter[e.msgid.split(".")[1]]
    else:
        key = "c00_grensesnitt"
    groups.setdefault(key, []).append(e)

for key, entries in sorted(groups.items()):
    path = out / f"{key}.po"
    # Eksisterende oversettelser beholdes. Nye oppføringer legges til, og
    # oppføringer som ikke lenger finnes i english.po fjernes.
    eksisterende = {}
    if path.exists():
        eksisterende = {e.msgid: e for e in polib.pofile(str(path))}
    f = polib.POFile(wrapwidth=0)
    f.metadata = po.metadata
    for e in entries:
        f.append(eksisterende.get(e.msgid, e))
    f.save(str(path))
    words = sum(len(re.findall(r"[A-Za-z]{2,}", e.msgstr)) for e in entries)
    print(f"{key}: {len(entries)} oppføringer, ca. {words} ord")
