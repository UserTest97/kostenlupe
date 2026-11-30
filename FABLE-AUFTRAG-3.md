# Auftrag 3: Konzept C (Kassenbon) auf die ganze Seite übertragen

Lies zuerst src/assets/concepts/c.html (die Vorlage), src/assets/concepts/BEWERTUNG.md, build.py, pages.py, src/assets/style.css und src/assets/app.js.

## Entscheidung des Inhabers
Der Inhaber hat sich für **Konzept C – Kassenbon** entschieden: „Finde das sehr gut, hebt sich direkt von der Masse ab.“ Das aktuelle Rotstift-Design wird vollständig durch C ersetzt. Behalte den Charakter von c.html genau bei: nachtblauer Hintergrund, weißer, leicht schräg liegender Bon mit Zackenrand-Gefühl, Space Mono für Bon und UI, Archivo 800/900 für große Überschriften, Pink als Signalfarbe, Punktlinien zwischen Posten und Betrag, „ZU VIEL BERECHNET“-Kasten, Barcode, „Vielen Dank fürs Nachrechnen.“, H1 „Nebenkostenabrechnung prüfen. Hier ist die Quittung.“

## Deine eigenen Bedenken aus BEWERTUNG.md – jetzt lösen statt verwerfen
1. **Lesbarkeit langer Texte:** Monospace nur für Bon-Elemente, Beträge, Labels, Buttons und kurze UI-Texte. Fließtext (Ratgeber-Artikel, Erklärungen in den Befunden, FAQ-Antworten) in Archivo 400, 17–18 px, Zeilenlänge max. ca. 70 Zeichen.
2. **Vertrauen/Seriosität:** Der Witz bleibt im Hero und im Ergebnis. Ratgeber-Artikel bekommen eine ruhige, sehr gut lesbare Variante desselben Systems (z. B. heller Papier-/Bon-Hintergrund für den Lesebereich, Navy als Rahmen/Kopf), Paragrafen und Quellen klar sichtbar. Keine Witze in Rechtstexten.
3. **Ungenutzte Fläche am Desktop:** Raster bewusst nutzen; der Bon darf groß sein, Formular und Ergebnis zweispaltig, wo es hilft.
4. **„Fintech-Startup“-Gefahr:** Keine Verläufe, keine Glows, keine abgerundeten Karten, keine Pillen. Harte Kanten, Perforations-/Abrisskanten, Punktlinien, Summenstriche, Stempel-/Druckerästhetik.

## Wo der Bon überall trägt
- **Hero:** Bon wie in c.html. Zahlen müssen exakt zum Beispiel passen (Ersparnis 229,81 €, 861,70 € → 631,89 €). Kein festes Datum für die Widerspruchsfrist auf dem Bon (das Beispiel-Datum ändert sich) – stattdessen „Widerspruch: 12 Monate ab Zugang · § 556 Abs. 3 BGB“.
- **Formular (3 Abschnitte):** wie ein Eingabe-Beleg; Abschnittsnummern im Bon-Stil („POS. 1/3“), Eingabefelder klar erkennbar (sichtbare Fläche/Unterstrich, gut fokussierbar).
- **Ergebnis:** Der Prüfbericht wird als langer Bon gedruckt: KPI oben („ZU VIEL BERECHNET“), jeder Befund als Bon-Position mit Betrag rechts (negativ in Pink), Erklärung darunter gut lesbar, Vergleichstabelle als Bon-Tabelle, Summe mit Doppelstrich. Status-Farben: Fehler = Pink, Nachprüfen = Gelb/Amber, Info = hell/neutral, OK = grün – auf Navy und auf Weiß kontrastsicher.
- **Brief:** Brieftext auf weißem „Papier“, Buttons im Bon-Stil.
- **Ratgeber, FAQ, Footer, 404:** im System, aber ruhig (siehe Punkt 2).
- Logo-Zeichen aus c.html übernehmen (auch favicon.svg anpassen).

## Grenzen (unverändert)
- Funktion von app.js darf nicht kaputtgehen. Alle IDs und Klassen, die app.js und das Druck-CSS benutzen, bleiben: #cost-rows, .r-cat, .r-amt, .r-label, .hint, .icon-btn, .q, .seg, #findings, .finding.bad/.warn/.info/.ok, .tag, .save, .kpi, .bench, .bar i.hi/.vhi, #ergebnis, #letter-box, #no-letter, #brief, #print-letter, .print-only, .hidden, #example, #run, #reset, #add-row, #add-row-cat, #example-hero (falls vorhanden) und alle Formular-IDs.
- SEO bleibt vollständig: Titel, Meta-Beschreibungen, JSON-LD, interne Links, Sinn der Überschriften. Die H1 der Startseite muss „Nebenkostenabrechnung prüfen“ enthalten.
- Keine externen Anfragen (DSGVO). Nur Schriften aus src/assets/fonts/ (Space Mono, Archivo vorhanden). Preload nur für genutzte Schriften.
- Texte Deutsch, natürlich, ohne KI-Floskeln. Fakten und Zahlen in den Texten nicht verändern.
- Barrierefreiheit: Kontrast mind. 4,5:1 (auch Pink auf Navy und Weiß auf Pink prüfen!), sichtbare Fokus-Rahmen, prefers-reduced-motion. Versalien nur für kurze Labels.
- Mobil (320–390 px): kein waagerechtes Scrollen, lange Wörter mit &shy; bzw. hyphens trennen, der schräge Bon darf nicht über den Rand ragen, nichts überdeckt Text (auch Stempel/Barcode nicht).
- Konzeptseiten in src/assets/concepts/ nicht löschen.

## Ablauf
Umsetzen, bauen, prüfen: 1280 px und 390 px, Startseite, Formular, Ergebnis über „Beispiel laden“ → „Abrechnung prüfen“, Brief, ein Ratgeber-Artikel. Konsole muss fehlerfrei sein. Kritisch ansehen wie ein pingeliger Designer und wie ein Mieter, der die Seite nicht kennt. Höchstens 3 Prüfrunden. Am Ende kurze Zusammenfassung: was geändert wurde, was noch schwach ist.
