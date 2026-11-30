# Auftrag 2: Kostenlupe braucht ein eigenständiges Design – kein KI-Einheitslook

Lies zuerst build.py, pages.py, src/assets/style.css und src/assets/app.js. TEMPLATE-LEITFADEN.md darfst du lesen, aber er ist NICHT mehr die Vorlage.

## Das Problem
Die Seite sieht aus wie jede zweite KI-generierte Landingpage. Der Inhaber sagt: „sieht zu sehr aus wie jede andere Seite“. Genau diese Muster machen den Einheitslook aus und sind ab jetzt verboten:
- cremefarbener/warmgrauer Hintergrund mit weißen, stark abgerundeten Karten und weichen Schatten
- Pillen-Buttons, Pillen-Etikett („Eyebrow“) über der Überschrift mit Punkt davor
- Hero links Text, rechts eine schwebende „Produktkarte“ mit KPI-Kacheln
- Zahlenzeile unter dem Button („9 Fragen · 14 Werte · 0 Uploads“)
- Vier gleich große Feature-Karten nebeneinander, FAQ-Akkordeon, dunkles CTA-Band am Ende
- Verlaufs-Glows, Grain als Selbstzweck, Inter/Bricolage-Grotesk-Kombination
- Überall gleiche Abstände und gleiche Radien, nichts traut sich etwas

## Das Ziel
Ein modernes, unverwechselbares Design, das aus dem THEMA kommt, nicht aus einem SaaS-Baukasten. Jemand soll einen Screenshot sehen und sofort wissen: das ist Kostenlupe. Es geht um Mieter, die Papierabrechnungen voller Zahlen bekommen, um Fristen, Paragrafen, Nachzahlungen, um das Gefühl „da stimmt doch was nicht“. Das Design darf Haltung haben.

Denkrichtungen (nur Anregungen, du darfst etwas Besseres finden):
- **Rotstift:** Die Seite wirkt wie eine echte Abrechnung auf Papier, die jemand mit Rotstift korrigiert: durchgestrichene Posten, Kreise, handschriftliche Randnotizen, ein Prüfstempel. Tabellarische Zahlen, Schreibmaschinen-/Mono-Schrift für Beträge, Serifen-Display.
- **Amtlich-brutalistisch:** Strenges Raster, harte Linien, keine Rundungen, sehr große Typografie, Schwarz/Papierweiß plus eine Signalfarbe, Beträge riesig gesetzt.
- **Kassenbon:** Ergebnisse wie ein Beleg ausgedruckt, Punktlinien, „ZU VIEL BERECHNET“, Summenstriche.

## Vorgehen
1. **Drei Konzepte als echte Mini-Seiten:** Lege src/assets/concepts/a.html, b.html, c.html an – jeweils nur Kopfbereich + Hero + ein Ausschnitt des Formulars bzw. Ergebnisses, eigenständiges HTML mit eigenem <style>, Schriften per relativem Pfad ../fonts/… . Die drei müssen sich grundlegend unterscheiden (Typografie, Farbe, Raster, Formensprache), nicht nur in der Farbe. `build`, dann jedes Konzept per screenshot bei 1280 px und 390 px ansehen.
2. **Ehrlich bewerten:** Für jedes Konzept kurz: Wie eigenständig wirkt es? Versteht ein Mieter in 5 Sekunden, was die Seite tut? Wirkt es vertrauenswürdig genug, um eine Nachzahlung zu verweigern? Funktioniert es mobil? Schreib die Bewertung in src/assets/concepts/BEWERTUNG.md.
3. **Das stärkste Konzept auf die ganze Seite übertragen:** Startseite mit Prüf-Tool, Ergebnisansicht, Brief, alle Ratgeber-Seiten, Footer. Das System muss durchgehend tragen, auch beim Formular und bei den Ergebnis-Karten (die Fehler-Befunde sind die perfekte Bühne für das Konzept).
4. Prüfen (Desktop 1280 und 390 px; Startseite, Formular, Ergebnis über „Beispiel laden“ → „Abrechnung prüfen“, ein Ratgeber-Artikel), kritisch ansehen, verbessern. Höchstens 3 Prüfrunden.

## Grenzen (unverändert wichtig)
- Funktion von app.js darf nicht kaputtgehen. Alle IDs und Klassen, die app.js und das Druck-CSS benutzen, bleiben erhalten: #cost-rows, .r-cat, .r-amt, .r-label, .hint, .icon-btn, .q, .seg, #findings, .finding.bad/.warn/.info/.ok, .tag, .save, .kpi, .bench, .bar i.hi/.vhi, #ergebnis, #letter-box, #no-letter, #brief, #print-letter, .print-only, .hidden, #example, #run, #reset, #add-row, #add-row-cat und alle Formular-IDs. Neue Elemente darf app.js nur über bestehende IDs ansprechen.
- SEO bleibt vollständig: Titel, Meta-Beschreibungen, JSON-LD, interne Links, Inhalt und Sinn der Überschriften (H1-Text der Startseite darf neu formuliert werden, muss aber „Nebenkostenabrechnung prüfen“ enthalten).
- Keine externen Anfragen zur Laufzeit (DSGVO). Nur Schriften aus src/assets/fonts/.
- Texte Deutsch, natürlich, ohne KI-Floskeln. Fakten und Zahlen in den Texten nicht verändern.
- Barrierefreiheit: Kontrast mind. 4,5:1 für Text, sichtbare Fokus-Rahmen, prefers-reduced-motion. Mobil ohne waagerechtes Scrollen, Formular gut bedienbar. Keine Wörter mitten im Wort trennen (bei langen Wörtern &shy; setzen).
- Details: nichts überlappt ungewollt, Zahlen und Einheiten bleiben zusammen, Handschrift-Elemente nur als Akzent und immer lesbar.

Am Ende: kurze Zusammenfassung – welches Konzept, warum, was geändert wurde, was noch schwach ist.
