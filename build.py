#!/usr/bin/env python3
"""Baut die statische Seite nach dist/. SITE_URL anpassen, sobald die Adresse feststeht:
   SITE_URL=https://www.deine-domain.de python3 build.py"""
import os, json, shutil, datetime, html
import pages_en
from pages import PAGES, HOME_BODY, HOME_FAQ

SITE_URL = os.environ.get("SITE_URL", "https://kostenlupe.com").rstrip("/")
BRAND = "Kostenlupe"
# Pfad-Präfix, falls die Seite unter einem Unterordner liegt (z. B. name.github.io/kostenlupe)
PREFIX = "/" + SITE_URL.split("://", 1)[1].split("/", 1)[1] if "/" in SITE_URL.split("://", 1)[1] else ""
# Last significant change to each checker (including its shared calculation logic).
HOME_MODIFIED = {"/": "2026-12-28", "/en/": "2026-12-28"}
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

# Only actual translations are alternates. The legal notices and 404 are German-only.
EN_ROUTES = {"/": "/en/", **{p["source"]: p["path"] for p in pages_en.PAGES}}
DE_ROUTES = {en: de for de, en in EN_ROUTES.items()}

def alternates(path):
    de = DE_ROUTES.get(path, path)
    if de in EN_ROUTES:
        return (("de-DE", de), ("en", EN_ROUTES[de]), ("x-default", de))
    return ()

def head(title, desc, path, jsonld, og_type="website", noindex=False):
    url = SITE_URL + path
    og_locale = "en_GB" if path in DE_ROUTES else "de_DE"
    meta = [
        f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
        f'<title>{html.escape(title)}</title>',
        f'<meta name="description" content="{html.escape(desc)}">',
        f'<link rel="canonical" href="{url}">',
        ('<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'),
        *(f'<link rel="alternate" hreflang="{lang}" href="{SITE_URL}{route}">' for lang, route in alternates(path)),
        f'<meta property="og:type" content="{og_type}"><meta property="og:locale" content="{og_locale}">',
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

def header(path):
    en = path in DE_ROUTES
    home = "/en/" if en else "/"
    items = [("/en/guides/", "Guides", ""), ("/en/objection-letter/", "Sample letter", "hide-s"),
             ("/en/#check", "Check now", "btn ghost sm")] if en else NAV
    nav = "".join(f'<a href="{h}" class="{c}">{t}</a>' for h, t, c in items)
    other = DE_ROUTES[path] if en else EN_ROUTES.get(path, "/en/")
    language, label = ("de", "Deutsch") if en else ("en", "English")
    switch = f'<a class="lang-switch" lang="{language}" hreflang="{language}" href="{other}">{label}</a>'
    skip = "Skip to content" if en else "Zum Inhalt"
    home_label = "home" if en else "Startseite"
    return (f'<a class="skip" href="#main">{skip}</a><header class="site-head"><div class="wrap">'
            f'<a class="logo" href="{home}" aria-label="{BRAND} {home_label}">{LOGO}{BRAND}</a>'
            f'<nav class="nav">{nav}{switch}</nav></div></header>')

def footer(en):
    pages = pages_en.PAGES if en else PAGES
    links = "".join(f'<li><a href="{p["path"]}">{p["nav"]}</a></li>' for p in pages if p.get("nav"))
    home = "/en/" if en else "/"
    intro = ("Free service charge check. Your entries stay in your browser." if en else
             "Kostenloser Check für Ihre Nebenkostenabrechnung. Ihre Angaben bleiben in Ihrem Browser – nichts wird hochgeladen.")
    notice = ("This checker provides general information only. For legal advice, contact a local tenants’ association." if en else
              "Allgemeine Informationen, keine Rechtsberatung. Bei Streit hilft der örtliche Mieterverein.")
    return (f'<footer class="site-foot"><div class="wrap"><div><a class="logo" href="{home}">{LOGO}{BRAND}</a>'
            f'<p>{intro}</p><p class="note">{notice}</p></div>'
            f'<div><h4>{"Guides" if en else "Ratgeber"}</h4><ul>{links}</ul></div>'
            f'<div><h4>{"Legal information" if en else "Rechtliches"}</h4><ul>'
            f'<li><a href="/impressum/">{"Legal notice (German)" if en else "Impressum"}</a></li>'
            f'<li><a href="/datenschutz/">{"Privacy policy (German)" if en else "Datenschutz"}</a></li></ul></div>'
            '</div></footer>')

ORG = {"@type": "Organization", "@id": SITE_URL + "/#org", "name": BRAND, "url": SITE_URL + "/",
       "logo": SITE_URL + "/assets/icon-512.png"}

def page(path, title, desc, body, jsonld, og_type="website", script=False, noindex=False):
    en = path in DE_ROUTES
    lang = "en" if en else "de"
    out = ["<!doctype html>", f'<html lang="{lang}">', "<head>", head(title, desc, path, jsonld, og_type, noindex), "</head>", "<body>",
           header(path), f'<main id="main">{body}</main>', footer(en)]
    if script:
        out.extend(f'<script src="/assets/{asset}.js" defer></script>' for asset in ("finding-messages", "app"))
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

def build_guides(en, pages):
    home, hub = ("/en/", "/en/guides/") if en else ("/", "/ratgeber/")
    guides_label = "Guides" if en else "Ratgeber"
    sources_by_path = {p["path"]: p.get("sources", "") for p in PAGES}
    cta = ('<div class="cta"><p>Check your own statement.<small>Free · About 5 minutes · No upload</small></p>'
           '<a class="btn big" href="/en/#check">Check my statement</a></div>') if en else CTA
    aside = ('<aside class="rand bon"><p class="c t">*** KOSTENLUPE ***</p><hr>'
             '<p class="ask">Have your statement handy?</p>'
             '<div class="ln"><span>Time</span><b>5 min</b></div><div class="ln"><span>Price</span><b>€0.00</b></div>'
             '<div class="ln"><span>Upload</span><b>None</b></div><a class="btn" href="/en/#check">Check it now</a></aside>') if en else RAND
    arts = [p for p in pages if p.get("article")]
    for p in pages:
        items = [("Home" if en else "Startseite", home)]
        if p.get("article"): items.append((guides_label, hub))
        items.append((p["crumb"], p["path"]))
        ld = [{"@context": "https://schema.org", "@graph": [ORG, crumbs(items)]}]
        if p.get("article"):
            ld[0]["@graph"].append({"@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": "en" if en else "de-DE",
                                    "datePublished": p["published"], "dateModified": p["modified"],
                                    "author": {"@id": SITE_URL + "/#org"}, "publisher": {"@id": SITE_URL + "/#org"},
                                    "mainEntityOfPage": SITE_URL + p["path"], "image": SITE_URL + "/assets/og.png"})
        if p.get("faq"): ld.append(faq_ld(p["faq"]))
        bc = " › ".join(f'<a href="{u}">{html.escape(n)}</a>' if i < len(items) - 1 else html.escape(n) for i, (n, u) in enumerate(items))
        meta = ""
        if p.get("article"):
            modified = datetime.date.fromisoformat(p["modified"])
            date_text = modified.isoformat() if en else modified.strftime("%d.%m.%Y")
            label = "Updated" if en else "Aktualisiert am"
            reading = f'{p["read"]} min read' if en else f'Lesezeit ca. {p["read"]} Minuten'
            meta = f'<p class="meta">{label} <time datetime="{modified}">{date_text}</time> · {reading}</p>'
        sources = sources_by_path.get(p.get("source", p["path"]), "")
        if en and sources:
            sources = sources.replace("<h2>Quellen</h2>", "<h2>Sources (in German)</h2>").replace('<ul class="sources">', '<ul class="sources" lang="de">')
        related = ""
        if p.get("article"):
            rel = [a for a in arts if a["path"] != p["path"]][:4]
            related = ("<h2>Related guides</h2><ul>" if en else "<h2>Weiterlesen</h2><ul>") + "".join(f'<li><a href="{a["path"]}">{html.escape(a["h1"])}</a></li>' for a in rel) + "</ul>"
        cls = "prose hub" if p["path"] == hub else ("prose art" if p.get("article") else "prose plain")
        breadcrumb_label = "Breadcrumb" if en else "Brotkrumen"
        read_label = "min read" if en else "Min. Lesezeit"
        faq_title = "Common questions" if en else "Häufige Fragen"
        body = (f'<div class="wrap {cls}"><nav class="crumbs" aria-label="{breadcrumb_label}">{bc}</nav>'
                f'<article><h1>{shy(html.escape(p["h1"]))}</h1>{meta}{p["body"]}'
                + ((f"<h2>{faq_title}</h2>" + faq_html(p["faq"])) if p.get("faq") else "")
                + (cta if p.get("article") else "") + sources + related + '</article>'
                + (aside if p.get("article") else "") + '</div>')
        if p["path"] == hub:
            # Übersicht als Inhaltsverzeichnis statt Karten
            body = body.replace("{{LIST}}", '<ol class="toc">' + "".join(
                f'<li><div><h2><a href="{a["path"]}">{shy(html.escape(a["h1"]))}</a></h2><p>{html.escape(a["desc"])}</p></div>'
                f'<span class="min">{a.get("read", 5)}&nbsp;{read_label}</span></li>' for a in arts) + '</ol>')
        page(p["path"], p["title"], p["desc"], body, ld, "article" if p.get("article") else "website", noindex=bool(p.get("noindex")))


def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(DIST, "assets"))

    for en in (False, True):
        home = "/en/" if en else "/"
        lang = "en" if en else "de-DE"
        title = ("Check your German service charge statement for free" if en else
                 "Nebenkostenabrechnung prüfen – kostenlos & ohne Upload")
        desc = ("Check your German service charge statement for missed deadlines, landlord costs and heating deductions. Prepare a German objection letter in your browser." if en else
                "Nebenkostenabrechnung kostenlos prüfen: Fristen, nicht umlagefähige Kosten, Heizkosten-Kürzung. Mit fertigem Widerspruchsbrief. Ihre Daten bleiben im Browser.")
        body, faq = (pages_en.HOME_BODY, pages_en.HOME_FAQ) if en else (HOME_BODY, HOME_FAQ)
        home_ld = [{"@context": "https://schema.org", "@graph": [
            ORG,
            {"@type": "WebSite", "@id": SITE_URL + "/#site", "url": SITE_URL + "/", "name": BRAND,
             "inLanguage": ["de-DE", "en"], "publisher": {"@id": ORG["@id"]}},
            {"@type": "WebApplication", "name": f"{BRAND} – {title}", "url": SITE_URL + home,
             "applicationCategory": "FinanceApplication", "operatingSystem": "Web browser" if en else "Alle (Browser)",
             "inLanguage": lang, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
             "description": desc}]}, faq_ld(faq)]
        page(home, title, desc, body.replace("{{FAQ}}", faq_html(faq)), home_ld, script=True)

    for en, pages in ((False, PAGES), (True, pages_en.PAGES)):
        build_guides(en, pages)

    page("/404.html", "Seite nicht gefunden | Kostenlupe", "Diese Seite gibt es nicht.",
         '<div class="wrap prose plain"><h1>Seite nicht gefunden</h1><p>Die Adresse existiert nicht (mehr). '
         '<a href="/">Zur Startseite und zum kostenlosen Nebenkosten-Check</a>.</p></div>', [], noindex=True)

    # sitemap, robots, CNAME, .nojekyll
    urls = {**HOME_MODIFIED, **{p["path"]: p["modified"] for p in PAGES + pages_en.PAGES if not p.get("noindex")}}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, modified in urls.items():
        sm.append(f"<url><loc>{html.escape(SITE_URL + u)}</loc><lastmod>{modified}</lastmod>")
        for lang, route in alternates(u):
            sm.append(f'<xhtml:link rel="alternate" hreflang="{lang}" href="{html.escape(SITE_URL + route)}"/>')
        sm.append("</url>")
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
    llms += [f"- [{p['h1']}]({SITE_URL}{p['path']}): {p['desc']}" for p in PAGES if p.get("article")]
    open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8").write("\n".join(llms) + "\n")
    print("Gebaut:", len(urls), "URLs für", SITE_URL)

if __name__ == "__main__":
    build()
