# Auftrag für Claude Code (Fable): Redesign von Kostenlupe

Lies zuerst README.md, TEMPLATE-LEITFADEN.md, build.py, pages.py, src/assets/style.css und src/assets/app.js.
Bauen: `python build.py` (Ergebnis in dist/). Ansehen: `cd dist` und `python -m http.server 8765`, dann http://localhost:8765 öffnen.

## Ziel
Die Seite soll wie ein hochwertiges, durchdachtes Produkt aussehen statt wie ein Standard-Template. Grundlage ist das Design-SYSTEM aus TEMPLATE-LEITFADEN.md (Tokens, warmer Canvas mit Grain, weiße Panels mit großem Radius, weiche mehrschichtige Schatten, Pillen-Buttons mit Lichtkante und farbigem Glühen, Display-Schrift mit Gewicht 500 und engem Tracking, Zahlenzeile unter dem CTA, dunkles Abschluss-Band).

## Grenzen
- Eigene Marke behalten: Akzent bleibt grün (#0f6b57, daraus hover/ink/line/wash ableiten). Keine Farben, Texte, Logos oder Schriften von Oversight übernehmen.
- Keine externen Anfragen zur Laufzeit (DSGVO). Schriften nur selbst gehostet. Sie liegen schon bereit: src/assets/fonts/inter.woff2 (Fließtext) und src/assets/fonts/bricolage.woff2 (Überschriften), beide OFL. Per @font-face einbinden, font-display: swap, Preload in build.py.
- app.js darf nicht kaputtgehen: alle IDs und Klassen, die app.js und das Druck-CSS benutzen, bleiben erhalten (#cost-rows, .r-cat, .r-amt, .r-label, .hint, .icon-btn, .q, .seg, #findings, .finding.bad/.warn/.info/.ok, .tag, .save, .kpi, .bench, .bar i.hi/.vhi, #ergebnis, #letter-box, #no-letter, #brief, #print-letter, .print-only, .hidden und alle Formular-IDs).
- SEO bleibt vollständig: Titel, Meta, JSON-LD, interne Links, Sinn der Überschriften.
- Alle Texte Deutsch, natürlich, keine KI-Floskeln. Überschriften in normaler Schreibweise.
- Barrierefreiheit: Kontrast mind. 4,5:1, sichtbare Fokus-Rahmen, prefers-reduced-motion beachten. Mobil (390 px) ohne waagerechtes Scrollen.
- Details: keine harten Kanten, einheitliche Radien, nichts ungewollt durchsichtig, kein greller Glow.

## Ablauf
Umsetzen, bauen, im Browser prüfen (Desktop und 390 px; Startseite, Formular, Ergebnis mit „Beispiel laden“ → „Abrechnung prüfen“, ein Ratgeber-Artikel). Kritisch ansehen wie ein pingeliger Designer und wie ein Mieter, der die Seite nicht kennt. Fehler beheben. Höchstens 3 Prüfrunden, dann kurz zusammenfassen, was geändert wurde und was noch schwach ist.
