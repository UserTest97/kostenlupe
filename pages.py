# -*- coding: utf-8 -*-
"""Inhalte der Seite. Texte frei bearbeitbar; danach build.py ausführen."""

def seg(name, opts=(("ja", "Ja"), ("nein", "Nein"), ("unklar", "Weiß nicht"))):
    out = '<div class="seg" role="radiogroup">'
    for v, t in opts:
        i = f"{name}-{v}"
        chk = " checked" if v == "unklar" else ""
        out += f'<input type="radio" name="{name}" id="{i}" value="{v}"{chk}><label for="{i}">{t}</label>'
    return out + "</div>"

def qrow(name, text, small=""):
    s = f"<small>{small}</small>" if small else ""
    return f'<div class="q"><p>{text}{s}</p>{seg(name)}</div>'

HOME_FAQ = [
    ("Wie oft ist eine Nebenkostenabrechnung falsch?",
     "Fehler sind häufig. Typisch sind nicht umlagefähige Posten wie Verwaltung oder Reparaturen, falsche Verteilerschlüssel, Kabel-TV-Gebühren nach dem 30.06.2024 und fehlende CO₂-Angaben in der Heizkostenabrechnung. Eine Prüfung lohnt sich vor allem bei hohen Nachzahlungen."),
    ("Ist der Check wirklich kostenlos? Wo ist der Haken?",
     "Der Check ist kostenlos und ohne Anmeldung. Sie laden nichts hoch: Alle Berechnungen laufen in Ihrem Browser, Ihre Angaben verlassen Ihr Gerät nicht."),
    ("Wie lange habe ich Zeit, der Abrechnung zu widersprechen?",
     "Zwölf Monate ab Zugang der Abrechnung (§ 556 Abs. 3 Satz 5 BGB). Danach sind Einwendungen grundsätzlich ausgeschlossen, außer Sie haben die Verspätung nicht zu vertreten. Der Check zeigt das rechnerische Fristende."),
    ("Muss ich eine Nachzahlung trotzdem erst einmal zahlen?",
     "Das hängt vom Einzelfall ab. Formelle Fehler können die Fälligkeit beeinflussen. Verweigert der Vermieter eine berechtigte Belegeinsicht, kann ein vorübergehendes Leistungsverweigerungsrecht bestehen. Nach Ablauf der zwölfmonatigen Abrechnungsfrist ist eine Nachforderung grundsätzlich ausgeschlossen, außer der Vermieter hat die Verspätung nicht zu vertreten. Sie können unter ausdrücklichem Vorbehalt der Rückforderung zahlen. Lassen Sie sich vor dem Zurückhalten von Geld beraten."),
    ("Ersetzt das Tool einen Anwalt oder Mieterverein?",
     "Nein. Der Check zeigt typische Fehler und gibt allgemeine Informationen. Er ist keine Rechtsberatung. Bei größeren Beträgen oder Streit hilft der örtliche Mieterverein oder ein Fachanwalt für Mietrecht."),
]

PRINTER_END = """<span class="cut" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none" stroke="#ff5a7a" stroke-width="2.8" stroke-linecap="square"><g><circle cx="8" cy="9" r="4.4"/><path d="M12 11.6 29 23.5"/></g><g><circle cx="8" cy="23" r="4.4"/><path d="M12 20.4 29 8.5"/></g></svg></span>
</div>
<script>/* Bon-Animation erst starten, wenn der Bon im Bild ist. ?seek=500 friert sie zum Prüfen bei 500 ms ein. */
(function(p,d){var m=/[?&]seek=([0-9]+)/.exec(location.search);if(m){d.style.setProperty('--seek',m[1]+'ms');d.classList.add('seek');return}
if(!p||!('IntersectionObserver' in window))return;p.classList.add('wait');
new IntersectionObserver(function(e,o){if(e[0].isIntersecting){p.classList.remove('wait');o.disconnect()}},{threshold:.15}).observe(p)})(document.querySelector('.printer'),document.documentElement)</script>"""

SAMPLE_LETTER = """<blockquote class="letter" lang="de">[Ihr Name, Ihre Anschrift]

[Vermieter / Hausverwaltung, Anschrift]

[Datum]

<b>Widerspruch gegen die Betriebskostenabrechnung für den Zeitraum [01.01.2025 bis 31.12.2025]</b>

Sehr geehrte Damen und Herren,

hiermit erhebe ich Einwendungen gegen die Betriebskostenabrechnung für den Zeitraum [...], die mir am [...] zugegangen ist.

Im Einzelnen beanstande ich:
1. [Posten, Betrag und Grund, z. B.: Die Position „Verwaltungskosten“ (96,00 €) ist nach § 1 Abs. 2 BetrKV nicht umlagefähig.]
2. [...]

Zudem bitte ich um Einsicht in sämtliche der Abrechnung zugrunde liegenden Belege, Rechnungen und Verträge gemäß § 259 BGB. Bitte nennen Sie mir hierfür zeitnah einen Termin.

[Optional: Ergänzen Sie hier nach Prüfung, wie Sie mit dem streitigen Betrag umgehen.]

Ich bitte um eine korrigierte Abrechnung innerhalb von vier Wochen.

Mit freundlichen Grüßen
[Unterschrift]</blockquote>"""

HOME_BODY = """
<section class="hero"><div class="wrap stage">
<div class="pitch">
<p class="az">Kostenlos · ohne Anmeldung · Stand: Betriebskostenspiegel 2024</p>
<h1>Nebenkosten&shy;abrechnung prüfen. <span>Hier ist die Quittung.</span></h1>
<p class="lead">Tragen Sie die Beträge aus Ihrer Abrechnung ein. Kostenlupe findet versäumte Fristen, Kosten, die Sie nicht zahlen müssen, und Ihre Kürzungsrechte bei den Heizkosten. Den Widerspruch gibt es gleich dazu.</p>
<div class="btn-row"><a class="btn big" href="#pruefen">Abrechnung prüfen</a><button type="button" class="btn alt big" id="example-hero">Beispiel laden</button></div>
<ol class="how"><li><b>1</b>Beträge eintragen</li><li><b>2</b>Prüfbeleg lesen</li><li><b>3</b>Widerspruch abschicken</li></ol>
</div>
<div class="printer"><div class="bon hero-bon" role="img" aria-label="Beispiel-Prüfbeleg für eine Wohnung mit 68 m² und Gasheizung: Der Vermieter verlangt 861,70 € Nachzahlung. Kabel-TV (98,40 €) und Verwaltung (96,00 €) sind nicht umlagefähig, die Heizkosten werden um 3 % gekürzt (35,41 €). Zu viel berechnet: 229,81 €. Nachzahlung nach Prüfung: 631,89 €.">
<p class="c t">*** KOSTENLUPE ***</p>
<p class="c sm">Prüfbeleg · Beispiel · 68&nbsp;m² · Gas<br>kostenlos · ohne Upload</p><hr>
<p class="cap">Laut Vermieter</p>
<div class="ln"><span>Heizung/Warmwasser</span><b>1.180,40</b></div>
<div class="ln"><span>Hauswart</span><b>412,00</b></div>
<div class="ln"><span>Kabel-TV</span><b>98,40</b></div>
<div class="ln"><span>Verwaltung</span><b>96,00</b></div>
<div class="ln"><span>6 weitere Posten</span><b>1.114,90</b></div>
<div class="ln"><span>Vorauszahlungen</span><b>−2.040,00</b></div>
<hr>
<p class="cap">Nachgerechnet</p>
<div class="ln x"><span>Kabel-TV</span><b>−98,40</b></div><p class="why">seit 01.07.2024 nicht umlagefähig</p>
<div class="ln x"><span>Verwaltung</span><b>−96,00</b></div><p class="why">§ 1 Abs. 2 BetrKV</p>
<div class="ln x"><span>CO₂ fehlt (3&nbsp;%)</span><b>−35,41</b></div><p class="why">§ 7 Abs. 4 CO2KostAufG</p>
<div class="zuviel"><span>ZU VIEL BERECHNET</span><b>229,81 EUR</b></div>
<div class="ln"><span>Nachzahlung laut Vermieter</span><b>861,70</b></div>
<div class="ln tot"><span>Nachzahlung geprüft</span><b>631,89</b></div>
<hr>
<p class="c sm">Widerspruch: 12 Monate ab Zugang<br>§ 556 Abs. 3 BGB</p>
<div class="barcode"></div>
<p class="c sm">Vielen Dank fürs Nachrechnen.</p>
</div>
""" + PRINTER_END + """
</div></section>

<div class="wrap" id="pruefen">

<section class="step" id="step-daten">
<div class="step-head"><h2><span class="n">Pos. 1/3</span>Eckdaten der Abrechnung</h2>
<p class="sub">Steht meist ganz oben auf der ersten Seite. Kein Zugang zur Abrechnung gerade? <button type="button" class="btn ghost sm" id="example">Beispiel laden</button></p></div>
<div class="step-body"><div class="grid">
<div><label for="abr-beginn">Abrechnungszeitraum von</label><input type="date" id="abr-beginn" data-save></div>
<div><label for="abr-ende">bis</label><input type="date" id="abr-ende" data-save></div>
<div><label for="zugang">Abrechnung erhalten am <small>(Briefkasten/E-Mail)</small></label><input type="date" id="zugang" data-save></div>
<div><label for="flaeche">Wohnfläche in m²</label><input type="text" inputmode="decimal" id="flaeche" placeholder="z. B. 65" data-save></div>
<div><label for="vorauszahlung">Ihre Vorauszahlungen gesamt <small>(€)</small></label><input type="text" inputmode="decimal" id="vorauszahlung" placeholder="z. B. 1.800,00" data-save></div>
<div><label for="heizart">Womit wird geheizt?</label><select id="heizart" data-save>
<option value="unklar">Weiß nicht</option><option value="gas">Gas</option><option value="oel">Heizöl</option><option value="fern">Fernwärme</option><option value="wp">Wärmepumpe / Strom</option><option value="pellet">Holz / Pellets</option><option value="etage">Eigene Gasetagenheizung (nicht in der Abrechnung)</option></select></div>
</div></div>
</section>

<section class="step">
<div class="step-head"><h2><span class="n">Pos. 2/3</span>Ihre Kostenposten</h2>
<p class="sub">Tragen Sie bei jedem Posten <b>Ihren Anteil</b> in Euro ein (Spalte „Ihr Anteil“ oder „Ihre Kosten“). Posten, die bei Ihnen nicht vorkommen, leer lassen.</p></div>
<div class="step-body"><table class="costs"><thead><tr><th class="h-cat">Kostenart</th><th>Ihr Anteil (€)</th><th></th></tr></thead>
<tbody id="cost-rows"></tbody>
<tfoot><tr class="sum-row"><td>Summe</td><td id="cost-sum">0,00 €</td><td></td></tr></tfoot></table>
<p class="note" id="cost-diff" aria-live="polite"></p>
<div class="btn-row"><select id="add-row-cat" aria-label="Weitere Kostenart hinzufügen"></select>
<button type="button" class="btn ghost" id="add-row">+ Eigener Posten</button></div></div>
</section>

<section class="step">
<div class="step-head"><h2><span class="n">Pos. 3/3</span>Ein paar kurze Fragen</h2>
<p class="sub">„Weiß nicht“ ist völlig in Ordnung – dann zeigen wir, worauf Sie achten sollten.</p></div>
<div class="step-body">
""" + qrow("q-gesamt", "Stehen bei jedem Posten die <b>Gesamtkosten des Hauses</b>?", "Nicht nur Ihr Anteil, sondern auch die Summe fürs ganze Gebäude.") \
    + qrow("q-schluessel", "Ist bei jedem Posten ein <b>Verteilerschlüssel</b> angegeben?", "z. B. „nach Wohnfläche“, „nach Personen“, „nach Verbrauch“.") \
    + qrow("q-vz", "Wurden Ihre <b>Vorauszahlungen abgezogen</b>?") \
    + qrow("q-verbrauch", "Werden die Heizkosten (teilweise) <b>nach Verbrauch</b> abgerechnet?", "Es gibt Zähler oder Heizkostenverteiler an den Heizkörpern.") \
    + qrow("q-co2", "Stehen in der Heizkostenabrechnung die <b>CO₂-Kosten</b> und die Einstufung des Gebäudes?", "Pflicht seit 2023 bei Gas, Öl und fossiler Fernwärme.") \
    + qrow("q-info", "Bekommen Sie <b>monatlich</b> Infos zu Ihrem Heizverbrauch?", "Per App, Portal, E-Mail oder Brief – Pflicht bei fernablesbaren Zählern.") \
    + qrow("q-fern", "Sind Ihre Zähler <b>fernablesbar</b>?", "Kein Ableser muss mehr in die Wohnung kommen.") \
    + qrow("q-hauswart", "Sind beim Hausmeister <b>Reparatur- und Verwaltungsanteile herausgerechnet</b>?", "Steht oft als Abzug oder Prozentsatz bei den Hauswartkosten.") \
    + qrow("q-sonstige", "Sind „sonstige Betriebskosten“ im <b>Mietvertrag einzeln benannt</b>?", "Nur relevant, wenn so ein Posten in der Abrechnung steht.") \
    + """
<div class="btn-row"><button type="button" class="btn big" id="run">Abrechnung prüfen</button>
<button type="button" class="btn ghost" id="reset">Alles zurücksetzen</button></div>
<div class="privacy"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="9" width="12" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9"/></svg><span>Ihre Angaben werden nur auf Ihrem Gerät verarbeitet und dort zwischengespeichert, damit nichts verloren geht. Es gibt keinen Upload und kein Konto.</span></div></div>
</section>

<section class="step hidden" id="ergebnis" aria-live="polite">
<div class="stamp" aria-hidden="true">Geprüft<small>nur auf Ihrem Gerät</small></div>
<h2><span class="n">Prüfbeleg</span>Ihr Ergebnis</h2>
<div class="printer"><div id="findings"></div></div>
<p><a href="/belegeinsicht-nebenkostenabrechnung/">Belege zum Prüfergebnis anfordern – mit Mustertext</a></p>
<div id="letter-box" class="hidden">
<h3 style="margin-top:28px">Ihr Widerspruch – fertig zum Abschicken</h3>
<p class="note" id="no-letter">Wir haben keine klaren Fehler gefunden. Der Brief enthält deshalb nur die Bitte um Belegeinsicht – damit können Sie die Zahlen selbst kontrollieren.</p>
<div class="grid">
<div><label for="l-name">Ihr Name</label><input type="text" id="l-name" data-save></div>
<div><label for="l-adresse">Ihre Anschrift</label><input type="text" id="l-adresse" data-save></div>
<div><label for="l-vermieter">Vermieter / Hausverwaltung mit Anschrift</label><input type="text" id="l-vermieter" data-save></div>
<div><label for="l-zahlung">Was tun mit der Nachzahlung?</label><select id="l-zahlung" data-save>
<option value="keine">Nichts dazu schreiben</option><option value="zurueck">Streitigen Betrag vorerst zurückhalten</option><option value="vorbehalt">Unter Vorbehalt zahlen</option><option value="guthaben">Ich bekomme Geld zurück</option></select></div>
</div>
<label for="brief" style="margin-top:14px">Brieftext <small>(frei bearbeitbar)</small></label>
<textarea id="brief"></textarea>
<div class="btn-row no-print"><button type="button" class="btn" id="copy-btn">Text kopieren</button><button type="button" class="btn ghost" id="dl-btn">Als Datei speichern</button><button type="button" class="btn ghost" id="print-btn">Drucken / PDF</button></div>
<p class="note">Schicken Sie den Brief nachweisbar, am besten per Einwurf-Einschreiben, und behalten Sie eine Kopie. Diese Hinweise sind allgemeine Informationen und keine Rechtsberatung. Bei hohen Beträgen lohnt sich der Mieterverein.</p>
</div>
</section>
<pre class="print-only" id="print-letter"></pre>
</div>

<section class="section"><div class="wrap">
<h2>Die häufigsten Fehler in Nebenkosten&shy;abrechnungen</h2>
<p class="sec-sub">Vier Stellen, an denen Abrechnungen besonders oft nicht stimmen. Der Check prüft sie alle.</p>
<div class="errs">
<div class="card"><span class="chip">12-Monats-Frist</span><h3>Zu spät verschickt</h3><p>Kommt die Abrechnung später als 12 Monate nach Ende des Abrechnungszeitraums, muss der Vermieter in der Regel auf die Nachzahlung verzichten. <a href="/nebenkostenabrechnung-frist/">Mehr zu den Fristen</a></p></div>
<div class="card"><span class="chip">Nicht umlagefähig</span><h3>Kosten, die Sie nie zahlen müssen</h3><p>Verwaltung, Reparaturen, Kontoführung, Rücklagen: Das ist Sache des Vermieters. <a href="/nicht-umlagefaehige-nebenkosten/">Liste ansehen</a></p></div>
<div class="card"><span class="chip">Neu seit 2024</span><h3>Kabel-TV seit Juli 2024</h3><p>Das Nebenkostenprivileg ist weg. Kabelgebühren gehören seit dem 01.07.2024 nicht mehr in die Abrechnung. <a href="/kabelgebuehren-nebenkosten/">Details</a></p></div>
<div class="card"><span class="chip">Kürzungsrecht</span><h3>Heizkosten: 3 bis 15 % kürzen</h3><p>Fehlende CO₂-Aufteilung, keine Verbrauchsinfo, keine Verbrauchsabrechnung – und ab 2027 alte Zähler. <a href="/heizkosten-kuerzen/">Kürzungsrechte</a></p></div>
</div>
</div></section>

<section class="section"><div class="wrap faq-grid">
<div><h2>Häufige Fragen</h2>
<p class="sec-sub">Kurz beantwortet. Die Einzelheiten mit Paragrafen und Quellen stehen im Ratgeber.</p>
<a class="more" href="/ratgeber/">Alle Ratgeber zur Nebenkostenabrechnung</a></div>
<div>{{FAQ}}</div>
</div></section>

<section class="section"><div class="wrap"><div class="cta">
<p>Zwölf Monate Zeit zum Widersprechen. <mark>Fünf Minuten</mark> zum Prüfen.<small>Kostenlos und ohne Anmeldung. Ihre Zahlen bleiben auf Ihrem Gerät.</small></p>
<a class="btn big" href="#pruefen">Abrechnung prüfen</a>
</div></div></section>
"""

SRC_LAW = """<h2>Quellen</h2><ul class="sources">
<li><a href="https://www.gesetze-im-internet.de/bgb/__556.html" rel="noopener">§ 556 BGB – Vereinbarungen über Betriebskosten</a></li>
<li><a href="https://www.gesetze-im-internet.de/betrkv/__2.html" rel="noopener">§ 2 Betriebskostenverordnung</a></li>
<li><a href="https://www.gesetze-im-internet.de/heizkostenv/__12.html" rel="noopener">§ 12 Heizkostenverordnung – Kürzungsrecht</a></li>
<li><a href="https://www.mieterbund.de/betriebskostenspiegel/" rel="noopener">Deutscher Mieterbund – Betriebskostenspiegel</a></li>
</ul>"""

RECORDS_LETTER = """<blockquote class="letter" lang="de">Betreff: Belegeinsicht zur Betriebskostenabrechnung [Zeitraum], Wohnung [Adresse]

Sehr geehrte Damen und Herren,

zur Prüfung der Position [Kostenart] in Höhe von [Ihr Anteil] Euro bitte ich gemäß § 556 Abs. 4 BGB um Einsicht in die zugrunde liegenden Belege. Konkret möchte ich [z. B. die Hauswartrechnung und die Aufteilung nach Tätigkeiten] einsehen.

Bitte nennen Sie mir einen Termin oder stellen Sie mir die Belege elektronisch bereit.

Mit freundlichen Grüßen
[Name]</blockquote>"""

PAGES = [
{
 "published": "2026-11-30", "modified": "2026-12-28",
 "path": "/nebenkostenabrechnung-pruefen/", "nav": "Abrechnung prüfen: Anleitung", "crumb": "Nebenkostenabrechnung prüfen", "article": True, "read": 7,
 "title": "Nebenkostenabrechnung prüfen: Checkliste in 7 Schritten (2026)",
 "h1": "Nebenkostenabrechnung prüfen: Die Checkliste in 7 Schritten",
 "desc": "So prüfen Sie Ihre Nebenkostenabrechnung selbst: Fristen, Pflichtangaben, nicht umlagefähige Kosten, Verteilerschlüssel, Heizkosten und Vergleich mit dem Betriebskostenspiegel.",
 "body": """
<div class="tldr"><b>Kurz gesagt</b><ul>
<li>Zuerst die Daten prüfen: Kam die Abrechnung rechtzeitig, und bis wann können Sie widersprechen?</li>
<li>Dann die Pflichtangaben, die einzelnen Posten und die Heizkosten.</li>
<li>Zum Schluss mit dem Durchschnitt vergleichen und bei Zweifeln die Belege einsehen.</li></ul></div>
<p>Eine Nebenkostenabrechnung sieht kompliziert aus. Die meisten Fehler finden Sie aber mit sieben einfachen Fragen. Legen Sie Ihre Abrechnung und Ihren Mietvertrag bereit.</p>
<h2>1. Ist die Abrechnung rechtzeitig angekommen?</h2>
<p>Der Vermieter muss spätestens zwölf Monate nach Ende des Abrechnungszeitraums abrechnen (§ 556 Abs. 3 Satz 2 BGB). Für das Kalenderjahr 2025 also bis zum 31.12.2026. Kommt die Abrechnung später, kann er in der Regel keine Nachzahlung mehr verlangen. Ein Guthaben bekommen Sie trotzdem. <a href="/nebenkostenabrechnung-frist/">Alles zu den Fristen</a></p>
<h2>2. Umfasst der Zeitraum höchstens 12 Monate?</h2>
<p>Abgerechnet wird jährlich. Ein Zeitraum von 13 oder 18 Monaten ist nicht zulässig.</p>
<h2>3. Sind die Pflichtangaben vollständig?</h2>
<p>Nach der Rechtsprechung des Bundesgerichtshofs muss jede Abrechnung mindestens enthalten:</p>
<ul><li>den Abrechnungszeitraum,</li><li>die Gesamtkosten je Kostenart,</li><li>den Verteilerschlüssel, verständlich erklärt,</li><li>Ihren Anteil an den Kosten,</li><li>den Abzug Ihrer Vorauszahlungen.</li></ul>
<p>Fehlen wesentliche Angaben, kann die Abrechnung formell unwirksam sein. Eine Nachzahlung wird für die betroffenen Posten dann erst nach einer Korrektur fällig. Gleichen Sie die Vorauszahlungen auch mit Ihren Kontoauszügen ab. Ein falsch angesetzter Betrag kann ein inhaltlicher Fehler sein, obwohl die Abrechnung formell wirksam ist.</p>
<h2>4. Stehen Kosten drin, die nicht umgelegt werden dürfen?</h2>
<p>Umlagefähig sind nur die Betriebskosten aus <a href="https://www.gesetze-im-internet.de/betrkv/__2.html" rel="noopener">§ 2 der Betriebskostenverordnung</a>, und auch nur, wenn der Mietvertrag ihre Umlage vorsieht. Verwaltungskosten, Reparaturen, Instandhaltung, Kontoführungsgebühren und Rücklagen gehören nie dazu. Kabel-TV-Gebühren sind seit dem 01.07.2024 ebenfalls tabu. <a href="/nicht-umlagefaehige-nebenkosten/">Komplette Liste</a></p>
<h2>5. Passt der Verteilerschlüssel?</h2>
<p>Gilt laut Mietvertrag „nach Wohnfläche“, darf der Vermieter nicht einfach nach Personen abrechnen. Prüfen Sie auch, ob die Wohnfläche stimmt und ob die Gesamtfläche des Hauses plausibel ist. Leerstand trägt der Vermieter, nicht die übrigen Mieter.</p>
<h2>6. Sind die Heizkosten korrekt abgerechnet?</h2>
<p>50 bis 70 Prozent der Heizkosten müssen nach Verbrauch verteilt werden. Seit 2023 müssen außerdem die CO₂-Kosten zwischen Mieter und Vermieter aufgeteilt und ausgewiesen werden. Fehlt das, haben Sie Kürzungsrechte zwischen 3 und 15 Prozent. <a href="/heizkosten-kuerzen/">So nutzen Sie die Kürzungsrechte</a></p>
<h2>7. Wie liegen Sie im Vergleich?</h2>
<p>Im Bundesdurchschnitt zahlten Mieter für das Jahr 2024 laut Deutschem Mieterbund 2,67 Euro pro Quadratmeter und Monat. Liegt ein Posten bei Ihnen beim Doppelten des Durchschnitts, ist das noch kein Fehler, aber ein guter Grund für eine Belegeinsicht. <a href="/betriebskostenspiegel/">Alle Durchschnittswerte</a></p>
<h2>Fehler gefunden: was jetzt?</h2>
<p>Widersprechen Sie schriftlich, nennen Sie die beanstandeten Posten und verlangen Sie Einsicht in die Belege. Eine <a href="/nebenkostenabrechnung-widerspruch-muster/">Vorlage für den Widerspruch</a> finden Sie hier. Unser kostenloser Check erstellt den Brief automatisch passend zu Ihren Fehlern.</p>
""",
 "faq": [("Wer darf meine Nebenkostenabrechnung prüfen?", "Sie selbst, der Mieterverein (Mitgliedschaft nötig), ein Fachanwalt für Mietrecht oder Online-Dienste. Unser Check ist ein kostenloser erster Schritt."),
         ("Darf ich die Belege sehen?", "Ja. Nach § 556 Abs. 4 und § 259 BGB können Sie Belegeinsicht verlangen. Der Vermieter darf die Belege elektronisch bereitstellen. Vor Ort beim Vermieter oder bei der Hausverwaltung dürfen Sie die Belege in der Regel abfotografieren.")],
 "sources": SRC_LAW,
},
{
 "published": "2026-11-30", "modified": "2026-12-28",
 "path": "/nebenkostenabrechnung-frist/", "nav": "Fristen", "crumb": "Fristen", "article": True, "read": 5,
 "title": "Nebenkostenabrechnung: Frist für Vermieter und Mieter",
 "h1": "Nebenkostenabrechnung: Diese Fristen gelten für Vermieter und Mieter",
 "desc": "Bis wann muss die Nebenkostenabrechnung da sein? Abrechnungsfrist und Widerspruchsfrist mit Beispielen für 2025 und 2026 sowie einem kostenlosen Musterbrief.",
 "body": """
<div class="tldr"><b>Kurz gesagt</b><ul>
<li><b>Vermieter:</b> 12 Monate nach Ende des Abrechnungszeitraums muss die Abrechnung bei Ihnen sein.</li>
<li><b>Mieter:</b> 12 Monate nach Erhalt können Sie widersprechen.</li>
<li>Zu spät abgerechnet? Dann gibt es in der Regel keine Nachzahlung, ein Guthaben aber schon.</li></ul></div>
<h2>Die Abrechnungsfrist des Vermieters</h2>
<p>Nach § 556 Abs. 3 Satz 2 BGB muss die Abrechnung „spätestens bis zum Ablauf des zwölften Monats nach Ende des Abrechnungszeitraums“ beim Mieter sein. Entscheidend ist der <b>Zugang</b>, nicht das Datum auf dem Brief.</p>
<table><thead><tr><th>Abrechnungszeitraum</th><th>Abrechnung muss da sein bis</th></tr></thead><tbody>
<tr><td>01.01.2025 – 31.12.2025</td><td>31.12.2026</td></tr>
<tr><td>01.07.2025 – 30.06.2026</td><td>30.06.2027</td></tr>
<tr><td>01.01.2026 – 31.12.2026</td><td>31.12.2027</td></tr></tbody></table>
<h2>Nebenkostenabrechnung 2025: Frist bis 31. Dezember 2026</h2>
<p>Wenn der Abrechnungszeitraum am 31. Dezember 2025 endete, muss Ihnen die Abrechnung spätestens am 31. Dezember 2026 zugehen. Endet Ihr Abrechnungszeitraum in einem anderen Monat, verschiebt sich die Frist entsprechend. Im <a href="/#pruefen">kostenlosen Nebenkosten-Check</a> können Sie das Ende Ihres Abrechnungszeitraums und das Zugangsdatum eingeben.</p>
<p>Versäumt der Vermieter die Frist, ist eine Nachforderung ausgeschlossen, außer er hat die Verspätung nicht zu vertreten (§ 556 Abs. 3 Satz 3 BGB). Das wäre etwa der Fall, wenn der Grundsteuerbescheid der Gemeinde erst später kam. Ein Guthaben muss er Ihnen trotzdem auszahlen.</p>
<h2>Abrechnung für 2025 erst im Januar 2027 erhalten – was jetzt?</h2>
<p>Endete der Abrechnungszeitraum am 31. Dezember 2025 und lag der Brief erstmals am 5. Januar 2027 im Briefkasten, liegt der Zugang nach dem regulären Fristende. Heben Sie den Umschlag auf und fragen Sie nach dem Grund der Verspätung. Eine Nachforderung ist grundsätzlich ausgeschlossen, wenn der Vermieter die Verzögerung zu vertreten hat (§ 556 Abs. 3 Satz 3 BGB). Ein Guthaben bleibt Ihnen erhalten.</p>
<p><b>Rechenbeispiel:</b> 750 € Wasser plus 50 € Verwaltung, abzüglich 700 € Vorauszahlungen, ergeben zunächst 100 € Nachforderung. Der Rechner zieht die 50 € Verwaltungskosten ab. Damit verbleiben rechnerisch 50 €. Ob der Vermieter diesen Rest wegen des späten Zugangs überhaupt verlangen darf, ist eine gesonderte Rechtsfrage. Die Frist wird deshalb als Hinweis ausgewiesen.</p>
<h2>Ihre Einwendungsfrist als Mieter</h2>
<p>Sie haben zwölf Monate ab Zugang der Abrechnung Zeit, Einwände zu erheben (§ 556 Abs. 3 Satz 5 BGB). Haben Sie die Verspätung nicht zu vertreten, können spätere Einwendungen zulässig sein (§ 556 Abs. 3 Satz 6 BGB). Andernfalls können Sie Fehler nach Fristablauf grundsätzlich nicht mehr geltend machen, sogar dann nicht, wenn Kosten gar nicht umlagefähig waren. Das hat der BGH ausdrücklich entschieden (VIII ZR 209/15).</p>
<blockquote><b>Ausnahme:</b> Ist die Abrechnung formell unwirksam, weil zum Beispiel die Gesamtkosten oder der Verteilerschlüssel fehlen, beginnt die Einwendungsfrist für die betroffenen Posten gar nicht erst (BGH, Urteil vom 08.12.2010, VIII ZR 27/10).</blockquote>
<p>Wenn Sie Fehler finden, hilft Ihnen das <a href="/nebenkostenabrechnung-widerspruch-muster/">Muster für den Widerspruch gegen die Nebenkostenabrechnung</a>. Schicken Sie den Widerspruch nachweisbar, zum Beispiel per Einwurf-Einschreiben.</p>
<h2>Bis wann muss ich die Nachzahlung leisten?</h2>
<p>Die Nachzahlung kann schon mit Zugang einer formell wirksamen Abrechnung fällig werden. Die zwölfmonatige Einwendungsfrist verlängert die Zahlungsfrist nicht. Prüfen Sie die Zahlungsbedingungen deshalb zeitnah. Verweigert der Vermieter eine berechtigte Belegeinsicht, kann ein vorübergehendes Leistungsverweigerungsrecht bestehen (BGH, VIII ZR 118/19). Lassen Sie sich vor dem Zurückhalten von Geld beraten.</p>
""",
 "faq": [("Gilt die Frist auch, wenn die Abrechnung per E-Mail kommt?", "Das hängt vom Mietvertrag ab. Ist die Textform vereinbart oder akzeptiert, zählt der Zugang der E-Mail. Im Zweifel gilt der Tag, an dem Sie die Abrechnung tatsächlich zur Kenntnis nehmen konnten."),
         ("Was ist, wenn der Vermieter gar nicht abrechnet?", "Fordern Sie die Abrechnung schriftlich an. Während der Mietzeit kann ein Zurückbehaltungsrecht an laufenden Vorauszahlungen bestehen. Nach dem Auszug kommt eine Rückforderung nur unter bestimmten Voraussetzungen in Betracht, insbesondere wenn Sie vorher keine Möglichkeit zum Zurückbehalten hatten (BGH, VIII ZR 315/11). Lassen Sie sich vorher beraten.")],
 "sources": SRC_LAW,
},
{
 "published": "2026-11-30", "modified": "2026-12-28",
 "path": "/nicht-umlagefaehige-nebenkosten/", "nav": "Nicht umlagefähige Kosten", "crumb": "Nicht umlagefähige Nebenkosten", "article": True, "read": 6,
 "title": "Nicht umlagefähige Nebenkosten: Liste 2026 (was Mieter nicht zahlen müssen)",
 "h1": "Nicht umlagefähige Nebenkosten: Was Mieter nicht zahlen müssen",
 "desc": "Welche Nebenkosten darf der Vermieter umlegen und welche nicht? Übersicht aller 17 Betriebskostenarten nach BetrKV plus Liste der Kosten, die Sie nie zahlen müssen.",
 "body": """
<div class="tldr"><b>Kurz gesagt</b><ul>
<li>Umlegen darf der Vermieter nur die 17 Kostenarten aus § 2 BetrKV, und nur, wenn der Mietvertrag das vorsieht.</li>
<li>Verwaltung, Reparaturen, Instandhaltung und Rücklagen zahlen Sie nie.</li>
<li>Kabel-TV ist seit dem 01.07.2024 nicht mehr umlagefähig.</li></ul></div>
<h2>Diese Kosten dürfen umgelegt werden (§ 2 BetrKV)</h2>
<table><thead><tr><th>Nr.</th><th>Kostenart</th><th>Hinweis</th></tr></thead><tbody>
<tr><td>1</td><td>Grundsteuer</td><td></td></tr>
<tr><td>2–3</td><td>Wasserversorgung und Entwässerung</td><td>inkl. Wasserzähler-Miete und -Eichung</td></tr>
<tr><td>4–6</td><td>Heizung und Warmwasser</td><td>nach Heizkostenverordnung abzurechnen</td></tr>
<tr><td>7</td><td>Aufzug</td><td>Betrieb und Wartung, keine Reparatur</td></tr>
<tr><td>8</td><td>Straßenreinigung und Müllbeseitigung</td><td></td></tr>
<tr><td>9</td><td>Gebäudereinigung und Ungezieferbekämpfung</td><td></td></tr>
<tr><td>10</td><td>Gartenpflege</td><td>keine Erstbepflanzung</td></tr>
<tr><td>11</td><td>Beleuchtung (Allgemeinstrom)</td><td></td></tr>
<tr><td>12</td><td>Schornsteinreinigung</td><td></td></tr>
<tr><td>13</td><td>Sach- und Haftpflichtversicherung</td><td>keine Rechtsschutz- oder Mietausfallversicherung</td></tr>
<tr><td>14</td><td>Hauswart</td><td>ohne Reparatur- und Verwaltungsanteile</td></tr>
<tr><td>15</td><td>Gemeinschaftsantenne / Breitbandnetz</td><td>Kabel-TV seit 01.07.2024 nicht mehr</td></tr>
<tr><td>16</td><td>Einrichtungen für die Wäschepflege</td><td></td></tr>
<tr><td>17</td><td>Sonstige Betriebskosten</td><td>nur wenn im Mietvertrag einzeln benannt</td></tr></tbody></table>
<h2>Diese Kosten müssen Sie nicht zahlen</h2>
<ul>
<li><b>Verwaltungskosten:</b> Hausverwaltung, Buchhaltung, Kontoführung, Porto, Mahngebühren (§ 1 Abs. 2 Nr. 1 BetrKV)</li>
<li><b>Instandhaltung und Reparaturen:</b> etwa ein kaputter Aufzug, eine defekte Heizung, ein Malerauftrag im Treppenhaus (§ 1 Abs. 2 Nr. 2 BetrKV)</li>
<li><b>Instandhaltungsrücklage</b> und Rücklagen jeder Art</li>
<li><b>Rechtsschutz- und Mietausfallversicherung</b></li>
<li><b>Leerstand:</b> Die Kosten leerer Wohnungen trägt der Vermieter.</li>
<li><b>Kabel-TV-Sammelvertrag</b> ab dem 01.07.2024</li>
<li><b>Einmalige Kosten</b> wie die Erstausstattung mit Rauchmeldern (die Wartung kann dagegen umlagefähig sein, wenn sie vereinbart ist)</li>
</ul>
<h2>Was ist mit dem Hausmeister?</h2>
<p>Hausmeisterkosten sind umlagefähig, soweit der Hausmeister reinigt, pflegt und kontrolliert. Repariert er oder erledigt er Verwaltungsaufgaben, muss dieser Anteil herausgerechnet werden. Viele Abrechnungen tun das nicht, deshalb lohnt sich hier ein Blick in den Hausmeistervertrag.</p>
<p><b>Achtung Frist:</b> Auch nicht umlagefähige Kosten müssen Sie innerhalb von zwölf Monaten nach Zugang beanstanden. Eine Ausnahme kann gelten, wenn Sie die Verspätung nicht zu vertreten haben (§ 556 Abs. 3 Satz 6 BGB).</p>
""",
 "faq": [("Darf der Vermieter die Kosten für Rauchmelder umlegen?", "Die Wartung ja, wenn sie im Mietvertrag als sonstige Betriebskosten vereinbart ist. Die Miete für Rauchmelder ist nach BGH-Rechtsprechung dagegen nicht umlagefähig (BGH, Urteil vom 11.05.2022, VIII ZR 379/20)."),
         ("Muss ich für den Hausmeister zahlen, wenn ich ihn nie sehe?", "Grundsätzlich ja, wenn der Mietvertrag es vorsieht. Sie können aber Belege und einen Leistungsnachweis verlangen.")],
 "sources": SRC_LAW,
},
{
 "published": "2026-11-30", "modified": "2026-11-30",
 "path": "/heizkosten-kuerzen/", "nav": "Heizkosten kürzen", "crumb": "Heizkosten kürzen", "article": True, "read": 6,
 "title": "Heizkosten kürzen: 3 % und 15 % Kürzungsrecht – neu ab 2027",
 "h1": "Heizkosten kürzen: So nutzen Sie Ihr Kürzungsrecht (inkl. Pflicht ab 2027)",
 "desc": "Wann Mieter die Heizkostenabrechnung um 3 oder 15 Prozent kürzen dürfen: fehlende Verbrauchserfassung, CO₂-Kosten, monatliche Verbrauchsinfo und alte Zähler ab dem 1.1.2027.",
 "body": """
<div class="tldr"><b>Kurz gesagt</b><ul>
<li><b>15 %:</b> wenn nicht nach Verbrauch abgerechnet wird, obwohl das Pflicht wäre</li>
<li><b>3 %:</b> wenn die CO₂-Kosten nicht ausgewiesen sind</li>
<li><b>3 %:</b> wenn die monatliche Verbrauchsinformation fehlt</li>
<li><b>3 %:</b> ab 2027, wenn Zähler noch nicht fernablesbar sind</li>
<li>Die Kürzungen gelten für Ihren gesamten Heizkostenanteil und können sich addieren.</li></ul></div>
<h2>15 Prozent: Keine Abrechnung nach Verbrauch</h2>
<p>Die Heizkostenverordnung verlangt, dass 50 bis 70 Prozent der Heiz- und Warmwasserkosten nach dem tatsächlichen Verbrauch verteilt werden. Rechnet der Vermieter stattdessen nur nach Wohnfläche ab, dürfen Sie Ihren Anteil um 15 Prozent kürzen (§ 12 Abs. 1 Satz 1 HeizkostenV).</p>
<p><b>Wichtig:</b> Gekürzt wird der gesamte Heizkostenanteil, nicht die Nachzahlung. Bei 1.600 € Heizkosten sind das 240 €, nicht 15 Prozent der Nachzahlung.</p>
<h2>3 Prozent: CO₂-Kosten fehlen</h2>
<p>Seit 2023 teilen sich Mieter und Vermieter die CO₂-Kosten von Gas und Öl nach einem Stufenmodell. Je schlechter das Gebäude gedämmt ist, desto mehr zahlt der Vermieter. Die Heizkostenabrechnung muss Ihren Anteil, die Einstufung des Gebäudes und die Berechnung ausweisen. Fehlt das, dürfen Sie um 3 Prozent kürzen (§ 7 Abs. 4 CO2KostAufG).</p>
<table><thead><tr><th>CO₂-Ausstoß des Gebäudes (kg/m²/Jahr)</th><th>Anteil Mieter</th><th>Anteil Vermieter</th></tr></thead><tbody>
<tr><td>unter 12</td><td>100 %</td><td>0 %</td></tr><tr><td>12 bis unter 17</td><td>90 %</td><td>10 %</td></tr>
<tr><td>17 bis unter 22</td><td>80 %</td><td>20 %</td></tr><tr><td>22 bis unter 27</td><td>70 %</td><td>30 %</td></tr>
<tr><td>27 bis unter 32</td><td>60 %</td><td>40 %</td></tr><tr><td>32 bis unter 37</td><td>50 %</td><td>50 %</td></tr>
<tr><td>37 bis unter 42</td><td>40 %</td><td>60 %</td></tr><tr><td>42 bis unter 47</td><td>30 %</td><td>70 %</td></tr>
<tr><td>47 bis unter 52</td><td>20 %</td><td>80 %</td></tr><tr><td>52 und mehr</td><td>5 %</td><td>95 %</td></tr></tbody></table>
<h2>3 Prozent: Keine monatliche Verbrauchsinformation</h2>
<p>Sind fernablesbare Zähler eingebaut, muss der Vermieter Ihnen jeden Monat Ihren Verbrauch mitteilen, etwa per App, Portal oder Brief (§ 6a HeizkostenV). Bleibt das aus, dürfen Sie um 3 Prozent kürzen.</p>
<h2>Neu ab 2027: Alte Zähler kosten den Vermieter 3 Prozent</h2>
<p>Bis zum 31. Dezember 2026 müssen alle Heizkostenverteiler und Wärmezähler fernablesbar sein. Hängen ab dem 1. Januar 2027 noch alte Geräte ohne anerkannte Ausnahme, dürfen Sie Ihren Heizkostenanteil um 3 Prozent kürzen. Das betrifft erstmals die Abrechnung für 2027, die Sie 2028 bekommen.</p>
<h2>So machen Sie die Kürzung geltend</h2>
<p>Die Kürzung passiert nicht automatisch. Sie müssen sie gegenüber dem Vermieter ausdrücklich erklären, am besten schriftlich in Ihrem Widerspruch. Unser <a href="/#pruefen">kostenloser Check</a> rechnet die Beträge aus und formuliert den Brief.</p>
""",
 "faq": [("Gilt das Kürzungsrecht auch bei Wärmepumpe?", "Das CO₂-Kostenaufteilungsgesetz gilt für Brennstoffe wie Gas und Öl, nicht für den Strom einer Wärmepumpe. Die Pflichten aus der Heizkostenverordnung gelten dagegen auch dort."),
         ("Kann ich mehrere Kürzungen addieren?", "Ja, bei mehreren Verstößen können sich die Kürzungsrechte summieren.")],
 "sources": """<h2>Quellen</h2><ul class="sources">
<li><a href="https://www.gesetze-im-internet.de/heizkostenv/__12.html" rel="noopener">§ 12 HeizkostenV – Kürzungsrecht</a></li>
<li><a href="https://www.gesetze-im-internet.de/co2kostaufg/" rel="noopener">Kohlendioxidkostenaufteilungsgesetz (CO2KostAufG)</a></li>
<li><a href="https://www.bundesregierung.de/breg-de/aktuelles/aufteilung-co2-kosten-2043728" rel="noopener">Bundesregierung: Faire Aufteilung der CO₂-Kosten</a></li></ul>""",
},
{
 "published": "2026-11-30", "modified": "2026-11-30",
 "path": "/kabelgebuehren-nebenkosten/", "nav": "Kabel-TV in den Nebenkosten", "crumb": "Kabelgebühren", "article": True, "read": 4,
 "title": "Kabelgebühren in der Nebenkostenabrechnung? Seit 7/2024 nicht mehr erlaubt",
 "h1": "Kabelgebühren in der Nebenkostenabrechnung: Seit Juli 2024 nicht mehr zulässig",
 "desc": "Das Nebenkostenprivileg ist abgeschafft: Seit dem 1. Juli 2024 dürfen Kabel-TV-Gebühren nicht mehr über die Nebenkosten abgerechnet werden. So prüfen Sie Ihre Abrechnung.",
 "body": """
<div class="tldr"><b>Kurz gesagt</b><ul>
<li>Bis 30.06.2024 durften Vermieter Kabelgebühren auf alle Mieter umlegen (Nebenkostenprivileg).</li>
<li>Seit 01.07.2024 ist das vorbei. In der Abrechnung 2024 dürfen höchstens noch sechs Monate stehen, ab 2025 gar nichts mehr.</li>
<li>Steht der Posten trotzdem drin, streichen Sie ihn per Widerspruch.</li></ul></div>
<h2>Was hat sich geändert?</h2>
<p>Mit der Reform des Telekommunikationsgesetzes wurde die Umlage von Kabel-TV-Sammelverträgen über die Nebenkosten abgeschafft. Für bestehende Anlagen galt eine Übergangsfrist bis zum 30. Juni 2024. Seitdem entscheiden Mieter selbst, wie sie fernsehen, und schließen bei Bedarf einen eigenen Vertrag.</p>
<h2>So prüfen Sie Ihre Abrechnung</h2>
<p>Suchen Sie nach Posten wie „Breitbandkabel“, „Kabelanschluss“, „Gemeinschaftsantenne“ oder „TV-Versorgung“.</p>
<ul><li><b>Abrechnung 2024:</b> Zulässig sind höchstens die Kosten für Januar bis Juni. Wurde das ganze Jahr berechnet, ist ungefähr die Hälfte zu viel.</li>
<li><b>Abrechnung 2025 und später:</b> Der Posten darf gar nicht mehr auftauchen.</li></ul>
<p>Im Durchschnitt lagen die Kabelkosten laut Betriebskostenspiegel zuletzt bei 0,07 Euro pro Quadratmeter und Monat. Bei 70 m² sind das rund 60 Euro im Jahr.</p>
""",
 "faq": [("Darf der Vermieter stattdessen eine andere Gebühr für Glasfaser umlegen?", "Für neu errichtete Glasfasernetze gibt es ein eng begrenztes Bereitstellungsentgelt (§ 72 TKG, gedeckelt und zeitlich befristet). Ein normaler Kabel-TV-Vertrag fällt nicht darunter.")],
 "sources": """<h2>Quellen</h2><ul class="sources">
<li><a href="https://www.verbraucherzentrale.de/wissen/digitale-welt/fernsehen/nebenkostenprivileg-das-bedeutet-die-abschaffung-fuer-ihr-kabeltv-53330" rel="noopener">Verbraucherzentrale: Nebenkostenprivileg abgeschafft</a></li>
<li><a href="https://www.gesetze-im-internet.de/betrkv/__2.html" rel="noopener">§ 2 Betriebskostenverordnung</a></li></ul>""",
},
{
 "published": "2026-11-30", "modified": "2026-12-01",
 "path": "/betriebskostenspiegel/", "nav": "Betriebskostenspiegel", "crumb": "Betriebskostenspiegel", "article": True, "read": 3,
 "title": "Betriebskostenspiegel 2024: Durchschnitt 2,67 €/m² – alle Werte",
 "h1": "Betriebskostenspiegel: So viel zahlen Mieter im Durchschnitt",
 "desc": "Aktueller Betriebskostenspiegel des Deutschen Mieterbunds (Abrechnungsjahr 2024): 2,67 €/m² im Monat. Alle Durchschnittswerte je Kostenart zum Vergleich mit Ihrer Abrechnung.",
 "body": """
<p>Der Deutsche Mieterbund wertet jedes Jahr Tausende Abrechnungen aus. Für das Abrechnungsjahr 2024 (veröffentlicht am 18.12.2025) lag der Durchschnitt bei <b>2,67 Euro pro Quadratmeter und Monat</b>, ein Plus von gut 6 Prozent gegenüber dem Vorjahr. Für eine 80-m²-Wohnung entspricht der Durchschnitt 2.563,20 Euro im Jahr (2,67 × 80 × 12). Fallen alle erfassten Kostenarten an, nennt der Mieterbund 3,68 Euro pro Quadratmeter und Monat, also 3.532,80 Euro im Jahr bei 80 m².</p>
<table><thead><tr><th>Kostenart</th><th>Ø €/m²/Monat</th><th>bei 70 m² pro Jahr</th></tr></thead><tbody>
<tr><td>Heizung und Warmwasser</td><td>1,32 (Spitze 2,18)</td><td>ca. 1.109 €</td></tr>
<tr><td>Hauswart</td><td>0,32</td><td>ca. 269 €</td></tr>
<tr><td>Sach- und Haftpflichtversicherung</td><td>0,31</td><td>ca. 260 €</td></tr>
<tr><td>Wasser / Abwasser</td><td>0,29</td><td>ca. 244 €</td></tr>
<tr><td>Gebäudereinigung</td><td>0,21</td><td>ca. 176 €</td></tr>
<tr><td>Aufzug</td><td>0,20</td><td>ca. 168 €</td></tr>
<tr><td>Grundsteuer</td><td>0,18</td><td>ca. 151 €</td></tr>
<tr><td>Müllbeseitigung</td><td>0,16</td><td>ca. 134 €</td></tr>
<tr><td>Gartenpflege</td><td>0,15</td><td>ca. 126 €</td></tr>
<tr><td>Kabel / Antenne</td><td>0,07</td><td>ca. 59 €</td></tr>
<tr><td>Sonstige Betriebskosten</td><td>0,07</td><td>ca. 59 €</td></tr>
<tr><td>Beleuchtung</td><td>0,06</td><td>ca. 50 €</td></tr>
<tr><td>Straßenreinigung</td><td>0,04</td><td>ca. 34 €</td></tr>
<tr><td>Schornsteinreinigung</td><td>0,04</td><td>ca. 34 €</td></tr></tbody></table>
<p class="note">Die Einzelwerte beziehen sich auf Wohnungen, in denen die jeweilige Kostenart anfällt. Deshalb ergibt ihre Summe mehr als den Gesamtdurchschnitt von 2,67 €.</p>
<h2>Was heißt das für meine Abrechnung?</h2>
<p>Der Betriebskostenspiegel ist nicht rechtlich bindend. Liegt ein Posten bei Ihnen deutlich darüber, ist das aber ein gutes Argument, die Belege einzusehen und den Vermieter an das Wirtschaftlichkeitsgebot zu erinnern. Unser <a href="/#pruefen">Check</a> rechnet Ihre Posten automatisch in €/m² um und vergleicht sie.</p>
""",
 "sources": """<h2>Quellen</h2><ul class="sources">
<li><a href="https://www.mieterbund.de/betriebskostenspiegel/" rel="noopener">Deutscher Mieterbund – Betriebskostenspiegel</a></li>
<li><a href="https://www.haufe.de/immobilien/verwaltung/betriebskostenspiegel-deutscher-mieterbund_258_639274.html" rel="noopener">Haufe: Betriebskostenspiegel des DMB</a></li></ul>""",
},
{
 "published": "2026-11-30", "modified": "2026-12-28",
 "path": "/nebenkostenabrechnung-widerspruch-muster/", "nav": "Musterbrief Widerspruch", "crumb": "Widerspruch Muster", "article": True, "read": 4,
 "title": "Widerspruch Nebenkostenabrechnung: Muster & Vorlage (kostenlos)",
 "h1": "Widerspruch gegen die Nebenkostenabrechnung: Muster und Vorlage",
 "desc": "Kostenlose Vorlage für den Widerspruch gegen die Nebenkostenabrechnung, mit Belegeinsicht und Zurückbehaltung. Oder: Brief automatisch passend zu Ihren Fehlern erstellen.",
 "body": """
<p>Nennen Sie im Widerspruch den Abrechnungszeitraum, die beanstandeten Posten und den Grund für Ihre Einwände. Wenn nötig, fordern Sie Belegeinsicht an. Schicken Sie den Brief nachweisbar und achten Sie auf die <a href="/nebenkostenabrechnung-frist/">Einwendungsfrist ab Zugang der Nebenkostenabrechnung</a>.</p>
<p>Fehlt Ihnen die Rechnung zu einem Posten? Hier finden Sie einen <a href="/belegeinsicht-nebenkostenabrechnung/">Mustertext für die Belegeinsicht</a>.</p>
<h2>Vorlage zum Kopieren</h2>
""" + SAMPLE_LETTER + """
<h2>Noch einfacher: Brief automatisch erstellen</h2>
<p>Unser <a href="/#pruefen">kostenloser Nebenkosten-Check</a> markiert mögliche Fehler in Ihrer Abrechnung und setzt sie mit Beträgen und Paragrafen direkt in den Brief ein. Sie müssen nur noch Name und Adresse ergänzen.</p>
<h2>Zahlen, zurückhalten oder unter Vorbehalt zahlen?</h2>
<ul><li><b>Zurückhalten:</b> Ist die Abrechnung formell unwirksam, kam sie zu spät oder wird die Belegeinsicht verweigert, klären Sie mit dem Mieterverein, ob die Zahlung fällig ist und ob Sie den streitigen Betrag zurückhalten dürfen.</li>
<li><b>Unter Vorbehalt zahlen:</b> Erklären Sie bei der Zahlung ausdrücklich, dass Sie sich die Rückforderung einer Überzahlung vorbehalten.</li>
<li><b>Unbeanstandete Teile:</b> Den Teil der Nachzahlung, den Sie nicht bestreiten, sollten Sie bezahlen.</li></ul>
""",
 "faq": [("Muss der Widerspruch per Einschreiben verschickt werden?", "Gesetzlich nicht vorgeschrieben, aber Sie müssen den Zugang im Streitfall beweisen. Ein Einwurf-Einschreiben oder die persönliche Übergabe mit Zeugen ist deshalb sinnvoll."),
         ("Reicht ein pauschaler Widerspruch?", "Nein. Ein Satz wie „Ich widerspreche der Abrechnung“ genügt nicht. Sie müssen die beanstandeten Posten konkret benennen.")],
},
{
 "path": "/belegeinsicht-nebenkostenabrechnung/", "nav": "Belegeinsicht mit Mustertext", "crumb": "Belegeinsicht",
 "article": True, "read": 3, "published": "2026-12-28", "modified": "2026-12-28",
 "title": "Belegeinsicht zur Nebenkostenabrechnung anfordern – mit Mustertext",
 "h1": "Belegeinsicht anfordern: Welche Unterlagen brauche ich?",
 "desc": "So fragen Sie gezielt nach den Belegen für Hauswart, Reinigung oder Heizung. Mit Zahlenbeispiel, Mustertext und einer Checkliste für die Einsicht.",
 "body": """<p>Steht auf Ihrer Abrechnung nur „Hauswart: 360 €“, kennen Sie Ihren Anteil, aber noch nicht die abgerechneten Tätigkeiten. Nach § 556 Abs. 4 BGB können Sie vom Vermieter Einsicht in die zugrunde liegenden Belege verlangen. Er darf sie elektronisch bereitstellen.</p>
<h2>Welche Belege erklären meinen Posten?</h2>
<table><thead><tr><th>Position</th><th>Danach fragen</th><th>Das lässt sich prüfen</th></tr></thead><tbody>
<tr><td>Hauswart</td><td>Rechnung, Leistungsbeschreibung und Aufteilung der Tätigkeiten</td><td>Sind Reparaturen oder Verwaltung enthalten? Wird Treppenreinigung noch einmal berechnet?</td></tr>
<tr><td>Gebäudereinigung</td><td>Rechnungen mit Leistungszeitraum und Objektadresse</td><td>Passen Gebäude, Zeitraum und abgerechnete Summe?</td></tr>
<tr><td>Heizung</td><td>Brennstoff- oder Wärmerechnung und die der Verteilung zugrunde liegenden Verbrauchsdaten</td><td>Wie führen Gebäudekosten und Verteilerschlüssel zu Ihrem Anteil?</td></tr></tbody></table>
<h2>Beispiel: 30 Euro Unterschied beim Hauswart</h2>
<p>Der Hauswart kostet laut Abrechnung 3.600 €. Bei einem vereinbarten Anteil von 10 % entfallen 360 € auf Ihre Wohnung. Angenommen, die Belege weisen davon 300 € für eine bereits enthaltene Reparatur aus. Dann verbleiben 3.300 € für die Verteilung und Ihr Anteil sinkt auf 330 €. Entscheidend ist, ob der Vermieter die Reparatur schon vor der Verteilung herausgerechnet hatte.</p>
<h2>Mustertext für die Anfrage</h2>""" + RECORDS_LETTER + """
<h2>Nach der Einsicht</h2><p>Notieren Sie Belegdatum, Rechnungsbetrag, Verteilerschlüssel und Ihre Rechnung. Bleibt eine Abweichung, nennen Sie den konkreten Posten und den Grund im <a href="/nebenkostenabrechnung-widerspruch-muster/">Widerspruch</a>. Behalten Sie Ihre <a href="/nebenkostenabrechnung-frist/">Einwendungsfrist</a> im Blick, auch wenn Sie noch auf einen Termin warten.</p>""",
 "sources": """<h2>Quellen</h2><ul class="sources"><li><a href="https://www.gesetze-im-internet.de/bgb/__556.html">§ 556 Abs. 3 und 4 BGB – Fristen und Belegeinsicht</a></li><li><a href="https://www.gesetze-im-internet.de/betrkv/__2.html">§ 2 Nr. 14 BetrKV – Kosten des Hauswarts</a></li></ul>""",
},
{
 "modified": "2026-12-28",
 "path": "/ratgeber/", "nav": "", "crumb": "Ratgeber",
 "title": "Ratgeber Nebenkostenabrechnung – Fristen, Kosten, Heizkosten | Kostenlupe",
 "h1": "Ratgeber Nebenkostenabrechnung",
 "desc": "Alles, was Mieter über die Nebenkostenabrechnung wissen müssen: Fristen, nicht umlagefähige Kosten, Heizkosten-Kürzung, Kabel-TV, Betriebskostenspiegel und Musterbrief.",
 "body": '<p>Verständliche Antworten auf die wichtigsten Fragen zur Nebenkosten- und Heizkostenabrechnung. Jeder Ratgeber verlinkt die zugrunde liegenden Gesetze.</p>{{LIST}}',
},
{
 "path": "/impressum/", "nav": "", "crumb": "Impressum", "noindex": True,
 "title": "Impressum | Kostenlupe", "h1": "Impressum", "desc": "Impressum von Kostenlupe.",
 "body": """<p><b>Angaben gemäß § 5 DDG</b></p>
<p>Ali Abuker<br>Werkstraße 12<br>64807 Dieburg</p>
<p><b>Kontakt</b><br>E-Mail: <a href="mailto:kontakt@kostenlupe.com">kontakt@kostenlupe.com</a></p>
<p><b>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</b><br>Ali Abuker, Anschrift wie oben</p>
<p><b>Haftungshinweis</b><br>Die Inhalte dieser Website und die Ergebnisse des Nebenkosten-Checks sind allgemeine Informationen und keine Rechtsberatung. Trotz sorgfältiger Prüfung übernehmen wir keine Gewähr für Vollständigkeit und Aktualität. Für Inhalte externer Links sind ausschließlich deren Betreiber verantwortlich.</p>""",
},
{
 "path": "/datenschutz/", "nav": "", "crumb": "Datenschutz", "noindex": True,
 "title": "Datenschutzerklärung | Kostenlupe", "h1": "Datenschutzerklärung", "desc": "Datenschutzerklärung von Kostenlupe.",
 "body": """<h2>Kurzfassung</h2>
<p>Der Nebenkosten-Check läuft vollständig in Ihrem Browser. Die eingegebenen Zahlen, Namen und Adressen werden <b>nicht an uns oder Dritte übertragen</b>. Damit Ihre Eingaben beim Neuladen nicht verloren gehen, speichert Ihr Browser sie lokal (localStorage). Mit „Alles zurücksetzen“ löschen Sie diese Daten. Wir setzen keine Cookies, keine Analyse- und keine Werbe-Tools ein und laden keine externen Schriftarten.</p>
<h2>Verantwortlicher</h2>
<p>Ali Abuker, Werkstraße 12, 64807 Dieburg, E-Mail: kontakt@kostenlupe.com (siehe <a href="/impressum/">Impressum</a>)</p>
<h2>Hosting</h2>
<p>Diese Website wird bei GitHub Pages gehostet (GitHub Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie Ihre IP-Adresse in Server-Logfiles, um die Seite auszuliefern und vor Missbrauch zu schützen (Art. 6 Abs. 1 lit. f DSGVO). Die Übermittlung in die USA erfolgt auf Grundlage des EU-US Data Privacy Framework bzw. von Standardvertragsklauseln. Details: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub-Datenschutzerklärung</a>.</p>
<h2>Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren.</p>""",
},
]

# Aufräumen: Reste der alten Hero-Vorschau (demo-head bis demo-list) werden nicht mehr ausgegeben.
# Die Zeilen enthalten geschützte Leerzeichen und ließen sich nicht per Textersetzung löschen;
# sie können oben in HOME_BODY von Hand entfernt werden, dann ist auch dieser Block überflüssig.
