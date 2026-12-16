"""Lager nettsider av lærerveiledningene i plan/laerer/.

Kjør fra rotmappen etter at en veiledning er endret:

    uv run --no-project --with markdown-it-py python scripts/lag_veiledninger.py

Sidene havner i homepage/for-laerere/kapittel-NN/index.html og skal sjekkes inn.
Toppen og bunnen av sidene hentes fra homepage/for-laerere/index.html.
"""
import html
import re
from pathlib import Path

from markdown_it import MarkdownIt

ROT = Path(__file__).resolve().parent.parent
KILDE = ROT / "plan" / "laerer"
LAERERSIDE = ROT / "homepage" / "for-laerere" / "index.html"
MAL_START = '<main id="innhold-hoved">'
MAL_SLUTT = "</main>"


def les_mal():
    tekst = LAERERSIDE.read_text(encoding="utf-8")
    topp, resten = tekst.split(MAL_START, 1)
    bunn = resten.split(MAL_SLUTT, 1)[1]
    return topp, bunn


def sett_meta(topp, tittel, beskrivelse):
    tittel = html.escape(tittel, quote=True)
    beskrivelse = html.escape(beskrivelse, quote=True)
    topp = re.sub(r"<title>.*?</title>", f"<title>{tittel}: Python-kurset</title>", topp)
    for navn in ['name="description"', 'property="og:description"']:
        topp = re.sub(rf'<meta {navn} content="[^"]*">', f'<meta {navn} content="{beskrivelse}">', topp)
    topp = re.sub(r'<meta property="og:title" content="[^"]*">',
                  f'<meta property="og:title" content="{tittel}: Python-kurset">', topp)
    topp = topp.replace("<head>", "<head>\n  <!-- Laget av scripts/lag_veiledninger.py. Rediger plan/laerer/ i stedet. -->", 1)
    return topp


def til_html(md, tekst):
    kropp = md.render(tekst)
    kropp = kropp.replace("<table>", '<div class="table-wrap"><table class="veiledning-tabell">')
    kropp = kropp.replace("</table>", "</table></div>")
    return kropp


def main():
    md = MarkdownIt("commonmark").enable("table")
    topp, bunn = les_mal()
    filer = sorted(KILDE.glob("c[0-9][0-9].md"))
    kapitler = []
    for fil in filer:
        tekst = fil.read_text(encoding="utf-8")
        forste, resten = tekst.split("\n", 1)
        m = re.match(r"# Kapittel (\d+): (.+)", forste)
        nummer, navn = int(m.group(1)), m.group(2).strip()
        kort = re.search(r"## Kort om kapitlet\n\n(.+?)\n", resten).group(1)
        forste_side = re.search(r"\(/course/#(\w+)\)", resten).group(1)
        kapitler.append((nummer, navn, kort, forste_side, resten))

    for i, (nummer, navn, kort, forste_side, resten) in enumerate(kapitler):
        tittel = f"Lærerveiledning for kapittel {nummer}"
        beskrivelse = f"Lærerveiledning for kapittel {nummer}, {navn}, i Python-kurset: mål, kompetansemål, tidsbruk, vanlige feil og oppgaver."
        lenker = []
        if i > 0:
            n, t = kapitler[i - 1][:2]
            lenker.append(f'<a class="veiledning-forrige" href="/for-laerere/kapittel-{n}/">Forrige: kapittel {n}, {html.escape(t)}</a>')
        if i < len(kapitler) - 1:
            n, t = kapitler[i + 1][:2]
            lenker.append(f'<a class="veiledning-neste" href="/for-laerere/kapittel-{n}/">Neste: kapittel {n}, {html.escape(t)}</a>')

        side = f"""{sett_meta(topp, tittel, beskrivelse)}{MAL_START}
    <section class="page-hero">
      <div class="container">
        <p class="kicker"><a href="/for-laerere/#veiledninger">Lærerveiledning</a></p>
        <h1 class="page-title">Kapittel {nummer}: {html.escape(navn)}</h1>
        <p class="page-lead">
          Veiledning for læreren. <a href="/course/#{forste_side}">Åpne kapitlet i kurset</a>.
        </p>
      </div>
    </section>

    <section class="prose-section">
      <div class="container">
        <article class="prose veiledning">
{til_html(md, resten)}
          <nav class="veiledning-nav" aria-label="Andre veiledninger">
            {chr(10).join("            " * (j > 0) + l for j, l in enumerate(lenker))}
          </nav>
        </article>
      </div>
    </section>
  {MAL_SLUTT}{bunn}"""
        ut = LAERERSIDE.parent / f"kapittel-{nummer}" / "index.html"
        ut.parent.mkdir(exist_ok=True)
        ut.write_text(side, encoding="utf-8")
        print(ut.relative_to(ROT))


if __name__ == "__main__":
    main()
