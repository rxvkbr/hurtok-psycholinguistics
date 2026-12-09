"""Збирає сайт Гуртка в папку _site.

Що робить:
- копіює index.html, lektsii/, teksty/ як є;
- кожен файл tomy/*.md перетворює на окрему сторінку tomy/<назва>/index.html;
- statti/*.md — статті (наукові тексти) в тому ж шаблоні для читання;
- skrypty/*.md — скрипти для планшета: великий шрифт, швидкий перехід між §;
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
aside .rel{{display:grid;gap:6px;margin:0 0 18px}}aside .rel a{{display:block;padding:8px 10px;border:1px solid var(--line);border-radius:10px;color:var(--ink);text-decoration:none}}aside .rel a:hover{{border-color:var(--flu)}}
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
  {related}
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

SCRIPT = """<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>Скрипт: {title}</title>
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=PT+Serif:wght@400;700&display=swap">
<style>
:root{{--bg:#0a0e17;--ink:#e9eef5;--mut:#9aa6b8;--line:#243047;--panel:#111827;--flu:#c8f03c;--fun:#f0703f;--fs:26px}}
:root.light{{--bg:#f6f4ee;--ink:#151a22;--mut:#5d6675;--line:#d9d4c7;--panel:#ffffff;--flu:#4d6b00;--fun:#b8461d}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:var(--fs)/1.62 "PT Serif",Georgia,serif;-webkit-text-size-adjust:100%}}
header{{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:8px;align-items:center;flex-wrap:wrap;font:700 16px "Manrope",system-ui,sans-serif}}
header .t{{flex:1 1 200px;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
header button,header a{{min-height:44px;min-width:44px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);font:inherit;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}}
nav.jump{{display:flex;gap:6px;overflow-x:auto;padding:8px 16px;border-bottom:1px solid var(--line);font:700 16px "Manrope",system-ui,sans-serif;position:sticky;top:65px;z-index:1;background:var(--bg)}}
nav.jump a{{flex:none;min-height:44px;padding:0 14px;display:inline-flex;align-items:center;border-radius:999px;border:1px solid var(--line);color:var(--mut);text-decoration:none}}
nav.jump a.on{{color:var(--bg);background:var(--flu);border-color:var(--flu)}}
main{{max-width:34em;margin:0 auto;padding:24px 22px 40vh}}
h1{{font:800 1.3em/1.15 "Manrope",system-ui,sans-serif;margin:.4em 0 .2em}}
.sub{{color:var(--mut);margin:0 0 1.2em}}
h2{{font:800 .95em/1.25 "Manrope",system-ui,sans-serif;color:var(--fun);margin:2.2em 0 .7em;padding-top:.6em;border-top:2px solid var(--line);scroll-margin-top:140px}}
p{{margin:0 0 1em}}
.sign{{color:var(--mut);font-style:italic;text-align:right;margin-top:2em}}
</style>
</head>
<body>
<header>
  <a href="../../" aria-label="До каталогу">←</a>
  <span class="t">{title}</span>
  <button id="minus" aria-label="Менший шрифт">A−</button>
  <button id="plus" aria-label="Більший шрифт">A+</button>
  <button id="theme" aria-label="Світла або темна тема">Тема</button>
  {demo}
</header>
<nav class="jump" id="jump"></nav>
<main>
  <h1>{title}</h1>
  {sub}
  {body}
  {sign}
</main>
<script>
const root=document.documentElement,K="hurtok-script";
const st=JSON.parse(localStorage.getItem(K)||"{{}}");
const apply=()=>{{root.style.setProperty("--fs",(st.fs||26)+"px");root.classList.toggle("light",!!st.light);localStorage.setItem(K,JSON.stringify(st));}};
apply();
document.getElementById("minus").onclick=()=>{{st.fs=Math.max(18,(st.fs||26)-2);apply();}};
document.getElementById("plus").onclick=()=>{{st.fs=Math.min(44,(st.fs||26)+2);apply();}};
document.getElementById("theme").onclick=()=>{{st.light=!st.light;apply();}};
const nav=document.getElementById("jump"),hs=[...document.querySelectorAll("main h2")];
hs.forEach(h=>{{const a=document.createElement("a");a.href="#"+h.id;a.textContent=(h.textContent.match(/^§[0-9]+/)||[h.textContent.slice(0,12)])[0];nav.append(a);}});
const links=[...nav.children];
const io=new IntersectionObserver(es=>{{es.forEach(e=>{{if(e.isIntersecting){{const i=hs.indexOf(e.target);links.forEach((l,j)=>l.classList.toggle("on",j===i));links[i].scrollIntoView({{inline:"center",block:"nearest"}});}}}});}},{{rootMargin:"-30% 0px -60% 0px"}});
hs.forEach(h=>io.observe(h));
</script>
<script>
// не дати екрану планшета згаснути під час запису
let lock;async function keep(){{try{{lock=await navigator.wakeLock.request("screen");}}catch(e){{}}}}
if("wakeLock" in navigator){{keep();document.addEventListener("visibilitychange",()=>document.visibilityState==="visible"&&keep());}}
</script>
</body>
</html>
"""

CARD = """    <article class="card">
      <div class="tag">{kicker}</div>
      <h3>{title}{sub}</h3>
      {desc}
      <div class="actions"><a class="btn primary" href="{folder}/{slug}/">Читати</a></div>
    </article>"""


def related_links(meta, here):
    """Посилання між трьома частинами однієї лекції: сторінка, стаття, скрипт."""
    slug = meta.get("lecture")
    if not slug:
        return ""
    items = [("lektsii", "Сторінка для запису"), ("statti", "Стаття"), ("skrypty", "Скрипт для планшета")]
    links = [f'<a href="../../{d}/{slug}/">{name}</a>' for d, name in items
             if d != here and ((ROOT / d / slug).is_dir() or (ROOT / d / f"{slug}.md").exists())]
    return '<div class="rel">' + "".join(links) + "</div>" if links else ""


def render(folder, template):
    """Перетворює folder/*.md на сторінки folder/<назва>/index.html. Повертає список (slug, meta)."""
    done = []
    for f in sorted((ROOT / folder).glob("*.md")):
        if f.name.lower() == "readme.md":
            continue
        meta, text = front_matter(f.read_text(encoding="utf-8"))
        slug = f.stem
        md = markdown.Markdown(extensions=["toc", "tables", "smarty"],
                               extension_configs={"toc": {"toc_depth": "2-3"}})
        body = md.convert(text)
        e = lambda k: html.escape(meta.get(k, ""))
        lec = meta.get("lecture")
        demo = (f'<a href="../../lektsii/{lec}/" target="_blank" rel="noopener">Сторінка ↗</a>'
                if lec and (ROOT / "lektsii" / lec).is_dir() else "")
        page = template.format(
            title=e("title") or slug,
            desc=e("description"),
            kicker=e("kicker"),
            sub=f'<p class="sub">{e("subtitle")}</p>' if meta.get("subtitle") else "",
            toc=md.toc,
            related=related_links(meta, folder),
            demo=demo,
            body=body,
            sign=f'<p class="sign">{e("sign")}</p>' if meta.get("sign") else "",
        )
        out = OUT / folder / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        done.append((slug, meta))
    return done


def build_cards(folder):
    cards = []
    for slug, meta in render(folder, PAGE):
        e = lambda k: html.escape(meta.get(k, ""))
        cards.append(CARD.format(
            kicker=e("kicker"), title=e("title") or slug, slug=slug, folder=folder,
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
    statti = render("statti", PAGE)
    skrypty = render("skrypty", SCRIPT)
    cards = build_cards("tomy")
    dekl = build_cards("deklaratsii")
    index = OUT / "index.html"
    empty = '    <p class="cycle">Скоро з\'явиться.</p>'
    page = index.read_text(encoding="utf-8")
    page = page.replace("<!--TOMY-->", "\n".join(cards) or empty)
    page = page.replace("<!--DEKL-->", "\n".join(dekl) or empty)
    index.write_text(page, encoding="utf-8")
    print(f"Готово: {len(statti)} статей, {len(skrypty)} скриптів, {len(cards)} томів, {len(dekl)} декларацій → {OUT}")


if __name__ == "__main__":
    main()
