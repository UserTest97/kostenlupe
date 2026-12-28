# Kostenlupe – Nebenkostenabrechnung kostenlos prüfen

Statische Website (HTML/CSS/JS, kein Server, keine Datenbank). Das Prüf-Tool läuft komplett im Browser.

## Bauen
```
SITE_URL=https://DEIN-NAME.github.io/kostenlupe python3 build.py   # oder eigene Domain
```
Ergebnis liegt in `dist/`. Deutsche Inhalte stehen in `pages.py`, die englische Startseite und die Ratgeber unter `/en/` in `pages_en.py`. Beide Sprachen verwenden `src/assets/app.js` für die Prüfung und den deutschen Brief. Die Befundtexte stehen in `src/assets/finding-messages.js`.

Optional: `GSC_VERIFICATION=...` (Google Search Console) und `BING_VERIFICATION=...` als Umgebungsvariablen.

## Online stellen (GitHub Pages)
1. Neues öffentliches Repo `kostenlupe` anlegen und diesen Ordner pushen.
2. Settings → Pages → Source: „GitHub Actions“. Der Workflow `.github/workflows/pages.yml` baut und veröffentlicht bei jedem Push.
3. Im Workflow `SITE_URL` auf die echte Adresse setzen.
4. **Vor dem Livegang `/impressum/` und `/datenschutz/` in `pages.py` ausfüllen** (Pflicht in Deutschland, sobald die Seite Geld verdienen soll).

## Nach dem Livegang
- Google Search Console + Bing Webmaster Tools: Seite hinzufügen, `sitemap.xml` einreichen.
- Danach die Verzeichnis-Einträge aus `LISTING.md`.
