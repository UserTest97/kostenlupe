# Leitfaden: Wie man gute Web-Templates baut

Grundlage: Analyse von supply.madebyoversight.com (30.11.2026), mit Werten aus dem laufenden Browser ausgelesen. Übernommen wird das **System**, nicht die Marke (kein Orange, kein Logo, keine Schrift „Tasa Orbiter“, keine Texte).

## 1. Alles läuft über Design-Tokens
Die Seite definiert ca. 45 CSS-Variablen in `:root` und benutzt fast nur diese. Deshalb wirkt alles wie aus einem Guss.

| Gruppe | Variablen (Beispielwerte) |
|---|---|
| Fläche | `--canvas #ececeb`, `--surface #fff`, `--surface-sunken #f3f3f2`, `--surface-hover #f4f4f3`, `--stage-dark #1c1c1c` |
| Text | `--text #111`, `--text-secondary #5c5c5c`, `--text-tertiary #6b6b6b` |
| Linien | `--line #e6e6e4`, `--line-strong #d4d4d1` |
| Akzent | `--accent`, `--accent-hover`, `--accent-ink`, `--accent-line`, `--accent-wash` |
| Status | Paare aus *-ink* (Schrift) und *-wash* (Hintergrund) für success, warn, danger |
| Radien | `--r-sm 12px`, `--r-card 18px`, `--r-panel 20px`, `--r-shell 26px` |
| Schatten | `--shadow-shell`, `--shadow-raised`, `--shadow-dark` |
| Schrift | `--font-body` (Inter), `--font-heading` (eigene Display-Grotesk) |

**Regel:** Jede Farbe kommt als Paar (Schrift + heller Hintergrund). Nie reines Schwarz auf reinem Weiß als Fläche, sondern #111 auf warmem Grau.

## 2. Tiefe statt Rahmen
- Hintergrund ist ein **warmes Hellgrau** mit feinem **Rauschen** (SVG-feTurbulence, ca. 9 % Deckkraft). Das wirkt wie Papier statt wie ein leerer Bildschirm.
- Inhalte liegen auf **weißen, schwebenden Panels** mit großem Radius (26 px).
- Schatten sind **mehrschichtig und sehr weich**: 1 px Haarlinie + kleiner Kontaktschatten + großer, weit nach unten gezogener Schatten mit negativem Spread.
  `0 0 0 1px #00000009, 0 1px 2px #0000000a, 0 24px 48px -28px #00000038`
- Hinter dem Hero sitzt ein **weich verschwommener Farbschimmer** in der Akzentfarbe.

## 3. Buttons zum Anfassen
- Komplett **pillenförmig**.
- Primär: dunkel (#111), mit **innerer Lichtkante** oben (`inset 0 1px 0 rgba(255,255,255,.14)`), dunkler Kante unten, Schlagschatten **und** einem farbigen Glühen in der Akzentfarbe darunter.
- Sekundär: weiß, mit 1-px-Ring statt Rahmen und denselben weichen Schatten.
- Kleine UI-Schrift (12–14 px, Gewicht 500).

## 4. Typografie
- Fließtext Inter 16/24.
- Überschriften in einer **zweiten Display-Schrift**, Gewicht **500 statt fett**, **leicht negativer Buchstabenabstand** (ca. −1,5 %): H1 38 px, H2 24 px.
- UI-Elemente bewusst klein (11–13,5 px). Der Kontrast zwischen großer Überschrift und kleiner Bedienschrift erzeugt den „Premium“-Eindruck.
- H1 mit **Tonverlauf**: obere Zeile grau, untere schwarz, damit das Auge zum Kernversprechen springt.

## 5. Texte
- Kurze Aussagesätze, normale Groß-/Kleinschreibung, **Punkt am Ende**: „Premium website templates for every way you build.“
- **Zahlen als Beweis** direkt unter dem Button: „196 templates · 70 interactive sections · 41 free to copy“.
- Funktionale Labels: „Preview“, „Details“, „Get prompt + code“.
- Ein Abschluss-Band in Dunkel mit einem Satz und einem Button.

## 6. Seitenaufbau
1. Skip-Link (Barrierefreiheit)
2. Navigation (hier als Seitenleiste)
3. Hero: Badge → Laufband mit Aktions-Chips → H1 → Unterzeile → 2 Buttons → Zahlenzeile
4. Raster mit Karten (Vorschaubild, Badge, Titel, Kategorie, Aktion)
5. Upsell-Panel
6. Feature-Block mit Video auf dunkler Bühne
7. Abschluss-CTA
8. Schlichter Footer

## 7. Karten
Vorschaubild mit Radius, kleines Badge oben links („Free“, „Pro“, „AI-ready“), darunter Titel fett + Kategorie grau in 13 px, rechts kleine Aktions-Icons. Aktions-Button in voller Breite unter der Karte.

## 8. Checkliste für jedes neue Template
- [ ] Tokens zuerst definieren, danach erst Komponenten
- [ ] Warmer Canvas + Grain, weiße Panels mit großem Radius
- [ ] Mehrschichtige, weiche Schatten statt harter Rahmen
- [ ] Zwei Schriften: Display (500, enges Tracking) + Inter
- [ ] Pillen-Buttons mit Lichtkante und farbigem Glühen
- [ ] Kurze Headlines mit Punkt, Zahlenbeweis unter dem CTA
- [ ] Jede Statusfarbe als ink/wash-Paar
- [ ] Mobil prüfen (390 px), Fokus-Rahmen sichtbar, `prefers-reduced-motion` beachten
- [ ] Schriften selbst hosten (DSGVO), keine Google-Fonts-Einbindung

## Nicht übernehmen
Die Seite lädt ein Cookie-Banner für Analytics und Session-Replay. Für eine deutsche Verbraucher-Seite ist es besser, ganz ohne Tracking auszukommen. Dann braucht man auch kein Banner.
