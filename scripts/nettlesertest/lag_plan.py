"""Lager en plan for nettlesertesten: alle steg i kapittel 13 til 20 med program, inndata og svaralternativer."""
import json, os, sys
sys.path.insert(0, os.getcwd())
from core import translation as t
t.set_language("no")
from core.text import load_chapters, pages, get_predictions
import core.utils
chapters = list(load_chapters())
out = []
for page in pages.values():
    mod = type(page).__module__ if not isinstance(page, type) else page.__module__
    import re
    m = re.search(r'c(\d\d)_', mod)
    if not m or int(m.group(1)) < 13:
        continue
    steps = []
    for name in page.step_names[:-1]:
        st = page.get_step(name)
        prog = st.program
        src = (st.expected_code_source or "editor") if "\n" in prog else "shell"
        pred = get_predictions(st)
        stdin = st.stdin_input
        if isinstance(stdin, str):
            stdin = [stdin] if stdin else []
        steps.append(dict(name=name, program=prog, source=src, stdin=list(stdin),
            choices=pred.get("choices"), answer=pred.get("answer"),
            hints=len(st.hints) if st.hints else 0,
            parsons=bool(st.parsons_solution), solution=bool(st.get_solution)))
    out.append(dict(chapter=int(m.group(1)), slug=page.slug, title=page.title, steps=steps))
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[1])), exist_ok=True)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(out), "sider", sum(len(p["steps"]) for p in out), "steg")
