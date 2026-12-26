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
import json
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
COPY = ["404.html", "favicon.svg", "assets", "teksty", ".nojekyll"]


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
<html lang="{lang}" class="{color}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {t_site}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<script src="{up}assets/theme.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=PT+Serif:ital,wght@0,400;0,700;1,400&display=swap">
<link rel="stylesheet" href="{up}assets/base.css">
<link rel="stylesheet" href="{up}assets/read.css">
{alternate}
</head>
<body>
<div class="bar" id="bar"></div>
<div class="app">
<aside>
  <div class="top"><a class="home" href="../../">{t_home_short}</a><span>{langs_btn_lang} <button class="theme-btn" data-theme-toggle>{t_theme_short}</button></span></div>
  {related}
  {toc}
</aside>
<main><article>
  <div class="kicker">{kicker}</div>
  <h1>{title}</h1>
  {sub}
  {video}
  {body}
  {sign}
</article></main>
</div>
<div class="scrim" id="scrim"></div>
<button class="navbtn" id="navbtn" aria-controls="side" aria-expanded="false">☰ {t_toc}<small id="where"></small></button>
<script>
const side=document.querySelector("aside"),scrim=document.getElementById("scrim"),btn=document.getElementById("navbtn"),where=document.getElementById("where");
side.id="side";
function nav(open){{side.classList.toggle("open",open);scrim.classList.toggle("open",open);btn.setAttribute("aria-expanded",open);if(open){{const on=side.querySelector("a.on");on&&on.scrollIntoView({{block:"center"}});}}}}
btn.onclick=()=>nav(!side.classList.contains("open"));
scrim.onclick=()=>nav(false);
addEventListener("keydown",e=>{{if(e.key==="Escape")nav(false);}});
side.querySelectorAll(".toc a").forEach(a=>a.addEventListener("click",()=>nav(false)));
// де я зараз: підсвітити розділ у змісті й показати його на кнопці
const heads=[...document.querySelectorAll("article h2[id],article h3[id]")];
const links=new Map([...side.querySelectorAll(".toc a")].map(a=>[decodeURIComponent(a.hash.slice(1)),a]));
function spy(){{
  const h=document.documentElement;document.getElementById("bar").style.width=(100*h.scrollTop/(h.scrollHeight-h.clientHeight||1))+"%";
  let cur=null;for(const x of heads){{if(x.getBoundingClientRect().top<120)cur=x;else break;}}
  links.forEach(a=>a.classList.remove("on"));
  if(cur){{const a=links.get(cur.id);a&&a.classList.add("on");where.textContent=cur.textContent;}}else where.textContent="";
}}
addEventListener("scroll",spy,{{passive:true}});spy();
</script>
</body>
</html>
"""

SCRIPT = """<!DOCTYPE html>
<html lang="{lang}" class="{mood}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>{t_script}: {title}</title>
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=PT+Serif:wght@400;700&display=swap">
<style>
:root{{--bg:#0a0e17;--ink:#e9eef5;--mut:#9aa6b8;--line:#243047;--panel:#111827;--flu:#c8f03c;--fun:#f0703f;--fs:26px}}
:root.light{{--bg:#f6f4ee;--ink:#151a22;--mut:#5d6675;--line:#d9d4c7;--panel:#ffffff;--flu:#4d6b00;--fun:#b8461d}}
:root.mood-pink,:root.mood-pink.light{{--bg:#0b0c16;--ink:#ece9f1;--mut:#a39cb0;--line:#2b2840;--panel:#141423;--flu:#ff5ca8;--fun:#f0703f}}
:root.mood-pink body{{background:radial-gradient(70vw 60vh at 100% 0,#5c22482e,transparent 70%) fixed,radial-gradient(60vw 60vh at 0 100%,#5c224824,transparent 70%) fixed,var(--bg)}}
:root.mood-pink header,:root.mood-pink nav.jump{{background:#0b0c16e6;backdrop-filter:blur(6px)}}
:root.mood-pink #theme{{display:none}}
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
  <a href="../../" aria-label="{t_back}">←</a>
  <span class="t">{title}</span>
  <button id="minus" aria-label="{t_smaller}">A−</button>
  <button id="plus" aria-label="{t_bigger}">A+</button>
  <button id="theme" aria-label="{t_theme}">{t_theme_short}</button>
  {langs_plain}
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
if(st.light===undefined)st.light=(localStorage.getItem("hurtok-theme")||(matchMedia("(prefers-color-scheme: light)").matches?"light":"dark"))==="light";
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

CARD = """    <article class="card c-{color}">
      <div class="tag">{kicker}</div>
      <h3>{title}{sub}</h3>
      {desc}
      <div class="actions"><a class="btn primary" href="{folder}/{slug}/">{t_read}</a></div>
    </article>"""


PALETTE = ["lime", "cobalt", "orange", "violet", "teal", "amber", "rose"]
DEFAULT_COLOR = {"statti": "lime", "deklaratsii": "rose"}


def pick_color(folder, slug, meta, index):
    if meta.get("color") in PALETTE:
        return meta["color"]
    if folder in DEFAULT_COLOR:
        return DEFAULT_COLOR[folder]
    return PALETTE[index % len(PALETTE)]


def decorate(body):
    """Номер § у заголовках окремим кольором; δ підсвічено в тексті (не в тегах)."""
    body = re.sub(r'(<h3[^>]*>)(§\s*[\d.]+\.?|\d+\.)', r'\1<span class="n">\2</span>', body)
    parts = re.split(r'(<[^>]+>)', body)
    return "".join(p if p.startswith("<") else p.replace("δ", '<span class="d">δ</span>') for p in parts)


UI = {
    "uk": dict(t_site="Гурток нормопсихолінгвістики", t_home="← Гурток нормопсихолінгвістики", t_home_short="← Гурток",
               t_toc="Зміст", t_read="Читати", t_script="Скрипт", t_back="До каталогу", t_smaller="Менший шрифт",
               t_bigger="Більший шрифт", t_theme="Світла або темна тема", t_theme_short="Тема", t_demo="Сторінка ↗",
               rel_lektsii="Сторінка для запису", rel_statti="Стаття", rel_skrypty="Скрипт для планшета",
               rec_play="Відтворити запис лекції", rec_label="Запис лекції", play="Відтворити",
               empty="Скоро з'явиться."),
    "en": dict(t_site="Normopsycholinguistics Circle", t_home="← Normopsycholinguistics Circle", t_home_short="← Circle",
               t_toc="Contents", t_read="Read", t_script="Script", t_back="Back to catalogue", t_smaller="Smaller text",
               t_bigger="Larger text", t_theme="Light or dark theme", t_theme_short="Theme", t_demo="Page ↗",
               rel_lektsii="Recording page", rel_statti="Article", rel_skrypty="Tablet script",
               rec_play="Play the lecture recording", rec_label="Lecture recording", play="Play",
               empty="Coming soon."),
    "nl": dict(t_site="Kring voor Normopsycholinguïstiek", t_home="← Kring voor Normopsycholinguïstiek", t_home_short="← Kring",
               t_toc="Inhoud", t_read="Lezen", t_script="Script", t_back="Terug naar de catalogus", t_smaller="Kleinere letters",
               t_bigger="Grotere letters", t_theme="Licht of donker thema", t_theme_short="Thema", t_demo="Pagina ↗",
               rel_lektsii="Opnamepagina", rel_statti="Artikel", rel_skrypty="Tabletscript",
               rec_play="Speel de opname van de lezing af", rec_label="Opname van de lezing", play="Afspelen",
               empty="Binnenkort."),
}
LANGS = ["uk", "en", "nl"]
PREFIX = {"uk": "", "en": "en/", "nl": "nl/"}
LABEL = {"uk": "UA", "en": "EN", "nl": "NL"}
CTX = {}  # поточна мова: lang, src, dst, up


def set_lang(lang):
    CTX.clear()
    extra = "" if lang == "uk" else "../"
    CTX.update(lang=lang, ui=UI[lang],
               src=ROOT / PREFIX[lang], dst=OUT / PREFIX[lang],
               up="../../" + extra, up1="../" + extra)


def built_langs():
    return [l for l in LANGS if (ROOT / PREFIX[l] / "index.html").exists()]


def alt_href(rel, depth, target, always=False):
    """Посилання на ту саму сторінку іншою мовою; якщо її немає — на головну тієї мови."""
    back = "../" * depth + ("" if CTX["lang"] == "uk" else "../")
    base = ROOT / PREFIX[target]
    exists = always or (base / rel).exists() or (base / (rel.rstrip("/") + ".md")).exists()
    return back + PREFIX[target] + (rel if exists else "")


def lang_links(rel, depth, always=False, cls=""):
    c = f' class="{cls}"' if cls else ""
    return " ".join(f'<a{c} href="{alt_href(rel, depth, l, always)}" hreflang="{l}">{LABEL[l]}</a>'
                    for l in built_langs() if l != CTX["lang"])


def fmt(template, rel, depth, always=False, **kw):
    ui = CTX["ui"]
    others = [l for l in built_langs() if l != CTX["lang"]]
    return template.format(lang=CTX["lang"], up=CTX["up"], up1=CTX["up1"],
                           alternate="\n".join(f'<link rel="alternate" hreflang="{l}" href="{alt_href(rel, depth, l, always)}">' for l in others),
                           langs_btn_lang=lang_links(rel, depth, always, "theme-btn lang"),
                           langs_btn=lang_links(rel, depth, always, "theme-btn"),
                           langs_plain=lang_links(rel, depth, always),
                           **{k: v for k, v in ui.items()}, **kw)


def related_links(meta, here):
    """Посилання між трьома частинами однієї лекції: сторінка, стаття, скрипт."""
    slug = meta.get("lecture")
    if not slug:
        return ""
    ui, src = CTX["ui"], CTX["src"]
    links = [f'<a href="../../{d}/{slug}/">{ui["rel_" + d]}</a>' for d in ("lektsii", "statti", "skrypty")
             if d != here and ((src / d / slug).is_dir() or (src / d / f"{slug}.md").exists())]
    return '<div class="rel">' + "".join(links) + "</div>" if links else ""


def video_block(vid):
    if not vid:
        return ""
    ui = CTX["ui"]
    return ('<div class="rec"><button data-id="' + vid + '" aria-label="' + ui["rec_play"] + '" '
            'style="background-image:url(https://i.ytimg.com/vi/' + vid + '/hqdefault.jpg)"></button>'
            '<p>' + ui["rec_label"] + ' · <a href="https://youtu.be/' + vid + '">YouTube ↗</a></p></div>'
            '<script>document.querySelectorAll(".rec button").forEach(b=>b.onclick=()=>{const f=document.createElement("iframe");'
            'f.src="https://www.youtube-nocookie.com/embed/"+b.dataset.id+"?autoplay=1";f.allow="autoplay; encrypted-media; fullscreen";'
            'f.allowFullscreen=true;f.title=b.getAttribute("aria-label");b.replaceWith(f);});</script>')


def render(folder, template):
    """Перетворює folder/*.md на сторінки folder/<назва>/index.html. Повертає список (slug, meta)."""
    done = []
    src, dst = CTX["src"], CTX["dst"]
    files = [f for f in sorted((src / folder).glob("*.md")) if f.name.lower() != "readme.md"]
    for i, f in enumerate(files):
        meta, text = front_matter(f.read_text(encoding="utf-8"))
        slug = f.stem
        md = markdown.Markdown(extensions=["toc", "tables", "smarty"],
                               extension_configs={"toc": {"toc_depth": "2-3"}})
        body = decorate(md.convert(text))
        e = lambda k: html.escape(meta.get(k, ""))
        color = pick_color(folder, slug, meta, i)
        meta["_color"] = color
        lec = meta.get("lecture")
        demo = (f'<a href="../../lektsii/{lec}/" target="_blank" rel="noopener">{CTX["ui"]["t_demo"]}</a>'
                if lec and (src / "lektsii" / lec).is_dir() else "")
        page = fmt(template, f"{folder}/{slug}/", 2,
            title=e("title") or slug,
            color="c-" + color + (" mood-pink" if meta.get("mood") == "pink" else ""),
            mood="mood-pink" if meta.get("mood") == "pink" else "",
            desc=e("description"),
            kicker=e("kicker"),
            sub=f'<p class="sub">{e("subtitle")}</p>' if meta.get("subtitle") else "",
            toc=md.toc,
            related=related_links(meta, folder),
            demo=demo,
            video=video_block(meta.get("video")),
            body=body,
            sign=f'<p class="sign">{e("sign")}</p>' if meta.get("sign") else "",
        )
        out = dst / folder / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        done.append((slug, meta))
    return done


def build_cards(folder):
    cards = []
    for slug, meta in render(folder, PAGE):
        e = lambda k: html.escape(meta.get(k, ""))
        cards.append(CARD.format(
            kicker=e("kicker"), title=e("title") or slug, slug=slug, folder=folder, color=meta.get("_color", "lime"),
            t_read=CTX["ui"]["t_read"],
            sub=f'<small>{e("subtitle")}</small>' if meta.get("subtitle") else "",
            desc=f'<p>{e("description")}</p>' if meta.get("description") else "",
        ))
    return cards


LIST = """<!DOCTYPE html>
<html lang="{lang}" class="{color}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {t_site}</title>
<link rel="icon" href="{up1}favicon.svg" type="image/svg+xml">
<script src="{up1}assets/theme.js"></script>
<link rel="stylesheet" href="{up1}assets/base.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Commissioner:wght@400;500;600&display=swap">
<style>
*{{box-sizing:border-box}}
body{{margin:0;transition:background .2s,color .2s;background:var(--bg);color:var(--ink);font:16.5px/1.6 "Commissioner",system-ui,sans-serif}}
a{{color:var(--acc)}}
.wrap{{max-width:1100px;margin:0 auto;padding:36px clamp(16px,4vw,40px) 64px}}
.home{{color:var(--ink);text-decoration:none;font:700 15px "Manrope",sans-serif}}
h1{{font:800 clamp(30px,5vw,50px)/1.05 "Manrope",sans-serif;margin:18px 0 10px;letter-spacing:-.02em}}
.lede{{color:var(--soft);max-width:64ch;margin:0}}
h2{{font:800 14px "Manrope",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);margin:44px 0 6px}}
.note{{color:var(--mut);margin:0 0 16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}}
.v{{background:var(--panel);border:1px solid var(--line);border-top:3px solid var(--acc);border-radius:14px;overflow:hidden;display:grid}}
.v button{{all:unset;cursor:pointer;display:block;position:relative;aspect-ratio:16/9;background:#000 center/cover}}
.v button::after{{content:"▶";position:absolute;inset:auto auto 10px 10px;width:42px;height:42px;border-radius:50%;background:#0a0e17cc;color:#fff;display:grid;place-items:center;font-size:16px}}
.v button:focus-visible{{outline:2px solid var(--acc);outline-offset:-2px}}
.v iframe{{width:100%;aspect-ratio:16/9;border:0;display:block}}
.v p{{margin:0;padding:10px 14px 14px;font-size:15px;line-height:1.4}}
.list{{display:grid;gap:10px;padding:0;margin:0;list-style:none}}
.list li{{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:12px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:baseline;justify-content:space-between}}
.list .t{{font-weight:600;flex:1 1 320px}}
.list .a{{display:flex;gap:10px;font-size:14.5px}}
h2:nth-of-type(even){{color:var(--acc2)}}
.top{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
.cta{{color:var(--on-acc)!important;display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--acc);color:var(--bg);font-weight:700;text-decoration:none;margin-top:16px}}
</style>
</head>
<body><div class="wrap">
<div class="top"><a class="home" href="../">{t_home}</a><span>{langs_btn} <button class="theme-btn" data-theme-toggle>{t_theme_short}</button></span></div>
<h1>{title}</h1>
<p class="lede">{lede}</p>
{body}
</div>
<script>
document.querySelectorAll(".v button[data-id]").forEach(b=>b.addEventListener("click",()=>{{
  const f=document.createElement("iframe");
  f.src="https://www.youtube-nocookie.com/embed/"+b.dataset.id+"?autoplay=1";
  f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;f.title=b.getAttribute("aria-label");
  b.replaceWith(f);
}}));
</script>
</body></html>
"""


def tile(vid, title):
    t = html.escape(title)
    return (f'<div class="v"><button data-id="{vid}" aria-label="{CTX["ui"]["play"]}: {t}" '
            f'style="background-image:url(https://i.ytimg.com/vi/{vid}/hqdefault.jpg)"></button><p>{t}</p></div>')


def build_video():
    d = json.loads((ROOT / "data" / "video.json").read_text(encoding="utf-8"))
    lang = CTX["lang"]
    col = {"uk": 1, "en": 2, "nl": 3}[lang]
    body = ""
    for g in d["groups"]:
        sfx = "" if lang == "uk" else "_" + lang
        title, note = g.get("title" + sfx, g["title"]), g.get("note" + sfx, g.get("note", ""))
        body += f'<h2 id="{g.get("id","")}">{html.escape(title)}</h2><p class="note">{html.escape(note)}</p><div class="grid">'
        body += "".join(tile(v[0], v[col] if len(v) > col else v[1]) for v in g["videos"]) + "</div>"
    words = {"uk": ("Увесь канал на YouTube", "Відеоархів", "Записи лекцій Гуртка з YouTube. Відео вантажиться лише після натискання."),
             "en": ("The whole channel on YouTube", "Video archive", "Recordings of the Circle's lectures on YouTube, in Ukrainian. A video loads only when you press play."),
             "nl": ("Het hele kanaal op YouTube", "Videoarchief", "Opnames van de lezingen van de Kring op YouTube, in het Oekraïens. Een video laadt pas als je op afspelen drukt.")}[lang]
    body += f'<p><a class="cta" href="{d["channel"]}">{words[0]}</a></p>'
    out = CTX["dst"] / "video" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fmt(LIST, "video/", 1, always=True, title=words[1], color="c-orange", lede=words[2], body=body), encoding="utf-8")
    return sum(len(g["videos"]) for g in d["groups"])


def build_cycle1():
    d = json.loads((ROOT / "data" / "tsykl-1.json").read_text(encoding="utf-8"))
    lang = CTX["lang"]
    en = lang == "en"
    w_text, w_video = {"uk": ("Текст", "Відео"), "en": ("Text", "Video"), "nl": ("Tekst", "Video")}[lang]
    def rows(items):
        r = '<ul class="list">'
        for it in items:
            t, path, vid = it[0], it[1], it[2]
            if en and len(it) > 3:
                t = it[3]
            if lang == "nl" and len(it) > 4:
                t = it[4]
            links = f'<a href="{d["base"]}{path}">{w_text}</a>'
            if vid:
                links += f' <a href="https://www.youtube.com/watch?v={vid}">{w_video}</a>'
            r += f'<li><span class="t">{html.escape(t)}</span><span class="a">{links}</span></li>'
        return r + "</ul>"
    if lang == "nl":
        body = ('<p><a class="cta" href="' + d["site"] + '">Open de eerste website</a></p>'
                '<h2>In het Engels</h2>' + rows(d["en"]) + '<h2>In het Oekraïens (titels vertaald)</h2>' + rows(d["ua"]))
        title, lede = "Cyclus I · zomer 2025", "“Psycholinguïstiek 101”: de eerste cyclus, waaruit de Kring is gegroeid. De teksten staan op mijn eerste website en de opnames op YouTube."
    elif en:
        body = ('<p><a class="cta" href="' + d["site"] + '">Open the first site</a></p>'
                '<h2>In English</h2>' + rows(d["en"]) + '<h2>In Ukrainian (titles translated)</h2>' + rows(d["ua"]))
        title, lede = "Cycle I · summer 2025", "“Psycholinguistics 101”: the first cycle, from which the Circle grew. The texts live on my first website and the recordings on YouTube."
    else:
        body = ('<p><a class="cta" href="' + d["site"] + '">Відкрити перший сайт</a></p>'
                '<h2>Українською</h2>' + rows(d["ua"]) + '<h2>English</h2>' + rows(d["en"]))
        title, lede = "Цикл I · літо 2025", "«Психолінгвістика 101»: перший цикл, з якого виріс Гурток. Тексти лежать на моєму першому сайті, а записи на YouTube."
    out = CTX["dst"] / "tsykl-1" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fmt(LIST, "tsykl-1/", 1, always=True, title=title, color="c-violet", lede=lede, body=body), encoding="utf-8")
    return len(d["ua"]) + len(d["en"])


LANG_BOX = ('<div class="hurtok-langs" style="position:fixed;top:14px;right:14px;z-index:50;display:flex;gap:6px">{links}</div>'
            '<style>.hurtok-langs a{padding:8px 14px;border-radius:999px;background:#111827;color:#e9eef5;border:1px solid #243047;'
            'font:700 13px Manrope,system-ui,sans-serif;text-decoration:none}</style>')
LANG_LINK = ('<a href="{href}" hreflang="{hl}" style="position:fixed;top:14px;right:14px;z-index:50;'
             'padding:8px 14px;border-radius:999px;background:#111827;color:#e9eef5;border:1px solid #243047;'
             'font:700 13px Manrope,system-ui,sans-serif;text-decoration:none">{label}</a>')


def copy_lectures():
    """Сторінки лекцій копіюються як є, плюс кнопка мови в куті."""
    src, dst = CTX["src"] / "lektsii", CTX["dst"] / "lektsii"
    if not src.is_dir():
        return
    for d in sorted(p for p in src.iterdir() if p.is_dir()):
        h = (d / "index.html").read_text(encoding="utf-8")
        rel = f"lektsii/{d.name}/"
        link = LANG_BOX.format(links=lang_links(rel, 2))
        h = h.replace("</body>", link + "\n</body>", 1)
        (dst / d.name).mkdir(parents=True, exist_ok=True)
        (dst / d.name / "index.html").write_text(h, encoding="utf-8")


def build_lang(lang):
    set_lang(lang)
    src, dst = CTX["src"], CTX["dst"]
    dst.mkdir(parents=True, exist_ok=True)
    copy_lectures()
    statti = render("statti", PAGE)
    skrypty = render("skrypty", SCRIPT)
    nvid = build_video()
    ncyc = build_cycle1()
    cards = build_cards("tomy")
    dekl = build_cards("deklaratsii")
    empty = f'    <p class="cycle">{CTX["ui"]["empty"]}</p>'
    page = (src / "index.html").read_text(encoding="utf-8")
    page = page.replace("<!--TOMY-->", "\n".join(cards) or empty)
    page = page.replace("<!--DEKL-->", "\n".join(dekl) or empty)
    (dst / "index.html").write_text(page, encoding="utf-8")
    print(f"[{lang}] {len(statti)} статей, {len(skrypty)} скриптів, {len(cards)} томів, {len(dekl)} декларацій, {nvid} відео, {ncyc} статей циклу I")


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
    for lang in built_langs():
        build_lang(lang)
    print(f"Готово → {OUT}")


if __name__ == "__main__":
    main()
