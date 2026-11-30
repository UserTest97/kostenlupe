#!/usr/bin/env python3
"""Baut die statische Seite nach dist/. SITE_URL anpassen, sobald die Adresse feststeht:
   SITE_URL=https://www.deine-domain.de python3 build.py"""
import os, json, shutil, datetime, html
from pages import PAGES, HOME_BODY, HOME_FAQ

SITE_URL = os.environ.get("SITE_URL", "https://kostenlupe.com").rstrip("/")
BRAND = "Kostenlupe"
# Pfad-Präfix, falls die Seite unter einem Unterordner liegt (z. B. name.github.io/kostenlupe)
PREFIX = "/" + SITE_URL.split("://", 1)[1].split("/", 1)[1] if "/" in SITE_URL.split("://", 1)[1] else ""
TODAY = datetime.date.today().isoformat()
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = os.path.join(ROOT, "src"), os.path.join(ROOT, "dist")
GSC = os.environ.get("GSC_VERIFICATION", "")  # Google-Search-Console-Token (optional)
BING = os.environ.get("BING_VERIFICATION", "")

# Logo: eine mit Rotstift gezeichnete Lupe
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="#ff5a7a" stroke-width="2.8" stroke-linecap="square">'
        '<circle cx="8" cy="9" r="4.4"/><circle cx="8" cy="23" r="4.4"/><path d="M12 11.6 29 23.5M12 20.4 29 8.5"/>'
        '</svg>')

def shy(s):
    """Weiche Trennstellen für lange Wörter in Überschriften (nur Anzeige, nicht in Meta/JSON-LD)."""
    for a, b in (("Nebenkostenabrechnung", "Nebenkosten&shy;abrechnung"), ("Betriebskostenspiegel", "Betriebskosten&shy;spiegel"),
                 ("Kabelgebühren", "Kabel&shy;gebühren")):
        s = s.replace(a, b)
    return s

# Randnotiz neben Ratgeber-Artikeln (Korrekturrand)
RAND = ('<aside class="rand bon" aria-label="Eigene Abrechnung prüfen"><p class="c t">*** KOSTENLUPE ***</p><hr>'
        '<p class="ask">Stimmt Ihre eigene Abrechnung?</p>'
        '<div class="ln"><span>Dauer</span><b>5&nbsp;Min.</b></div><div class="ln"><span>Preis</span><b>0,00&nbsp;€</b></div><div class="ln"><span>Upload</span><b>keiner</b></div>'
        '<a class="btn" href="/#pruefen">Abrechnung prüfen</a></aside>')

NAV = [("/ratgeber/", "Ratgeber", ""),
       ("/nebenkostenabrechnung-widerspruch-muster/", "Musterbrief", "hide-s"),
       ("/#pruefen", "Jetzt prüfen", "btn ghost sm")]

def head(title, desc, path, jsonld, og_type="website", noindex=False):
    url = SITE_URL + path
    meta = [
        f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
        f'<title>{html.escape(title)}</title>',
        f'<meta name="description" content="{html.escape(desc)}">',
        f'<link rel="canonical" href="{url}">',
        ('<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'),
        f'<link rel="alternate" hreflang="de-DE" href="{url}">',
        f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="de_DE">',
        f'<meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{html.escape(title)}">',
        f'<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE_URL}/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#16224a">',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/icon-180.png">',
        '<link rel="preload" href="/assets/fonts/space-mono-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/space-mono-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/archivo-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/archivo-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="/assets/style.css">',
    ]
    if GSC: meta.append(f'<meta name="google-site-verification" content="{GSC}">')
    if BING: meta.append(f'<meta name="msvalidate.01" content="{BING}">')
    for j in jsonld:
        meta.append('<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>')
    return "\n".join(meta)

def header():
    nav = "".join(f'<a href="{h}" class="{c}">{t}</a>' for h, t, c in NAV)
    return (f'<a class="skip" href="#main">Zum Inhalt</a><header class="site-head"><div class="wrap">'
            f'<a class="logo" href="/" aria-label="{BRAND} Startseite">{LOGO}{BRAND}</a><nav class="nav">{nav}</nav></div></header>')

def footer():
    links = "".join(f'<li><a href="{p["path"]}">{p["nav"]}</a></li>' for p in PAGES if p.get("nav"))
    return (f'<footer class="site-foot"><div class="wrap"><div><a class="logo" href="/">{LOGO}{BRAND}</a>'
            '<p>Kostenloser Check für Ihre Nebenkostenabrechnung. Ihre Angaben bleiben in Ihrem Browser – nichts wird hochgeladen.</p>'
            '<p class="note">Allgemeine Informationen, keine Rechtsberatung. Bei Streit hilft der örtliche Mieterverein.</p></div>'
            f'<div><h4>Ratgeber</h4><ul>{links}</ul></div>'
            '<div><h4>Rechtliches</h4><ul><li><a href="/impressum/">Impressum</a></li><li><a href="/datenschutz/">Datenschutz</a></li></ul></div>'
            '</div></footer>')

ORG = {"@type": "Organization", "@id": SITE_URL + "/#org", "name": BRAND, "url": SITE_URL + "/",
       "logo": SITE_URL + "/assets/icon-512.png"}

def page(path, title, desc, body, jsonld, og_type="website", script=False, noindex=False):
    out = ["<!doctype html>", '<html lang="de">', "<head>", head(title, desc, path, jsonld, og_type, noindex), "</head>", "<body>",
           header(), f'<main id="main">{body}</main>', footer()]
    if script: out.append('<script src="/assets/app.js" defer></script>')
    out += ["</body>", "</html>"]
    dest = os.path.join(DIST, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(DIST, "404.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    doc = "\n".join(out)
    if PREFIX:
        doc = doc.replace('href="/', f'href="{PREFIX}/').replace('src="/', f'src="{PREFIX}/')
        doc = doc.replace(f'href="{PREFIX}//', 'href="//')
    with open(dest, "w", encoding="utf-8") as f: f.write(doc)

def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p} for i, (n, p) in enumerate(items)]}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq):
    # Fragen stehen offen untereinander (kein Akkordeon): alles sofort lesbar
    return '<div class="qa-list">' + "".join(f'<div class="qa"><h3>{html.escape(q)}</h3><p>{a}</p></div>' for q, a in faq) + '</div>'

CTA = ('<div class="cta"><p>Prüfen Sie jetzt Ihre eigene Abrechnung.<small>Kostenlos, in 5 Minuten, ohne Upload.</small></p>'
       '<a class="btn big" href="/#pruefen">Abrechnung prüfen</a></div>')

def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(DIST, "assets"))

    # Startseite
    home_ld = [
        {"@context": "https://schema.org", "@graph": [
            ORG,
            {"@type": "WebSite", "@id": SITE_URL + "/#site", "url": SITE_URL + "/", "name": BRAND, "inLanguage": "de-DE", "publisher": {"@id": SITE_URL + "/#org"}},
            {"@type": "WebApplication", "name": f"{BRAND} – Nebenkostenabrechnung prüfen", "url": SITE_URL + "/",
             "applicationCategory": "FinanceApplication", "operatingSystem": "Alle (Browser)", "inLanguage": "de-DE",
             "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
             "description": "Kostenloser Online-Check für die Nebenkostenabrechnung: prüft Fristen, nicht umlagefähige Kosten, Heizkosten-Kürzungsrechte und vergleicht mit dem Betriebskostenspiegel. Erstellt einen Widerspruchsbrief."}]},
        faq_ld([(q, a) for q, a in HOME_FAQ]),
    ]
    page("/", "Nebenkostenabrechnung prüfen – kostenlos & ohne Upload",
         "Nebenkostenabrechnung kostenlos prüfen: Fristen, nicht umlagefähige Kosten, Heizkosten-Kürzung. Mit fertigem Widerspruchsbrief. Ihre Daten bleiben im Browser.",
         HOME_BODY.replace("{{FAQ}}", faq_html(HOME_FAQ)), home_ld, script=True)

    # Ratgeber-Seiten
    arts = [p for p in PAGES if p.get("article")]
    for p in PAGES:
        items = [("Startseite", "/")]
        if p.get("article"): items.append(("Ratgeber", "/ratgeber/"))
        items.append((p["crumb"], p["path"]))
        ld = [{"@context": "https://schema.org", "@graph": [ORG, crumbs(items)]}]
        if p.get("article"):
            ld[0]["@graph"].append({"@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": "de-DE",
                                    "datePublished": p.get("published", TODAY), "dateModified": TODAY,
                                    "author": {"@id": SITE_URL + "/#org"}, "publisher": {"@id": SITE_URL + "/#org"},
                                    "mainEntityOfPage": SITE_URL + p["path"], "image": SITE_URL + "/assets/og.png"})
        if p.get("faq"): ld.append(faq_ld(p["faq"]))
        bc = " › ".join(f'<a href="{u}">{html.escape(n)}</a>' if i < len(items) - 1 else html.escape(n) for i, (n, u) in enumerate(items))
        meta = f'<p class="meta">Aktualisiert am {datetime.date.today().strftime("%d.%m.%Y")} · Lesezeit ca.&nbsp;{p.get("read", 5)}&nbsp;Minuten</p>' if p.get("article") else ""
        related = ""
        if p.get("article"):
            rel = [a for a in arts if a["path"] != p["path"]][:4]
            related = "<h2>Weiterlesen</h2><ul>" + "".join(f'<li><a href="{a["path"]}">{html.escape(a["h1"])}</a></li>' for a in rel) + "</ul>"
        cls = "prose hub" if p["path"] == "/ratgeber/" else ("prose art" if p.get("article") else "prose plain")
        body = (f'<div class="wrap {cls}"><nav class="crumbs" aria-label="Brotkrumen">{bc}</nav>'
                f'<article><h1>{shy(html.escape(p["h1"]))}</h1>{meta}{p["body"]}'
                + (("<h2>Häufige Fragen</h2>" + faq_html(p["faq"])) if p.get("faq") else "")
                + (CTA if p.get("article") else "") + (p.get("sources", "")) + related + '</article>'
                + (RAND if p.get("article") else "") + '</div>')
        if p["path"] == "/ratgeber/":
            # Übersicht als Inhaltsverzeichnis statt Karten
            body = body.replace("{{LIST}}", '<ol class="toc">' + "".join(
                f'<li><div><h2><a href="{a["path"]}">{shy(html.escape(a["h1"]))}</a></h2><p>{html.escape(a["desc"])}</p></div>'
                f'<span class="min">{a.get("read", 5)}&nbsp;Min. Lesezeit</span></li>' for a in arts) + '</ol>')
        page(p["path"], p["title"], p["desc"], body, ld, "article" if p.get("article") else "website", noindex=bool(p.get("noindex")))

    page("/404.html", "Seite nicht gefunden | Kostenlupe", "Diese Seite gibt es nicht.",
         '<div class="wrap prose plain"><h1>Seite nicht gefunden</h1><p>Die Adresse existiert nicht (mehr). '
         '<a href="/">Zur Startseite und zum kostenlosen Nebenkosten-Check</a>.</p></div>', [], noindex=True)

    # sitemap, robots, CNAME, .nojekyll
    urls = ["/"] + [p["path"] for p in PAGES if not p.get("noindex")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{SITE_URL}{u}</loc><lastmod>{TODAY}</lastmod></url>")
    sm.append("</urlset>")
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))
    open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nDisallow: /assets/concepts/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(DIST, ".nojekyll"), "w").write("")
    host = SITE_URL.split("://", 1)[1]
    if not host.endswith("github.io"):
        open(os.path.join(DIST, "CNAME"), "w").write(host + "\n")
    # llms.txt hilft KI-Suchmaschinen, die Seite einzuordnen
    llms = [f"# {BRAND}", "", "> Kostenloser deutscher Online-Check für Nebenkostenabrechnungen (Betriebskostenabrechnungen) von Mietwohnungen. "
            "Prüft Abrechnungs- und Einwendungsfrist, nicht umlagefähige Kosten, Kabel-TV seit 1.7.2024, CO₂-Kostenaufteilung, Kürzungsrechte nach HeizkostenV "
            "und vergleicht mit dem Betriebskostenspiegel des Deutschen Mieterbunds. Erstellt einen Widerspruchsbrief. Alle Daten bleiben im Browser.", "",
            "## Seiten", f"- [Nebenkosten-Check]({SITE_URL}/): das Prüf-Tool"]
    llms += [f"- [{p['h1']}]({SITE_URL}{p['path']}): {p['desc']}" for p in arts]
    open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8").write("\n".join(llms) + "\n")
    print("Gebaut:", len(urls), "URLs für", SITE_URL)

if __name__ == "__main__":
    build()
