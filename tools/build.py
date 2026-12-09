"""Збирає сайт Гуртка в папку _site.

Що робить:
- копіює index.html, lektsii/, teksty/ як є;
- кожен файл tomy/*.md перетворює на окрему сторінку tomy/<назва>/index.html;
- вставляє список томів у index.html на місце <!--TOMY-->.

Запуск: python tools/build.py   (потрібен пакет markdown: pip install markdown)
"""
import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
COPY = ["index.html", "404.html", "favicon.svg", "lektsii", "teksty", ".nojekyll"]


def front_matter(text):
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        text = text[m.end():]
    return meta, text


PAGE = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Гурток нормопсихолінгвістики</title>
<meta name="description" content="{desc}">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=PT+Serif:ital,wght@0,400;0,700;1,400&display=swap">
<style>
:root{{color-scheme:dark;--bg:#0a0e17;--panel:#111827;--sunk:#0d1320;--ink:#e9eef5;--mut:#9aa6b8;--line:#243047;--flu:#c8f03c;--fun:#f0703f;--f-d:"Manrope",system-ui,sans-serif;--f-b:"PT Serif",Georgia,serif}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:19px/1.72 var(--f-b)}}
a{{color:var(--flu)}}
:focus-visible{{outline:2px solid var(--flu);outline-offset:3px;border-radius:6px}}
.app{{display:grid;grid-template-columns:270px minmax(0,1fr);min-height:100vh}}
aside{{position:sticky;top:0;height:100vh;overflow:auto;padding:24px 18px;background:var(--sunk);border-right:1px solid var(--line);font:600 14px/1.4 var(--f-d)}}
aside .home{{color:var(--ink);text-decoration:none;font-weight:800;display:block;margin-bottom:18px}}
aside .toc ul{{list-style:none;margin:0;padding:0}}
aside .toc ul ul{{padding-left:12px}}
aside .toc a{{display:block;padding:6px 8px;border-radius:8px;color:var(--mut);text-decoration:none}}
aside .toc a:hover{{background:#ffffff0d;color:var(--ink)}}
main{{padding:48px clamp(18px,5vw,56px) 80px}}
article{{max-width:68ch;margin:0 auto}}
.kicker{{font:800 13px var(--f-d);letter-spacing:.14em;text-transform:uppercase;color:var(--fun)}}
h1{{font:800 clamp(32px,5vw,52px)/1.06 var(--f-d);letter-spacing:-.02em;margin:8px 0 6px;text-wrap:balance}}
.sub{{color:var(--mut);font-size:21px;margin:0 0 36px}}
article h2{{font:800 26px/1.2 var(--f-d);margin:2.2em 0 .6em;scroll-margin-top:20px}}
article h3{{font:700 21px/1.25 var(--f-d);margin:1.8em 0 .5em;scroll-margin-top:20px}}
article p{{text-align:justify;hyphens:auto;margin:0 0 1em}}
blockquote{{margin:1.4em 0;padding:4px 20px;border-left:3px solid var(--flu);color:#cfd7e3;background:var(--panel);border-radius:0 12px 12px 0}}
hr{{border:0;border-top:1px solid var(--line);margin:2.4em 0}}
code{{font-size:.85em;background:var(--panel);padding:1px 6px;border-radius:5px}}
table{{border-collapse:collapse;width:100%;font-size:.9em}}
td,th{{border:1px solid var(--line);padding:6px 10px;text-align:left}}
.sign{{margin-top:48px;color:var(--mut);font-style:italic;text-align:right}}
@media (max-width:820px){{.app{{grid-template-columns:1fr}}aside{{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}}}}
</style>
</head>
<body>
<div class="app">
<aside>
  <a class="home" href="../../">← Гурток нормопсихолінгвістики</a>
  {toc}
</aside>
<main><article>
  <div class="kicker">{kicker}</div>
  <h1>{title}</h1>
  {sub}
  {body}
  {sign}
</article></main>
</div>
</body>
</html>
"""

CARD = """    <article class="card">
      <div class="tag">{kicker}</div>
      <h3>{title}{sub}</h3>
      {desc}
      <div class="actions"><a class="btn primary" href="tomy/{slug}/">Читати</a></div>
    </article>"""


def build_tomy():
    cards = []
    files = sorted((ROOT / "tomy").glob("*.md"))
    for f in files:
        if f.name.lower() == "readme.md":
            continue
        meta, text = front_matter(f.read_text(encoding="utf-8"))
        slug = f.stem
        md = markdown.Markdown(extensions=["toc", "tables", "smarty"],
                               extension_configs={"toc": {"toc_depth": "2-3"}})
        body = md.convert(text)
        e = lambda k: html.escape(meta.get(k, ""))
        title = e("title") or slug
        page = PAGE.format(
            title=title,
            desc=e("description"),
            kicker=e("kicker"),
            sub=f'<p class="sub">{e("subtitle")}</p>' if meta.get("subtitle") else "",
            toc=md.toc,
            body=body,
            sign=f'<p class="sign">{e("sign")}</p>' if meta.get("sign") else "",
        )
        out = OUT / "tomy" / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        cards.append(CARD.format(
            kicker=e("kicker"), title=title, slug=slug,
            sub=f'<small>{e("subtitle")}</small>' if meta.get("subtitle") else "",
            desc=f'<p>{e("description")}</p>' if meta.get("description") else "",
        ))
    return cards


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, OUT / name)
        elif src.exists():
            shutil.copy2(src, OUT / name)
    cards = build_tomy()
    index = OUT / "index.html"
    listing = "\n".join(cards) if cards else '    <p class="cycle">Томи з\'являться тут найближчим часом.</p>'
    index.write_text(index.read_text(encoding="utf-8").replace("<!--TOMY-->", listing), encoding="utf-8")
    print(f"Готово: {len(cards)} том(ів) → {OUT}")


if __name__ == "__main__":
    main()
