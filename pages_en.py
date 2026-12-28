"""English pages for tenants renting in Germany. Route pairs use the German source path."""
from pages import RECORDS_LETTER, PRINTER_END, SAMPLE_LETTER, seg

HOME_FAQ = [
    ("How common are mistakes in service charge statements?",
     "Common problems include administration or repair charges, the wrong method of dividing costs, cable TV subscription fees after 30 June 2024 and missing CO₂ information. A large balance is a good reason to check the figures."),
    ("Is the check really free?",
     "Yes. You can use it without an account or an upload. Calculations run in your browser and your entries stay on this device. Choose “Reset all entries” to delete the saved draft."),
    ("How long do I have to object?",
     "You normally have 12 months from the date you receive the statement (§ 556 Abs. 3 Sätze 5–6 BGB). After that, you can generally only raise objections if the delay was beyond your control. The checker shows the calculated deadline."),
    ("Do I have to pay the balance while I dispute it?",
     "It depends. A formal defect can affect when payment falls due. If your landlord refuses access to supporting documents, you may be entitled to withhold payment temporarily. A statement that arrives more than 12 months after the billing period ends generally rules out an extra charge unless the delay was beyond the landlord’s control. You can also pay while expressly reserving the right to claim a refund. Get advice before withholding money."),
    ("Can the checker replace a lawyer or a tenants’ association?",
     "No. It flags common problems and gives general information. For advice on a large bill or a dispute, contact a local tenants’ association (Mieterverein) or a lawyer specialising in German tenancy law."),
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
<h1>Check your German service charge statement. <span>Get a breakdown.</span></h1>
<p class="lead">Enter your share of the costs from your annual statement (<i lang="de">Nebenkostenabrechnung</i>). Check deadlines, spot costs your landlord should cover and see whether you can reduce your heating bill. Get a draft objection letter in German.</p>
<div class="btn-row"><a class="btn big" href="#check">Check my statement</a><button type="button" class="btn alt big" id="example-hero">Load example</button></div>
<ol class="how"><li><b>1</b>Enter your figures</li><li><b>2</b>Review the findings</li><li><b>3</b>Send your letter</li></ol></div>
<div class="printer"><div class="bon hero-bon" role="img" aria-label="Example for a 68 m² flat with gas heating. The landlord asks for €861.70. Deducting €98.40 for cable TV, €96 for administration and €35.41 for missing CO₂ information gives an estimated saving of €229.81 and a balance of €631.89.">
<p class="c t">*** KOSTENLUPE ***</p><p class="c sm">Sample review · 68 m² · Gas heating<br>Free · No upload · Amounts in euros</p><hr>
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
<p class="c sm">Objection period: 12 months from receipt<br>§ 556 Abs. 3 BGB</p><div class="barcode"></div><p class="c sm">Thank you for checking your statement.</p></div>
""" + PRINTER_END + """
</div></section>
<div class="wrap" id="check">
<section class="step" id="step-daten"><div class="step-head">
<h2><span class="n">Step 1/3</span>Statement details</h2>
<p class="sub">You’ll usually find these on the first page. <button type="button" class="btn ghost sm" id="example">Load example</button></p></div>
<div class="step-body"><div class="grid">
<div><label for="abr-beginn">Billing period starts</label><input type="date" id="abr-beginn" data-save></div>
<div><label for="abr-ende">Billing period ends</label><input type="date" id="abr-ende" data-save></div>
<div><label for="zugang">Date you received the statement <small>(post or email)</small></label><input type="date" id="zugang" data-save></div>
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
<p class="sub">Choose “Not sure” if you cannot find a detail. We’ll show you what to check.</p></div><div class="step-body">
""" + questions() + """
<div class="btn-row"><button type="button" class="btn big" id="run">Check my statement</button>
<button type="button" class="btn ghost" id="reset">Reset all entries</button></div>
<p class="privacy">Your entries are processed and saved on this device. Reset all entries to delete the saved draft.</p></div></section>
<section class="step hidden" id="ergebnis" aria-live="polite"><div class="stamp" aria-hidden="true">Checked<small>on this device</small></div>
<h2><span class="n">Review summary</span>Your results</h2><div class="printer"><div id="findings"></div></div>
<p><a href="/en/inspect-service-charge-records/">Request the records behind these findings – German template</a></p>
<div id="letter-box" class="hidden"><h3>Your objection letter in German</h3>
<p>Choose how to handle the balance, then review and edit the German text before sending it to your landlord.</p>
<p class="note" id="no-letter">The checker found no specific item to dispute. You can still ask to inspect the supporting documents.</p>
<div class="grid">
<div><label for="l-name">Your name</label><input type="text" id="l-name" data-save></div>
<div><label for="l-adresse">Your address</label><input type="text" id="l-adresse" data-save></div>
<div><label for="l-vermieter">Landlord or managing agent and address</label><input type="text" id="l-vermieter" data-save></div>
<div><label for="l-zahlung">What should the letter say about payment?</label><select id="l-zahlung" data-save>
<option value="keine">Leave payment out of the letter</option><option value="zurueck">Withhold the disputed amount for now</option><option value="vorbehalt">Pay while reserving the right to claim a refund</option><option value="guthaben">Request payment of my credit</option></select></div></div>
<label for="brief">German letter <small>(editable)</small></label><textarea id="brief" lang="de"></textarea>
<div class="btn-row no-print"><button type="button" class="btn" id="copy-btn">Copy text</button><button type="button" class="btn ghost" id="dl-btn">Save as text file</button><button type="button" class="btn ghost" id="print-btn">Print / PDF</button></div>
<p class="note">Keep a copy and proof of delivery, for example by using <i lang="de">Einwurf-Einschreiben</i> (registered post with recorded delivery to the mailbox). This is general information. For legal advice on a disputed payment, contact a local tenants’ association.</p>
</div></section><pre class="print-only" id="print-letter" lang="de"></pre></div>
<section class="section"><div class="wrap">
<h2>Four common mistakes in service charge statements</h2>
<p class="sec-sub">The checker looks for all four. Here’s where to look on your statement.</p>
<div class="errs">
<div class="card"><span class="chip">12-month deadline</span><h3>The statement arrived late</h3><p>If it arrives more than 12 months after the billing period ends, your landlord generally loses the right to collect an additional payment. <a href="/en/billing-deadlines/">Check the deadlines</a></p></div>
<div class="card"><span class="chip">Landlord’s costs</span><h3>Charges the landlord should cover</h3><p>Look for administration, repairs, bank fees and contributions to reserves. <a href="/en/landlord-costs/">See the full list</a></p></div>
<div class="card"><span class="chip">Since July 2024</span><h3>Cable TV subscriptions</h3><p>Collective cable TV subscriptions for service from 1 July 2024 can no longer be charged through operating costs. <a href="/en/cable-tv-fees/">Check cable fees</a></p></div>
<div class="card"><span class="chip">Possible reductions</span><h3>Heating charges may be 3% or 15% lower</h3><p>Check the CO₂ split, monthly updates and metered consumption. From 2027, check older meters too. <a href="/en/heating-cost-reductions/">See when reductions apply</a></p></div>
</div></div></section>
<section class="section"><div class="wrap faq-grid"><div><h2>Common questions</h2>
<p class="sec-sub">For detailed explanations, examples and the relevant German laws, see the guides.</p>
<a class="more" href="/en/guides/">Read the guides for tenants in Germany</a></div><div>{{FAQ}}</div></div></section>
<section class="section"><div class="wrap"><div class="cta">
<p>Usually 12 months to object. <mark>Five minutes</mark> to check.<small>Free, with no sign-up. Your figures stay on your device.</small></p>
<a class="btn big" href="#check">Check my statement</a>
</div></div></section>
"""


def guide(source, slug, name, headline, desc, body, minutes, faq=(), *, title=None):
    return dict(source=source, path=f"/en/{slug}/", nav=name, crumb=name,
                title=f"{title or headline} | Kostenlupe", h1=headline, desc=desc, body=body,
                article=True, read=minutes, published="2026-12-28", modified="2026-12-28", faq=faq)


PAGES = [
    guide("/nebenkostenabrechnung-pruefen/", "service-charge-checklist", "Statement checklist",
          "How to check your service charge statement in seven steps",
          "Check your German Nebenkostenabrechnung for missed deadlines, allocation errors and unexpected heating charges. See what to do if a figure looks wrong.",
          """
<div class="tldr"><b>At a glance</b><ul>
<li>Find the billing dates and your deadline for raising objections.</li>
<li>Check the required details, each cost item and the heating statement.</li>
<li>Compare your figures with national averages and ask to see the invoices if anything looks unusual.</li></ul></div>
<p>Your <i lang="de">Nebenkostenabrechnung</i> compares your share of the building’s annual running costs with the advance payments you made. Have the statement, your tenancy agreement and the heating bill to hand.</p>
<h2>1. Did the statement arrive on time?</h2>
<p>Your landlord normally has 12 months from the end of the billing period to get the statement to you (§ 556 Abs. 3 Satz 2 BGB). For the 2025 calendar year, the deadline is 31 December 2026. A late statement generally rules out an additional payment unless the delay was beyond the landlord’s control. You still keep any credit. <a href="/en/billing-deadlines/">Check both deadlines</a>.</p>
<h2>2. Does the billing period cover at most 12 months?</h2>
<p>Find the start and end dates under <i lang="de">Abrechnungszeitraum</i>. Billing is annual. If the statement covers 13 or 18 months, ask why.</p>
<h2>3. Can you follow the calculation?</h2>
<p>Check for the following details, based on the usual requirements of the German Federal Court of Justice (BGH).</p>
<ul><li>The billing period</li><li>The building’s total cost for each category (<i lang="de">Gesamtkosten</i>)</li>
<li>A clear explanation of how costs are divided (<i lang="de">Verteilerschlüssel</i>)</li>
<li>Your share of each cost (<i lang="de">Ihr Anteil</i>)</li><li>A deduction for the advance payments you made (<i lang="de">Vorauszahlungen</i>)</li></ul>
<p>If essential information is missing, a formal defect may prevent payment falling due for the affected charges until the statement is corrected. Check payments against your bank records too. A wrong amount can be a calculation error even if the statement is formally valid.</p>
<h2>4. Are any of the charges the landlord’s responsibility?</h2>
<p>Check the tenancy agreement and <a href="https://www.gesetze-im-internet.de/betrkv/__2.html">§ 2 BetrKV</a>. Administration, repairs, building maintenance, bank fees and reserves fall outside operating costs. Look for collective cable TV subscriptions covering dates from 1 July 2024. <a href="/en/landlord-costs/">See all 17 categories</a>.</p>
<h2>5. Does the allocation match your agreement?</h2>
<p>If your agreement uses floor area, question a switch to the number of occupants. Divide your flat’s area by the building’s relevant total area and multiply by the cost. Check both areas. Leaving vacant flats out of the total could shift the landlord’s share onto other tenants.</p>
<h2>6. Were heating costs calculated correctly?</h2>
<p>Usually, 50–70% of heating and hot water costs depend on metered use. For covered billing periods starting in 2023 or later, check how CO₂ costs were split. Certain errors can entitle you to a 3% or 15% reduction. <a href="/en/heating-cost-reductions/">Work out the possible reduction</a>.</p>
<h2>7. How do your charges compare?</h2>
<p>Divide each charge by your floor area and the months billed. The German Tenants’ Association reported average total operating costs of €2.67 per m² per month for 2024. If one item costs twice the <a href="/en/operating-cost-index/">average for its category</a>, ask to see the invoice before drawing conclusions.</p>
<h2>What if you find an error?</h2>
<p>Write down the disputed item, amount and reason. Ask to <a href="/en/inspect-service-charge-records/">inspect the records</a>. Use the <a href="/en/objection-letter/">German objection template</a> or let the checker draft a letter with your findings.</p>""", 3, [
        ("Who can check my statement?",
         "You can check it yourself, use an online service or consult a tenancy lawyer. A tenants’ association (Mieterverein) usually requires membership. The Kostenlupe checker is a free first step."),
        ("May I see the supporting documents?",
         "Yes. You can ask to inspect them under § 556 Abs. 4 BGB and § 259 BGB. Your landlord can provide them electronically. If you inspect them at the landlord’s or managing agent’s office, you can generally photograph the documents."),
    ], title="Check your service charge bill in 7 steps"),
    guide("/nebenkostenabrechnung-frist/", "billing-deadlines", "Billing deadlines",
          "When must a German service charge statement arrive?",
          "Find the landlord’s billing deadline, your objection period and what to do if your 2025 statement arrives in January 2027.",
          """
<div class="tldr"><b>Two different deadlines</b><ul>
<li>The landlord normally has 12 months from the end of the billing period to deliver the statement.</li>
<li>You normally have 12 months from receipt to raise objections.</li>
<li>If the statement arrives late, an extra charge is generally excluded. Any credit remains yours.</li></ul></div>
<h2>When must the landlord deliver the statement?</h2>
<p>Under § 556 Abs. 3 Satz 2 BGB, the key date is when the statement reaches you (<i lang="de">Zugang</i>). The date printed on the letter alone cannot establish that.</p>
<table><thead><tr><th>Billing period</th><th>Usual deadline for receipt</th></tr></thead><tbody>
<tr><td>1 Jan 2025 – 31 Dec 2025</td><td>31 Dec 2026</td></tr>
<tr><td>1 Jul 2025 – 30 Jun 2026</td><td>30 Jun 2027</td></tr>
<tr><td>1 Jan 2026 – 31 Dec 2026</td><td>31 Dec 2027</td></tr></tbody></table>
<h2>When is the 2025 statement due?</h2>
<p>For a billing year ending 31 December 2025, the statement normally has to reach you by 31 December 2026. If the period ends in a different month, the deadline shifts accordingly. Enter the end date and date of receipt in the <a href="/en/#check">free checker</a>.</p>
<p>A late demand for extra payment is generally excluded unless the delay was beyond the landlord’s control (§ 556 Abs. 3 Satz 3 BGB). A delayed municipal property tax assessment could be a reason. The landlord still owes you any credit.</p>
<h2>What if my 2025 statement arrives in January 2027?</h2>
<p>Suppose the billing year ended on 31 December 2025 and the letter first arrived on 5 January 2027. Keep the envelope and ask why it arrived late. If the landlord was responsible for the delay, they generally cannot collect an extra payment.</p>
<p>For example, €750 for water plus €50 for administration, less €700 in advance payments, gives an initial balance of €100. Removing administration leaves €50. Whether the landlord can collect that €50 depends separately on the deadline and circumstances. The checker flags timing for review.</p>
<h2>How long do I have to object?</h2>
<p>You usually have 12 months from receipt (§ 556 Abs. 3 Sätze 5–6 BGB). If you received the statement on 15 October 2026, the ordinary deadline is 15 October 2027. Late objections may be allowed if the delay was beyond your control. Otherwise even charges the landlord should have covered can become difficult to contest (BGH, VIII ZR 209/15).</p>
<blockquote>A formal defect, such as missing building totals or an essential allocation method, can prevent the objection period starting for affected charges (BGH, 8 December 2010, VIII ZR 27/10).</blockquote>
<p>Use the <a href="/en/objection-letter/">German objection template</a>. Send it early and keep proof of delivery, for example by using <i lang="de">Einwurf-Einschreiben</i>.</p>
<h2>When must I pay an outstanding balance?</h2>
<p>Payment can fall due when a formally valid statement reaches you. The 12-month objection period does not extend the payment deadline. Check the payment terms promptly. If the landlord refuses a justified request to inspect records, you may have a temporary right to withhold payment (BGH, VIII ZR 118/19). Get advice before doing so.</p>""", 3, [
        ("Does the deadline also apply to statements sent by email?",
         "Check the agreed method of delivery. If email is accepted, keep the message and record when it reached your inbox and was available to read."),
        ("What if the landlord never sends a statement?",
         "Request it in writing. During the tenancy you may be entitled to withhold ongoing advance payments until the statement arrives. After moving out, a refund may be possible in limited cases, particularly if you had no earlier opportunity to withhold those payments (BGH, VIII ZR 315/11). Seek advice first."),
    ], title="German service charge deadlines for tenants"),
    guide("/nicht-umlagefaehige-nebenkosten/", "landlord-costs", "Landlord costs",
          "Which operating costs can a German landlord pass on?",
          "Look up all 17 operating cost categories, spot repairs and administration fees and check the caretaker’s bill against your tenancy agreement.",
          """
<div class="tldr"><b>At a glance</b><ul>
<li>Check the 17 categories in § 2 BetrKV and what your tenancy agreement allows.</li>
<li>Administration, repairs, building maintenance and reserves are the landlord’s responsibility.</li>
<li>Collective cable TV subscriptions cannot be passed on as operating costs for service from 1 July 2024.</li></ul></div>
<h2>Which costs can be shared under § 2 BetrKV?</h2>
<p>The numbers in the first column correspond to the German Operating Costs Ordinance. Related categories are grouped together. Look for the German labels on your statement.</p>
<table><thead><tr><th>No.</th><th>Cost category</th><th>What to check</th></tr></thead><tbody>
<tr><td>1</td><td>Property tax</td><td>Look for Grundsteuer.</td></tr>
<tr><td>2–3</td><td>Water supply and drainage</td><td>Water meter rental and calibration can be included.</td></tr>
<tr><td>4–6</td><td>Heating and hot water</td><td>Check the <a href="/en/heating-cost-reductions/">heating rules</a>.</td></tr>
<tr><td>7</td><td>Lift</td><td>Operation and routine servicing qualify. Repairs are excluded.</td></tr>
<tr><td>8</td><td>Street cleaning and waste collection</td><td>Look for Straßenreinigung and Müllabfuhr.</td></tr>
<tr><td>9</td><td>Building cleaning and pest control</td><td>Check for duplicate caretaker charges.</td></tr>
<tr><td>10</td><td>Garden upkeep</td><td>Initial planting is excluded.</td></tr>
<tr><td>11</td><td>Communal lighting</td><td>Check what Allgemeinstrom covers.</td></tr>
<tr><td>12</td><td>Chimney sweeping</td><td>Check whether this already appears under heating.</td></tr>
<tr><td>13</td><td>Property and liability insurance</td><td>Legal expenses and separate rent default cover are excluded.</td></tr>
<tr><td>14</td><td>Caretaker (Hauswart or Hausmeister)</td><td>Exclude repairs and administration.</td></tr>
<tr><td>15</td><td>Shared aerial or broadband network</td><td>Distinguish technical costs from <a href="/en/cable-tv-fees/">cable TV subscriptions</a>.</td></tr>
<tr><td>16</td><td>Shared laundry facilities</td><td>Check the running costs of the equipment.</td></tr>
<tr><td>17</td><td>Other operating costs</td><td>Look for each specific service in your tenancy agreement.</td></tr></tbody></table>
<h2>Which costs should the landlord cover?</h2>
<ul>
<li><b>Administration</b> includes property management, bookkeeping, bank charges, postage and reminder fees (§ 1 Abs. 2 Nr. 1 BetrKV).</li>
<li><b>Repairs and maintenance</b> include fixing a faulty lift or boiler and repainting the stairwell (§ 1 Abs. 2 Nr. 2 BetrKV). If a lift invoice includes servicing and a replacement motor, ask for a breakdown.</li>
<li><b>Reserves</b> include contributions to a maintenance fund (<i lang="de">Instandhaltungsrücklage</i>).</li>
<li><b>Insurance</b> for legal expenses or a separate policy against unpaid rent is excluded.</li>
<li><b>Vacant flats</b> still count when dividing costs by floor area. The landlord bears their share.</li>
<li><b>Collective cable TV subscriptions</b> are excluded from 1 July 2024.</li>
<li><b>One-off purchases</b> include the initial installation of smoke alarms. Recurring servicing can be treated differently.</li></ul>
<h2>What does the caretaker charge cover?</h2>
<p>Cleaning, upkeep and supervision may be charged. Repairs and administration must be separated out. Ask to <a href="/en/inspect-service-charge-records/">inspect the contract and invoices</a> to see how the work was divided.</p>
<p>Raise objections within <a href="/en/billing-deadlines/">12 months of receipt</a>, even for costs that should have been excluded. Exceptions may apply if the delay was beyond your control (§ 556 Abs. 3 Satz 6 BGB).</p>""", 3, [
        ("Can the landlord charge me for smoke alarms?",
         "Routine servicing may qualify if agreed as an operating cost in the tenancy agreement. Rental fees for the devices themselves are excluded (BGH, 11 May 2022, VIII ZR 379/20)."),
        ("Do I have to pay for a caretaker I never see?",
         "Generally yes, if your agreement covers the service and the work was done. You can ask for supporting records and evidence of the work performed."),
    ], title="Which costs can a landlord pass on in Germany?"),
    guide("/heizkosten-kuerzen/", "heating-cost-reductions", "Heating deductions",
          "When can you reduce your heating bill by 3% or 15%?",
          "Check the ten CO₂ bands, metered heating costs, monthly updates and the 2027 rules for older meters in German rental homes.",
          """
<div class="tldr"><b>Possible reductions</b><ul>
<li><b>15%</b> if required consumption-based billing is missing.</li>
<li><b>3%</b> if the required CO₂ allocation or details are missing.</li>
<li><b>3%</b> if required monthly consumption updates are missing.</li>
<li><b>3%</b> from 2027 if older meters should have been upgraded for remote readings and no exception applies.</li>
<li>Use your share of the affected costs. Check each entitlement before combining reductions.</li></ul></div>
<h2>15% for missing consumption-based billing</h2>
<p>Where the German Heating Costs Ordinance (<i lang="de">Heizkostenverordnung</i>) applies, 50–70% of heating and hot water costs generally depend on metered use. If your landlord uses floor area alone in breach of these rules, you may reduce your share by 15% (§ 12 Abs. 1 Satz 1 HeizkostenV).</p>
<p>For example, if your heating share is €1,600, the reduction is €240. Use the full affected heating share before deducting advance payments, even if the outstanding balance is smaller.</p>
<h2>3% for missing CO₂ information</h2>
<p>For covered billing periods starting in 2023 or later, tenants and landlords share the CO₂ costs of fuels such as gas and heating oil. For district heating, check the energy source. The higher the emissions per square metre, the larger the landlord’s usual share. Look for your share, the building classification and the calculation. Missing required details can entitle you to deduct 3% of your heating share (§ 7 Abs. 4 CO2KostAufG).</p>
<p>Use the <a href="https://www.gesetze-im-internet.de/co2kostaufg/anlage.html">standard residential bands</a> below for CO₂ costs alone. Special rules may affect your building.</p>
<table><thead><tr><th>Building emissions (kg CO₂/m² per year)</th><th>Tenant’s share</th><th>Landlord’s share</th></tr></thead><tbody>
<tr><td>Below 12</td><td>100%</td><td>0%</td></tr>
<tr><td>12 to under 17</td><td>90%</td><td>10%</td></tr>
<tr><td>17 to under 22</td><td>80%</td><td>20%</td></tr>
<tr><td>22 to under 27</td><td>70%</td><td>30%</td></tr>
<tr><td>27 to under 32</td><td>60%</td><td>40%</td></tr>
<tr><td>32 to under 37</td><td>50%</td><td>50%</td></tr>
<tr><td>37 to under 42</td><td>40%</td><td>60%</td></tr>
<tr><td>42 to under 47</td><td>30%</td><td>70%</td></tr>
<tr><td>47 to under 52</td><td>20%</td><td>80%</td></tr>
<tr><td>52 or more</td><td>5%</td><td>95%</td></tr></tbody></table>
<h2>3% for missing monthly consumption updates</h2>
<p>With remotely readable equipment, your landlord must generally provide monthly usage information, for example by app, portal, email or post (§ 6a HeizkostenV). Missing required information may entitle you to a 3% reduction under § 12 HeizkostenV.</p>
<h2>3% for older meters from 2027</h2>
<p>The general deadline to upgrade older heat meters and radiator cost allocators for remote readings is 31 December 2026 (§ 5 Abs. 3 HeizkostenV). Technical impossibility or undue hardship can justify an exception. If the duty applies and the equipment still cannot be read remotely from 1 January 2027, a 3% reduction may apply. For calendar-year billing, look at the 2027 statement, usually received in 2028.</p>
<h2>How do I claim a reduction?</h2>
<p>Tell your landlord in writing which charge is affected, why you are claiming a reduction and how you calculated it. The <a href="/en/#check">free checker</a> estimates deductions and prepares a <a href="/en/objection-letter/">German letter</a>. Review any warnings before sending it.</p>""", 3, [
        ("Do these rules apply to a heat pump?",
         "The CO₂ split for fuels such as gas or heating oil does not cover the electricity used by a heat pump. The Heating Costs Ordinance can still apply to the heating system."),
        ("Can I combine several reductions?",
         "Different breaches may give rise to separate reductions. Check that each one applies to the relevant charges and period. Ask a tenants’ association to review the calculation before adding them together."),
    ], title="Heating bill reductions of 3% or 15% in Germany"),
    guide("/kabelgebuehren-nebenkosten/", "cable-tv-fees", "Cable TV charges",
          "Cable TV charges on a German rental statement",
          "Check the July 2024 cut-off for collective cable TV subscriptions, a bill spanning the change and possible technical network charges.",
          """
<div class="tldr"><b>At a glance</b><ul>
<li>Until 30 June 2024, landlords could generally include a collective cable subscription in operating costs (<i lang="de">Nebenkostenprivileg</i>).</li>
<li>For the 2024 calendar year, only January through June could qualify. From 2025, no months qualify.</li>
<li>If later subscription fees appear, identify them in your <a href="/en/objection-letter/">objection</a>.</li></ul></div>
<h2>What changed on 1 July 2024?</h2>
<p>Germany’s telecommunications reform ended the practice of charging all tenants for a collective cable TV subscription through operating costs. The transition period for existing systems ended on 30 June 2024. You can now choose how to watch TV and arrange your own subscription if needed.</p>
<h2>How do I check my bill?</h2>
<p>Look for <i lang="de">Breitbandkabel</i>, <i lang="de">Kabelanschluss</i>, <i lang="de">Gemeinschaftsantenne</i> or <i lang="de">TV-Versorgung</i>. Ask which service and dates the invoice covers.</p>
<ul><li><b>2024 calendar year.</b> If you were charged the same monthly subscription for all 12 months, half would fall after the cut-off. The checker estimates the amount by day for periods spanning July. The provider’s invoice gives the actual figure.</li>
<li><b>2025 and later.</b> Query any collective cable subscription fee. Some technical running costs for a shared aerial or network may still qualify. Ask for an itemised invoice.</li></ul>
<p>The <a href="/en/operating-cost-index/">2024 cost index</a> lists €0.07 per m² per month for cable and aerial costs. That is about €60 a year for a 70 m² flat.</p>""", 2, [
        ("Can the landlord charge a separate fibre fee instead?",
         "A capped, time-limited provision fee may apply to qualifying fibre installations under § 72 TKG. An ordinary cable TV subscription does not qualify."),
    ]),
    guide("/betriebskostenspiegel/", "operating-cost-index", "Cost benchmarks",
          "Germany’s 2024 operating cost index for tenants",
          "Compare your bill with German averages per square metre and see annual examples for a 70 m² flat, including heating, water and caretaker costs.",
          """
<p>The German Tenants’ Association (<i lang="de">Deutscher Mieterbund</i>) analyses statements from across Germany each year. Its index for 2024, published on 18 December 2025, reported an average of <b>€2.67 per m² per month</b>, up just over 6% year on year. For an 80 m² flat, that is €2.67 × 80 × 12 = €2,563.20 a year. Where all cost categories apply, the association gives €3.68 per m² per month, or €3,532.80 a year for 80 m².</p>
<table><thead><tr><th>Cost category</th><th>Average €/m² per month</th><th>Approx. annual cost for 70 m²</th></tr></thead><tbody>
<tr><td>Heating and hot water</td><td>1.32 (peak 2.18)</td><td>€1,109</td></tr>
<tr><td>Caretaker</td><td>0.32</td><td>€269</td></tr>
<tr><td>Property and liability insurance</td><td>0.31</td><td>€260</td></tr>
<tr><td>Water and wastewater</td><td>0.29</td><td>€244</td></tr>
<tr><td>Building cleaning</td><td>0.21</td><td>€176</td></tr>
<tr><td>Lift</td><td>0.20</td><td>€168</td></tr>
<tr><td>Property tax</td><td>0.18</td><td>€151</td></tr>
<tr><td>Waste collection</td><td>0.16</td><td>€134</td></tr>
<tr><td>Garden upkeep</td><td>0.15</td><td>€126</td></tr>
<tr><td>Cable or shared aerial</td><td>0.07</td><td>€59</td></tr>
<tr><td>Other operating costs</td><td>0.07</td><td>€59</td></tr>
<tr><td>Communal lighting</td><td>0.06</td><td>€50</td></tr>
<tr><td>Street cleaning</td><td>0.04</td><td>€34</td></tr>
<tr><td>Chimney sweeping</td><td>0.04</td><td>€34</td></tr></tbody></table>
<p class="note">Each category average covers homes where that cost occurred. Adding the rows together gives more than the overall average of €2.67.</p>
<h2>What does this mean for my bill?</h2>
<p>Divide your share of an item by your floor area and the number of months billed. The <a href="/en/#check">checker</a> does this automatically. These figures are benchmarks. There is no legal cap based on this index. If a cost is unusually high, <a href="/en/inspect-service-charge-records/">ask to see the invoices</a> and ask how the landlord kept the cost reasonable (<i lang="de">Wirtschaftlichkeitsgebot</i>).</p>""", 2),
    guide("/nebenkostenabrechnung-widerspruch-muster/", "objection-letter", "Objection letter",
          "Object to your service charge statement in German",
          "Use a free German objection letter with English instructions to dispute specific charges and request the underlying invoices.",
          """
<p>Give the billing period, the date you received the statement, each disputed item, its amount and your reasons. Check your <a href="/en/billing-deadlines/">objection deadline</a> and keep proof of delivery. If you need an invoice first, use the <a href="/en/inspect-service-charge-records/">German request for supporting documents</a>.</p>
<h2>German template to copy</h2>
<p>Replace the square brackets with your details. The optional paragraph lets you explain how you intend to handle the disputed payment. Remove it if you do not need it.</p>
""" + SAMPLE_LETTER + """
<h2>Generate a personalised letter</h2>
<p>The <a href="/en/#check">free checker</a> inserts potential errors, amounts and relevant German legal references into the draft. Add your name and address and the landlord’s contact details. Review the German text, then copy, download or print it. You send it yourself.</p>
<h2>How should I handle payment?</h2>
<ul><li><b>Withhold the disputed amount temporarily.</b> If the statement is formally defective, arrives late or your landlord refuses access to records, ask a tenants’ association whether payment is due and whether you can withhold it.</li>
<li><b>Pay while reserving the right to claim a refund.</b> If you pay while disputing the charge, expressly state that you are paying <i lang="de">unter Vorbehalt</i>. You can then pursue a refund of any overpayment.</li>
<li><b>Pay the undisputed portion.</b> Check when it falls due and pay it on time.</li></ul>
<p>The checker also lets you request payment of a credit or leave the payment paragraph out entirely.</p>""", 2, [
        ("Do I need to use registered post?",
         "It is generally optional, but you may need to prove delivery. Consider Einwurf-Einschreiben, which records delivery to the mailbox, or hand the letter over with a witness present. Keep a copy."),
        ("Is a general objection enough?",
         "A blanket statement such as “I object to this bill” is generally insufficient. Identify each disputed charge and explain what you think is wrong."),
    ], title="German service charge objection letter"),
    guide("/belegeinsicht-nebenkostenabrechnung/", "inspect-service-charge-records", "Inspecting invoices",
          "How to inspect the records behind your service charges",
          "Find out which invoices to ask for, check a caretaker charge with a worked example and use a German template to request records.",
          """
<p>If your statement says only “Hauswart: €360”, you know your share but cannot tell what the caretaker did. Under § 556 Abs. 4 BGB the landlord must grant access to the supporting documents on request and may provide them electronically.</p>
<h2>Which records do you need?</h2>
<table><thead><tr><th>Item</th><th>Ask for</th><th>What to check</th></tr></thead><tbody>
<tr><td>Caretaker (Hauswart)</td><td>Invoice, description of duties and breakdown of the work</td><td>Are repairs or administration included? Is stair cleaning charged twice?</td></tr>
<tr><td>Cleaning (Gebäudereinigung)</td><td>Invoices showing the service period and property address</td><td>Do the building, dates and total match your statement?</td></tr>
<tr><td>Heating (Heizung)</td><td>Fuel or heat invoice and the meter readings used to divide the costs</td><td>How do the building total and the allocation method lead to your share?</td></tr></tbody></table>
<h2>A €30 difference in the caretaker charge</h2>
<p>Your share of a €3,600 caretaker bill at 10% is €360. If that total includes €300 for a repair which has not yet been deducted, the amount to divide is €3,300. Your share would be €330. Check whether the landlord already excluded the repair.</p>
<h2>German request template</h2>
<p>Replace the brackets with your billing period, address, item and amount. Specify the records you want to inspect.</p>""" + RECORDS_LETTER + """
<h2>After inspecting the records</h2>
<p>Note the invoice date, amount, allocation method and your calculation. If a difference remains, name the item and explain the reason in your <a href="/en/objection-letter/">objection letter</a>. Keep track of your <a href="/en/billing-deadlines/">objection deadline</a> while you wait for an appointment.</p>""", 2, title="How to request service charge invoices"),
    dict(modified="2026-12-28", source="/ratgeber/", path="/en/guides/", nav="", crumb="Guides", title="German rental service charge guides | Kostenlupe",
         h1="Service charge guides for tenants in Germany",
         desc="Read eight guides to German service charges, from billing deadlines and heating costs to checking invoices and writing to your landlord.",
         body="<p>Use these guides with your annual statement. The German terms help you find each item on your paperwork.</p>{{LIST}}"),
]
