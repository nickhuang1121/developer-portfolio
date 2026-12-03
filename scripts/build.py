"""Generate both language editions and per-product pages using the standard library."""
import json
import os
import re
import shutil
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
BASE = "https://nickhuang1121.github.io/developer-portfolio/"
PRODUCTS = json.loads((ROOT / "data/products.json").read_text())
SECTIONS = {
    "games": ("遊戲作品", "Games", "Game library"),
    "applications": ("應用程式", "Applications", "Applications"),
    "tools": ("開發工具", "Developer Tools", "Developer tools"),
    "publications": ("技術出版", "Publications", "Publications"),
    "about": ("關於開發者", "About", "About the developer"),
}
ICONS = {
    "world": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    "menu": '<path d="M3 7h18M3 12h18M3 17h18"/>',
    "images": '<rect x="3" y="4" width="18" height="15" rx="1.5"/><path d="m4 16 5-5 4 3 3-4 5 5"/><circle cx="8" cy="8.5" r="1"/>',
    "left": '<path d="m14.5 6-6 6 6 6"/>', "right": '<path d="m9.5 6 6 6-6 6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>', "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "play": '<path d="m8 5 11 7-11 7z" fill="currentColor" stroke="none"/>',
    "code": '<path d="m7.5 6-6 6 6 6m9-12 6 6-6 6M14 4l-4 16"/>',
}
def icon(name):
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</svg>'

def public_image(name):
    if not name or Path(name).name != name or not (ROOT / "site/assets/products" / name).is_file():
        raise ValueError(f"Invalid product image: {name!r}")
    return name

class Page:
    def __init__(self, lang, path):
        self.lang, self.path = lang, Path(path)
        self.assets = self.link("assets") + "/"

    def link(self, target):
        return os.path.relpath(target, self.path.parent.as_posix()) + ("/" if str(target).endswith("/") else "")

    def loc(self, zh, en):
        return zh if self.lang == "zh" else en

    def value(self, product, key):
        return escape(product[key][self.lang])

    def home(self, section=""):
        return self.link(self.lang + "/") + ("#" + section if section else "")

    def detail(self, product):
        return self.link(f'{self.lang}/{product["id"]}/')

    def art(self, p, key="feature", cls="", eager=False):
        filename = public_image(p[key])
        prefix = self.assets + "products/"
        alt = self.value(p, "heroAlt" if key == "hero" and "heroAlt" in p else "alt")
        small = p.get("smallFeature") if key == "feature" else None
        responsive = f' srcset="{prefix}{public_image(small)} 720w, {prefix}{filename} 1100w" sizes="{("(min-width: 851px) 32vw, 100vw" if cls == "card-art" else "100vw")}"' if small else ""
        mobile = f'<source media="(max-width: 650px)" srcset="{prefix}{public_image(p["mobileHero"])}">' if cls == "hero-art" and p.get("mobileHero") else ""
        loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
        return f'<picture class="{cls}">{mobile}<img src="{prefix}{filename}"{responsive} alt="{alt}" {loading} decoding="async"></picture>'

    def platforms(self, p):
        a = self.assets + "platforms/"
        ios = p["ios"] + ("?l=zh-Hant-TW" if self.lang == "zh" and "?" not in p["ios"] else "")
        store_alt = self.loc("在 App Store 下載", "Download on the App Store")
        soon = self.loc("敬請期待", "Coming soon")
        android = f'<img src="{a}android-robot.svg" width="27" alt="Android"><span>Google Play<small>{soon}</small></span>'
        if p.get("android"):
            android = f'<a class="android" href="{escape(p["android"])}"><img src="{a}android-robot.svg" width="27" alt="Android">Google Play</a>'
        else:
            android = '<span class="android">' + android + '</span>'
        return f'<div class="platforms"><a href="{escape(ios)}"><img src="{a}app-store-{self.lang}.svg" height="40" alt="{store_alt}"></a>{android}</div>'

    def section_title(self, section):
        zh, en, label = SECTIONS[section]
        eyebrow = self.loc(label, {"games":"Selected works","applications":"Software","tools":"For developers","publications":"Bookshelf","about":"Developer profile"}[section])
        return f'<div class="section-heading"><p class="eyebrow">{eyebrow}</p><h2>{self.loc(zh,en)}</h2></div>'

    def brand(self):
        return f'<a class="brand" href="{self.home()}"><img src="{self.assets}brand/mark.svg" alt="" width="40" height="40"><span>Yu Yuan Huang<small>INDEPENDENT DEVELOPER</small></span></a>'

    def header(self, alternate):
        nav = ''.join(f'<a href="{self.home(k)}" data-section="{k}">{self.loc(zh,en)}</a>' for k,(zh,en,_) in SECTIONS.items())
        other = self.loc("en", "zh")
        return f'''<header class="top"><div class="wrap navrow">{self.brand()}
          <nav id="navigation" aria-label="{self.loc("主選單","Main menu")}">{nav}</nav>
          <div class="nav-utilities"><a class="language" href="{self.link(alternate)}" hreflang="{self.loc("en","zh-Hant")}" data-language="{other}" aria-label="{self.loc("Switch to English","切換至繁體中文")}">{icon("world")} {self.loc("EN","繁中")}</a>
          <button class="menu-toggle" aria-controls="navigation" aria-expanded="false" aria-label="{self.loc("選單","Menu")}">{icon("menu")}</button></div></div></header>'''

    def footer(self):
        return f'''<footer><div class="wrap foot"><span>© Yu Yuan Huang</span><details><summary>{self.loc("品牌標示","Trademark credits")}</summary><div lang="en">Apple, the Apple logo, and App Store are trademarks of Apple Inc., registered in the U.S. and other countries. Android and Google Play are trademarks of Google LLC. The Android robot is reproduced or modified from work created and shared by Google and used according to terms described in the <a href="https://creativecommons.org/licenses/by/3.0/">Creative Commons 3.0 Attribution License</a>.</div></details><a href="#top">{self.loc("回到頁首","Back to top")}</a></div></footer>'''

    def hero(self, games):
        slides = []
        for i, p in enumerate(games):
            hidden = " hidden" if i else ""
            image = self.art(p,"hero" if p.get("hero") else "feature","hero-art",eager=i==0)
            gallery_link = ""
            if p.get("screens"):
                gallery_link = f'<a class="gallery-link" href="{self.detail(p)}#screens">{icon("images")}{self.loc("實機畫面","Screenshots")}</a>'
            slides.append(f'''<article class="slide" data-id="{p["id"]}"{hidden}>{image}
              <div class="wrap hero-inner"><div class="hero-copy">
              <p class="eyebrow featured">{self.loc("焦點遊戲","Featured game")} <span></span> {self.value(p,"type")}</p>
              <h1>{self.value(p,"short") if "short" in p else self.value(p,"title")}</h1>
              <p class="roman">{self.value(p,"subtitle") if "subtitle" in p else ""}</p>
              <p class="hero-summary">{self.value(p,"summary")}</p><div class="hero-actions">
              <a class="primary" href="{self.detail(p)}">{icon("play")}{self.loc("探索遊戲","Explore game")}</a>
              {gallery_link}</div></div></div></article>''')
        controls = f'''<div class="slider-controls"><span class="slide-count" aria-live="polite"><b id="current">01</b> / {len(games):02d}</span><button data-step="-1" aria-label="{self.loc("上一款遊戲","Previous game")}">{icon("left")}</button><button data-step="1" aria-label="{self.loc("下一款遊戲","Next game")}">{icon("right")}</button></div>''' if len(games)>1 else ""
        return '<section class="hero" aria-label="'+self.loc("焦點遊戲","Featured games")+'">' + ''.join(slides) + controls + '</section>'

    def game_card(self, p):
        return f'''<article class="game-entry"><a class="game-card" href="{self.detail(p)}"><div class="card-visual">{self.art(p,cls="card-art")}<span class="zoom-mark">{icon("plus")}</span></div>
        <div class="card-meta">{self.value(p,"type")}</div><h3>{self.value(p,"title")}</h3><p>{self.value(p,"summary")}</p></a>{self.platforms(p)}</article>'''

    def application(self, p):
        return f'''<article class="application"><a class="application-art" href="{self.detail(p)}">{self.art(p)}</a>
        <div class="app-copy"><p class="meta">{self.value(p,"type")}</p><h3>{self.value(p,"title")}</h3><p>{self.value(p,"summary")}</p>{self.platforms(p)}<a class="underlink" href="{self.detail(p)}">{self.loc("查看應用程式與畫面","Explore app and screenshots")}</a></div></article>'''

    def tool(self,p):
        symbol = f'<img width="26" height="26" alt="" src="{self.assets}products/{public_image(p["icon"])}">' if p.get("icon") else icon("code")
        return f'''<article class="tool"><a href="{escape(p["url"])}" class="tool-art" aria-label="{self.value(p,"action")}">{self.art(p)}</a>
        <p class="meta">{symbol}{self.value(p,"type")}</p><h3>{self.value(p,"title")}</h3><p>{self.value(p,"summary")}</p><a class="underlink" href="{escape(p["url"])}">{self.value(p,"action")}</a></article>'''

    def publication(self,p):
        return f'''<article class="book"><a class="book-art" href="{escape(p["url"])}">{self.art(p)}</a><div><p class="meta">{" &nbsp; / &nbsp; ".join(escape(tag) for tag in p.get("topics", []))}</p>
        <h3 lang="zh-Hant">{self.value(p,"title")}</h3><p lang="zh-Hant" class="book-sub">{self.value(p,"subtitle")}</p><p>{self.value(p,"summary")}</p><p class="book-info">{self.value(p,"author")} · {self.value(p,"publisher")} · {escape(p["date"])}<br>ISBN {escape(p["isbn"])} · {p["pages"]} {self.loc("頁","pages")}</p>
        <a class="underlink" href="{escape(p["url"])}">{self.value(p,"action")}</a></div></article>'''

    def homepage(self):
        groups = {s: [p for p in PRODUCTS if p["section"] == s] for s in SECTIONS}
        sections = []
        for name, render in [("games",self.game_card),("applications",self.application),("tools",self.tool),("publications",self.publication)]:
            if groups[name]:
                sections.append(f'<section id="{name}" class="catalog {name}"><div class="wrap">{self.section_title(name)}<div class="listing">{"".join(render(p) for p in groups[name])}</div></div></section>')
        about = f'''<section id="about" class="about"><div class="wrap about-grid"><div>{self.section_title("about")}<h3>{self.loc("黃裕淵","Yu Yuan Huang")}</h3></div><div><p>{self.loc("我開發獨立遊戲，也寫軟體與技術書。在這裡，可以走進我做的遊戲、試用開發時用到的工具，或從書裡的一部模擬器開始，看看遊戲機如何運作。","I make independent games, build software and write technical books. Here you can step into my games, try the tools I use for development, or open a book and trace how a game machine works.")}</p><div class="roles">Software Developer <i></i> Indie Game Developer <i></i> Technical Author</div></div></div></section>'''
        return (self.hero(groups["games"]) if groups["games"] else "") + ''.join(sections) + about

    def product_page(self, p):
        group = p["section"]
        back = self.loc(SECTIONS[group][0],SECTIONS[group][1])
        figures = []
        for i, filename in enumerate(p.get("screens",[])):
            alt = escape(p.get("captions", {}).get(self.lang, [])[i]) if i < len(p.get("captions", {}).get(self.lang, [])) else self.loc(f"操作畫面 {i+1}",f"Screenshot {i+1}")
            src = self.assets + "products/" + public_image(filename)
            figures.append(f'<figure><a href="{src}" data-full data-caption="{alt}"><img loading="lazy" src="{src}" alt="{alt}"><span class="zoom-mark">{icon("plus")}</span></a><figcaption>{alt}</figcaption></figure>')
        gallery = f'<section class="screens" id="screens"><p class="eyebrow">{self.loc("Screenshots","Gallery")}</p><h2>{self.loc("實機畫面","Screenshots")}</h2><div class="screen-grid">{"".join(figures)}</div></section>' if figures else ""
        return f'''<div class="wrap product-detail"><a class="back" href="{self.home(group)}">{icon("left")}{back}</a><article class="detail-lead"><div><p class="eyebrow">{self.value(p,"type")}</p><h1>{self.value(p,"title")}</h1><p class="product-summary">{self.value(p,"summary")}</p><p>{self.value(p,"description")}</p>{self.platforms(p)}</div>{self.art(p,"hero" if p.get("hero") else "feature","detail-art",True)}</article>{gallery}</div>
        <dialog class="lightbox" aria-label="{self.loc("放大畫面","Enlarged screenshot")}"><div class="lightbox-inner"><button class="dismiss" aria-label="{self.loc("關閉","Close")}">{icon("close")}</button><img alt=""><p></p></div></dialog>'''

    def write(self, p=None, default=False):
        home = p is None
        tail = "" if home else p["id"] + "/"
        canonical = self.lang + "/" + tail
        alternate = self.loc("en/","zh/") + tail
        title = self.loc("黃裕淵｜獨立遊戲、軟體與技術出版","Yu Yuan Huang | Independent games, software and books") if home else self.value(p,"title") + " | Yu Yuan Huang"
        desc = self.loc("黃裕淵的個人開發作品。探索黃泉雨、銀河之心與光之遺跡，瀏覽學習應用、開發工具與技術書籍。","Explore independent games, learning apps, developer tools and technical books by Yu Yuan Huang, creator of YOMIAME, Galaxy Heart and The Last Lightkeeper.") if home else self.value(p,"summary")
        share = "brand/social.jpg" if home else "products/" + public_image(p["feature"])
        bootstrap = f'<script src="{self.assets}locale.js"></script>' if default else ""
        doc = f'''<!doctype html>
<html lang="{self.loc("zh-Hant","en")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<meta name="description" content="{desc}"><meta name="theme-color" content="#111313"><link rel="canonical" href="{BASE}{canonical}">
<link rel="alternate" hreflang="zh-Hant" href="{BASE}zh/{tail}"><link rel="alternate" hreflang="en" href="{BASE}en/{tail}"><link rel="alternate" hreflang="x-default" href="{BASE}{"" if home else canonical}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Yu Yuan Huang"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{BASE}{canonical}"><meta property="og:locale" content="{self.loc("zh_TW","en_US")}"><meta property="og:image" content="{BASE}assets/{share}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{self.assets}brand/mark.svg" type="image/svg+xml">{bootstrap}<link rel="stylesheet" href="{self.assets}style.css"><script defer src="{self.assets}ui.js"></script></head>
<body id="top"><a class="skip" href="#main">{self.loc("跳至內容","Skip to content")}</a>{self.header(alternate)}<main id="main">{self.homepage() if home else self.product_page(p)}</main>{self.footer()}</body></html>'''
        dest = OUT / self.path
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(doc,encoding="utf-8")


def build():
    ids = set()
    for p in PRODUCTS:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*",p["id"]) or p["id"] in ids:
            raise ValueError("Product IDs must be unique URL slugs")
        ids.add(p["id"])
        if p["section"] not in ("games","applications","tools","publications"):
            raise ValueError("Unknown section")
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT/"site", OUT)
    Page("zh","index.html").write(default=True)
    routes = ["zh/","en/"]
    for lang in ("zh","en"):
        Page(lang,lang+"/index.html").write()
        for p in PRODUCTS:
            if p["section"] in ("games","applications"):
                path = lang+"/"+p["id"]+"/"
                Page(lang,path+"index.html").write(p)
                routes.append(path)
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for route in routes:
        ET.SubElement(ET.SubElement(sitemap,"url"),"loc").text = BASE + route
    ET.ElementTree(sitemap).write(OUT/"sitemap.xml",encoding="utf-8",xml_declaration=True)
    (OUT/".nojekyll").touch()
    print(f"Built {len(routes)+1} HTML pages for {len(PRODUCTS)} products")

if __name__ == "__main__":
    build()
