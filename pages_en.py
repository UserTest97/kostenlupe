"""English pages for tenants renting in Germany. Route pairs use the German source path."""
from pages import RECORDS_LETTER, PRINTER_END, SAMPLE_LETTER, seg

HOME_FAQ = [
    ("What is a Nebenkostenabrechnung?",
     "It is your landlord’s annual statement of operating costs. It compares your share of the building’s costs with the advance payments you made during the billing period."),
    ("Which figures do I enter?",
     "Use the amounts in the column headed Ihr Anteil or Ihre Kosten. Enter your own advance payments separately. The checker works in euros and uses the German operating cost index for 2024."),
    ("Will anyone receive my statement?",
     "All calculations run in your browser. The form saves a draft on this device. Choose Reset all entries to erase it."),
    ("How do I use the objection letter?",
     "Review the German draft, add your details and decide which points to raise. You can edit, copy, download or print it. You send it to the landlord yourself."),
    ("Can this check settle a dispute?",
     "It flags common problems under German tenancy law. A local tenants’ association (Mieterverein) or a tenancy lawyer can advise on your individual case."),
]

QUESTIONS = [
    ("q-gesamt", "Does each category show the total cost for the building?", "Look for Gesamtkosten alongside your own share."),
    ("q-schluessel", "Does each category explain how costs are divided?", "Look for Verteilerschlüssel, such as floor area, number of occupants or metered use."),
    ("q-vz", "Have your advance payments been deducted?", "Look for Vorauszahlungen."),
    ("q-verbrauch", "Are heating costs based at least partly on metered use?", "Look for Verbrauchskosten on the heating statement."),
    ("q-co2", "Does the heating statement show CO₂ costs and the building classification?", "Relevant for gas, oil and fossil-fuel district heating for billing periods starting from 2023."),
    ("q-info", "Do you receive monthly heating consumption updates?", "With remotely readable meters, these can arrive by app, portal, email or post."),
    ("q-fern", "Can your meters be read remotely?", "A meter reader can take readings without entering the flat."),
    ("q-hauswart", "Are repairs and administration excluded from the caretaker charge?", "Look for a deduction or percentage under Hauswart or Hausmeister."),
    ("q-sonstige", "Does the tenancy agreement name each of the other operating costs?", "Relevant if the statement includes sonstige Betriebskosten."),
]

def questions():
    options = (("ja", "Yes"), ("nein", "No"), ("unklar", "Not sure"))
    return "\n".join(f'<div class="q"><p>{label}<small>{hint}</small></p>{seg(key, options)}</div>'
                     for key, label, hint in QUESTIONS)

HOME_BODY = """
<section class="hero"><div class="wrap stage"><div class="pitch">
<p class="az">Free · No sign-up · German operating cost index 2024</p>
<h1>Check your rental service charges <span>in Germany.</span></h1>
<p class="lead">Have your <i lang="de">Nebenkostenabrechnung</i> handy. Enter your share of the costs to check deadlines, spot charges that belong to the landlord and prepare an objection letter in German.</p>
<div class="btn-row"><a class="btn big" href="#check">Check my statement</a><button type="button" class="btn alt big" id="example-hero">Load example</button></div>
<ol class="how"><li><b>1</b>Enter your figures</li><li><b>2</b>Review the findings</li><li><b>3</b>Prepare your letter</li></ol></div>
<div class="printer"><div class="bon hero-bon">
<p class="c t">*** KOSTENLUPE ***</p><p class="c sm">Example receipt · 68 m² · Gas heating<br>Amounts in euros</p><hr>
<p class="cap">On the statement</p>
<div class="ln"><span>Heating &amp; hot water</span><b>1,180.40</b></div>
<div class="ln"><span>Caretaker</span><b>412.00</b></div>
<div class="ln"><span>Cable TV</span><b>98.40</b></div>
<div class="ln"><span>Administration</span><b>96.00</b></div>
<div class="ln"><span>6 other items</span><b>1,114.90</b></div>
<div class="ln"><span>Advance payments</span><b>−2,040.00</b></div><hr>
<p class="cap">After checking</p>
<div class="ln x"><span>Cable subscription</span><b>−98.40</b></div><p class="why">For service from 1 July 2024</p>
<div class="ln x"><span>Administration</span><b>−96.00</b></div><p class="why">§ 1 Abs. 2 BetrKV</p>
<div class="ln x"><span>Missing CO₂ details (3%)</span><b>−35.41</b></div><p class="why">§ 7 Abs. 4 CO2KostAufG</p>
<div class="zuviel"><span>ESTIMATED OVERCHARGE</span><b>€229.81</b></div>
<div class="ln"><span>Balance on statement</span><b>861.70</b></div>
<div class="ln tot"><span>Estimated balance</span><b>631.89</b></div><hr>
<p class="c sm">Objection period: 12 months from receipt<br>§ 556 Abs. 3 BGB</p><div class="barcode"></div></div>
""" + PRINTER_END + """
</div></section>
<div class="wrap" id="check">
<section class="step" id="step-daten"><div class="step-head">
<h2><span class="n">Step 1/3</span>Statement details</h2>
<p class="sub">You’ll usually find these on the first page. <button type="button" class="btn ghost sm" id="example">Load example</button></p></div>
<div class="step-body"><div class="grid">
<div><label for="abr-beginn">Billing period starts</label><input type="date" id="abr-beginn" data-save></div>
<div><label for="abr-ende">Billing period ends</label><input type="date" id="abr-ende" data-save></div>
<div><label for="zugang">Date you received the statement</label><input type="date" id="zugang" data-save></div>
<div><label for="flaeche">Floor area (m²)</label><input type="text" inputmode="decimal" id="flaeche" placeholder="e.g. 65" data-save></div>
<div><label for="vorauszahlung">Total advance payments (€)</label><input type="text" inputmode="decimal" id="vorauszahlung" placeholder="e.g. 1,800.00" data-save></div>
<div><label for="heizart">Heating system</label><select id="heizart" data-save>
<option value="unklar">Not sure</option><option value="gas">Gas</option><option value="oel">Heating oil</option><option value="fern">District heating</option><option value="wp">Heat pump / electricity</option><option value="pellet">Wood / pellets</option><option value="etage">Individual gas boiler billed separately</option></select></div>
</div></div></section>
<section class="step"><div class="step-head"><h2><span class="n">Step 2/3</span>Your cost items</h2>
<p class="sub">Enter <b>your share</b> in euros from the column marked <i lang="de">Ihr Anteil</i> or <i lang="de">Ihre Kosten</i>. Leave any categories that do not appear on your statement blank.</p></div>
<div class="step-body"><table class="costs"><thead><tr><th class="h-cat">Cost category</th><th>Your share (€)</th><th></th></tr></thead>
<tbody id="cost-rows"></tbody><tfoot><tr class="sum-row"><td>Total</td><td id="cost-sum">€0.00</td><td></td></tr></tfoot></table>
<p class="note" id="cost-diff" aria-live="polite"></p><div class="btn-row">
<select id="add-row-cat" aria-label="Add a cost category"></select><button type="button" class="btn ghost" id="add-row">+ Custom item</button></div></div></section>
<section class="step"><div class="step-head"><h2><span class="n">Step 3/3</span>Check the details</h2>
<p class="sub">Choose “Not sure” for details you cannot find.</p></div><div class="step-body">
""" + questions() + """
<div class="btn-row"><button type="button" class="btn big" id="run">Check my statement</button>
<button type="button" class="btn ghost" id="reset">Reset all entries</button></div>
<p class="privacy">Your entries are processed and saved on this device. Reset all entries to delete the saved draft.</p></div></section>
<section class="step hidden" id="ergebnis" aria-live="polite"><div class="stamp" aria-hidden="true">Checked<small>on this device</small></div>
<h2><span class="n">Check receipt</span>Your results</h2><div class="printer"><div id="findings"></div></div>
<p><a href="/en/inspect-service-charge-records/">Request the records behind these findings – German template</a></p>
<div id="letter-box" class="hidden"><h3>Your objection letter in German</h3>
<p>Choose how to handle the balance, then review and edit the German text before sending it to your landlord.</p>
<p class="note" id="no-letter">The checker found no specific item to dispute. You can still ask to inspect the supporting documents.</p>
<div class="grid">
<div><label for="l-name">Your name</label><input type="text" id="l-name" data-save></div>
<div><label for="l-adresse">Your address</label><input type="text" id="l-adresse" data-save></div>
<div><label for="l-vermieter">Landlord or managing agent and address</label><input type="text" id="l-vermieter" data-save></div>
<div><label for="l-zahlung">What should the letter say about payment?</label><select id="l-zahlung" data-save>
<option value="keine">Leave payment out of the letter</option><option value="zurueck">Withhold the disputed amount for now</option><option value="vorbehalt">Pay subject to reclaiming the amount</option><option value="guthaben">Request payment of my credit</option></select></div></div>
<label for="brief">German letter <small>(editable)</small></label><textarea id="brief" lang="de"></textarea>
<div class="btn-row no-print"><button type="button" class="btn" id="copy-btn">Copy text</button><button type="button" class="btn ghost" id="dl-btn">Save as text file</button><button type="button" class="btn ghost" id="print-btn">Print / PDF</button></div>
<p class="note">Keep a copy and proof of delivery. For advice on a disputed payment, contact a local tenants’ association.</p>
</div></section><pre class="print-only" id="print-letter" lang="de"></pre></div>
<section class="section"><div class="wrap faq-grid"><div><h2>Common questions</h2>
<a class="more" href="/en/guides/">Read the guides for tenants in Germany</a></div><div>{{FAQ}}</div></div></section>
"""


def guide(source, slug, name, headline, desc, body, minutes, published, modified=None):
    return dict(source=source, path=f"/en/{slug}/", nav=name, crumb=name,
                title=f"{headline} | Kostenlupe", h1=headline, desc=desc, body=body,
                article=True, read=minutes, published=published, modified=modified or published)

PAGES = [
    guide("/nebenkostenabrechnung-pruefen/", "service-charge-checklist", "Statement checklist",
          "How to check your service charge statement in seven steps",
          "Work through a German Nebenkostenabrechnung with your tenancy agreement, annual statement and heating bill to hand.",
          """
<ol>
<li><b>Check delivery.</b> Note the date you received the statement and the last day of the billing period. Use the <a href="/en/billing-deadlines/">deadlines guide</a> to distinguish the landlord’s deadline from yours.</li>
<li><b>Count the months.</b> Operating costs are settled annually. Investigate a period longer than twelve months and check your occupancy dates if you moved.</li>
<li><b>Reconcile your share.</b> For each item, find the building total (Gesamtkosten), the allocation key (Verteilerschlüssel) and your share (Ihr Anteil). Check the total advance payments deducted against your own records.</li>
<li><b>Read the charge descriptions.</b> Compare them with your tenancy agreement. Repairs and administration are common <a href="/en/landlord-costs/">landlord costs</a>.</li>
<li><b>Check the allocation.</b> For a floor-area split, divide your flat’s area by the building’s relevant total area. Multiply by the building cost and compare with your line on the statement. Look for vacant flats omitted from the calculation.</li>
<li><b>Open the heating statement.</b> Look for a metered consumption share and, where applicable, the CO₂ split. The <a href="/en/heating-cost-reductions/">heating guide</a> explains possible deductions.</li>
<li><b>Compare like with like.</b> Divide your charge by your floor area and the number of months. Compare it with the <a href="/en/operating-cost-index/">German operating cost index</a>. A large difference is a reason to ask for invoices.</li></ol>
<p>For a disputed item, note its name, amount and your reason. The checker can insert these findings into a <a href="/en/objection-letter/">German objection letter</a>.</p>""", 3, "2026-12-28"),
    guide("/nebenkostenabrechnung-frist/", "billing-deadlines", "Billing deadlines",
          "When must a German service charge statement arrive?",
          "Work out the landlord’s billing deadline and your own objection period from the dates on your statement.",
          """
<h2>Start with two dates</h2>
<table><thead><tr><th>Whose deadline?</th><th>What starts the clock?</th><th>Usual period</th></tr></thead><tbody>
<tr><td>Landlord issuing the annual statement</td><td>End of the billing period</td><td>12 months</td></tr>
<tr><td>Tenant raising objections</td><td>Receipt of the statement (Zugang)</td><td>12 months</td></tr></tbody></table>
<p>For a billing year ending 31 December 2025, the statement normally has to reach you by 31 December 2026 (§ 556 Abs. 3 BGB). Keep the envelope or email and record when it arrived.</p>
<h2>If the landlord is late</h2><p>An additional demand is generally excluded unless the landlord was not responsible for the delay. A credit in your favour remains payable.</p>
<h2>What if my 2025 statement arrives in January 2027?</h2>
<p>Suppose the billing year ended on 31 December 2025 and the letter first arrived on 5 January 2027. Keep the envelope and ask why it arrived after the ordinary deadline. If the landlord was responsible for the delay, a further demand is generally excluded under § 556 Abs. 3 Satz 3 BGB. Any credit is still yours.</p>
<p>For example, €750 for water plus €50 for administration, less €700 in advance payments, gives an initial balance of €100. Removing administration leaves €50. Whether the landlord can collect that €50 depends separately on the deadline and circumstances. The checker flags timing for review.</p>
<h2>If you want to object</h2><p>If you received the statement on 15 October 2026, the ordinary objection period runs to 15 October 2027. Send specific objections early and keep proof of receipt. Exceptions may apply if the delay was beyond your control or the statement was formally defective. The objection period is separate from the question of when payment is due.</p>
<p>Use the <a href="/en/objection-letter/">German letter template</a> to identify the items you dispute.</p>""", 2, "2026-12-28"),
    guide("/nicht-umlagefaehige-nebenkosten/", "landlord-costs", "Landlord costs",
          "Which operating costs can a German landlord pass on?",
          "Recognise recoverable running costs and spot administration, repairs or reserves on your annual statement.",
          """
<p>First check what your tenancy agreement says about operating costs. The categories in § 2 BetrKV cover recurring costs of running the building. A bill paid by the landlord is not automatically a tenant charge.</p>
<h2>German terms to look for</h2>
<table><thead><tr><th>On your statement</th><th>What to check</th></tr></thead><tbody>
<tr><td>Grundsteuer, Wasser, Müllabfuhr</td><td>Property tax, water and waste collection can be operating costs. Check the agreed allocation and your share.</td></tr>
<tr><td>Hauswart / Hausmeister</td><td>Cleaning and supervision may be charged. Ask for the breakdown if it also includes repairs or administrative work.</td></tr>
<tr><td>Verwaltungskosten</td><td>Management, bookkeeping, postage and bank administration are landlord costs (§ 1 Abs. 2 BetrKV).</td></tr>
<tr><td>Instandsetzung / Rücklage</td><td>Repairing an existing defect or setting aside money for future repairs is excluded. Routine servicing of equipment can be a separate running cost.</td></tr>
<tr><td>Sonstige Betriebskosten</td><td>Ask which specific recurring service was named in your tenancy agreement.</td></tr></tbody></table>
<h2>Example</h2><p>A lift invoice includes routine servicing and replacement of a broken motor. Ask to inspect the invoice and have the repair share removed. Identify the item and amount when you object.</p>""", 2, "2026-12-28"),
    guide("/heizkosten-kuerzen/", "heating-cost-reductions", "Heating deductions",
          "When can you reduce a German heating charge?",
          "Check consumption-based billing, CO₂ disclosure and monthly updates before working out a heating deduction.",
          """
<h2>Consumption-based billing</h2><p>Where the Heizkostenverordnung applies, heating costs generally have a consumption-based share of 50–70%. If the landlord instead allocates everything by floor area in breach of those rules, § 12 Abs. 1 HeizkostenV provides a 15% reduction. Apply it to your heating share. For €1,600 of heating, 15% is €240.</p>
<h2>CO₂ costs</h2><p>For covered fuel and heat supplies in billing periods beginning from 2023, look for the building’s CO₂ classification, the calculation and your share. Missing required information may entitle you to deduct 3% of your heating share (§ 7 Abs. 4 CO2KostAufG). Check the energy source for district heating.</p>
<h2>Monthly consumption information</h2><p>If your equipment can be read remotely, check whether you received monthly usage updates by app, portal, email or post (§ 6a HeizkostenV). Missing required information may give rise to a 3% reduction under § 12 HeizkostenV.</p>
<h2>Older meters from 2027</h2><p>The general retrofit deadline is 31 December 2026 (§ 5 HeizkostenV). Exceptions exist. Ask whether the obligation applies to your building before claiming a reduction for a later period. The checker flags this for review.</p>
<p>Identify the affected charge, legal basis and amount in your objection. Check any combination of deductions against your own circumstances.</p>""", 3, "2026-12-28"),
    guide("/kabelgebuehren-nebenkosten/", "cable-tv-fees", "Cable TV charges",
          "Cable TV charges on a German rental statement",
          "Find collective cable TV subscription charges and check which part of the billing period falls after June 2024.",
          """
<p>Look for Breitbandkabel, Kabelanschluss or TV-Versorgung. Until 30 June 2024 landlords could generally include a collective cable subscription in operating costs. From 1 July 2024 tenants can choose and pay for a subscription themselves.</p>
<h2>A statement that spans July 2024</h2><p>Ask which months the invoice covers. On a January–December 2024 statement, a subscription fee covering the whole year needs separating. The checker estimates the post-cut-off portion by days. The provider’s invoice gives the actual figure.</p>
<h2>Later statements</h2><p>Query collective subscription fees for service after the cut-off. Distinguish the TV subscription from eligible technical operating costs or the separately regulated fibre provision fee (§ 72 TKG). Ask for an itemised invoice if the label is unclear.</p>""", 2, "2026-12-28"),
    guide("/betriebskostenspiegel/", "operating-cost-index", "Cost benchmarks",
          "Compare your bill with Germany’s 2024 operating cost index",
          "Use the Deutscher Mieterbund figures in euros per square metre per month to put individual charges in context.",
          """
<p>The national average for 2024 was €2.67 per m² per month. For an 80 m² flat that is €2,563.20 for a full year. Compare a single category by dividing your share by your floor area and the number of months billed.</p>
<table><thead><tr><th>Cost category</th><th>Average €/m² per month</th></tr></thead><tbody>
<tr><td>Heating and hot water</td><td>1.32</td></tr><tr><td>Caretaker</td><td>0.32</td></tr>
<tr><td>Property and liability insurance</td><td>0.31</td></tr><tr><td>Water and wastewater</td><td>0.29</td></tr>
<tr><td>Building cleaning</td><td>0.21</td></tr><tr><td>Lift</td><td>0.20</td></tr>
<tr><td>Property tax</td><td>0.18</td></tr><tr><td>Waste collection</td><td>0.16</td></tr>
<tr><td>Garden upkeep</td><td>0.15</td></tr><tr><td>Cable / antenna</td><td>0.07</td></tr>
<tr><td>Other operating costs</td><td>0.07</td></tr><tr><td>Communal lighting</td><td>0.06</td></tr>
<tr><td>Street cleaning</td><td>0.04</td></tr><tr><td>Chimney sweeping</td><td>0.04</td></tr></tbody></table>
<p>Each category average covers homes where that cost occurred, so the entries do not add up to €2.67. These are comparison figures for the 2024 billing year. An unusually high charge is a reason to inspect the records, rather than a legal cap.</p>""", 2, "2026-12-28"),
    guide("/nebenkostenabrechnung-widerspruch-muster/", "objection-letter", "Objection letter",
          "Object to your service charge statement in German",
          "Use a German objection letter with English instructions to dispute specific charges and request the underlying invoices.",
          """
<h2>Prepare the details</h2><p>Enter your name, the landlord’s address, the billing period and the date the statement arrived. List each disputed item with the amount and reason. A general objection alone may be insufficient. Check your <a href="/en/billing-deadlines/">objection deadline</a>.</p>
<p>If you need an invoice first, use the <a href="/en/inspect-service-charge-records/">German request for supporting documents</a>.</p>
<h2>German template</h2><p>Replace the square brackets. The optional placeholder lets you add a sentence about the disputed payment. Remove it if you do not need it.</p>
""" + SAMPLE_LETTER + """
<h2>Choose how to handle payment</h2><p>The checker offers four wording options: withhold for now, pay subject to reclaiming the amount, request a credit, or omit the payment paragraph. Pay attention to undisputed sums. A tenants’ association can advise you before you withhold money.</p>
<p>Send the signed letter in a way that lets you prove delivery, for example by Einwurf-Einschreiben, and keep a copy.</p>""", 2, "2026-12-28"),
    guide("/belegeinsicht-nebenkostenabrechnung/", "inspect-service-charge-records", "Inspecting invoices",
          "How to request the documents behind your German service charge bill",
          "Find out which invoices to ask for, check a caretaker charge and use a German request template.",
          """<p>If your statement says only “Hauswart: €360”, ask to inspect the records behind that figure. Under § 556 Abs. 4 BGB the landlord must grant access on request and may provide the documents electronically.</p>
<h2>Which records do you need?</h2><ul><li><b>Caretaker:</b> ask for the invoice, the description of the work and the split between ordinary duties and repairs.</li><li><b>Cleaning:</b> match the address and service period on the invoice with your building and billing year.</li><li><b>Heating:</b> compare the energy supplier’s invoice and consumption figures with the building total and the allocation used for your flat.</li></ul>
<h2>Example: a €30 difference</h2><p>Your share of a €3,600 caretaker bill at 10% is €360. If that total includes €300 for a repair which has not yet been deducted, the amount to divide is €3,300. Your share would be €330. Check whether the landlord already excluded the repair.</p>
<h2>German request template</h2><p>Replace the brackets with your billing period, address, item and amount. Specify the records you want to inspect.</p>""" + RECORDS_LETTER + """
<h2>After inspecting the records</h2><p>Write down the invoice date, amount and your calculation. If a difference remains, use the <a href="/en/objection-letter/">objection letter</a> to explain it. Keep track of your <a href="/en/billing-deadlines/">objection deadline</a> while you wait for an appointment.</p>""", 3, "2026-12-28"),
    dict(modified="2026-12-28", source="/ratgeber/", path="/en/guides/", nav="", crumb="Guides", title="German rental service charge guides | Kostenlupe",
         h1="Service charge guides for tenants in Germany",
         desc="Read about billing deadlines, operating costs, German heating rules and writing to your landlord.",
         body="<p>Use these guides with your annual statement. The German terms help you find each item on your paperwork.</p>{{LIST}}"),
]
