/* Localised findings for the shared checker. The letter always uses German. */
function findingMessages(english, eur, num, fmtDate){
  if (english) return {
    period(months) {
      return {
        tag: "Formal defect",
        t: "Billing period exceeds 12 months",
        p: `The period covers ${months} months. German law requires annual billing (§ 556 Abs. 3 Satz 1 BGB). A longer period may be grounds for objection.`
      };
    },
    late(end, deadline, zug) {
      return {
        tag: "Check the deadline",
        t: "Check when the statement was due",
        p: `Billing period ended: ${fmtDate(end)}. The ordinary 12-month period ends on ${fmtDate(deadline)}. You received the statement on ${fmtDate(zug)}. Check the applicable deadline and the reason for the delay. Under § 556 Abs. 3 BGB, an additional demand may be excluded if the landlord was responsible for late delivery. No amount has been deducted for timing alone.`
      };
    },
    onTime(deadline) {
      return {
        tag: "On time",
        t: "The landlord met the billing deadline",
        p: `You received the statement within the 12-month period ending ${fmtDate(deadline)}.`
      };
    },
    expired() {
      return {
        tag: "Objection deadline",
        t: "Your objection period has probably expired",
        p: "You normally have 12 months from receipt to object (§ 556 Abs. 3 Sätze 5–6 BGB). Exceptions may apply if the delay was beyond your control or the statement was formally invalid. Ask a tenants’ association to check your case."
      };
    },
    timeLeft(einw, left) {
      return {
        tag: "Your deadline",
        t: `Object by ${fmtDate(einw)}`,
        p: `Days remaining: ${left}. Later objections are generally excluded (§ 556 Abs. 3 Satz 6 BGB). Send yours early and keep proof of delivery.`
      };
    },
    incomplete(missing) {
      return {
        tag: "Formal defect",
        t: "Required details are missing",
        p: `Missing: ${missing}. A formally invalid statement does not make an additional payment due until it is corrected. The objection period does not start for the affected charges (BGH, VIII ZR 27/10).`
      };
    },
    excluded(r) {
      return {
        tag: "Landlord’s cost",
        t: `${r.label}: ${eur(r.amount)}`,
        p: "Administration, upkeep of the building fabric and repairs are excluded from operating costs under § 1 Abs. 2 BetrKV, even if the agreement says otherwise."
      };
    },
    cable(share, sv) {
      return {
        tag: "Cable subscription",
        t: "Cable TV charges after 30 June 2024",
        p: `Since 1 July 2024 landlords cannot pass on collective cable TV subscription fees through operating costs. ${share < 1 ? "Only the part after the cut-off is flagged. " : ""}Estimated excess: ${eur(sv)}.`
      };
    },
    other(bad, r) {
      return {
        tag: `${bad ? "Not agreed" : "Check"}`,
        t: `Other operating costs: ${eur(r.amount)}`,
        p: "Other operating costs under § 2 Nr. 17 BetrKV must be specifically named in the tenancy agreement, for example smoke alarm servicing. A general reference is insufficient."
      };
    },
    caretaker(r) {
      return {
        tag: "Check",
        t: `Caretaker: ${eur(r.amount)}`,
        p: "Cleaning, upkeep and supervision may be charged. Repairs, administration and flat handovers must be excluded. Ask for the caretaker contract and a breakdown of the work."
      };
    },
    custom(r) {
      return {
        tag: "Check",
        t: `${r.label}: ${eur(r.amount)}`,
        p: "Check whether this item is covered by § 2 BetrKV and your tenancy agreement. Look closely at items described as Verwaltung (administration), Reparatur (repair) or Rücklage (reserve)."
      };
    },
    high(r, ratio, pm, c) {
      return {
        tag: "Above average",
        t: `${r.label}: ${num(ratio)} times the average`,
        p: `Your cost is €${num(pm)}/m² per month. The national average is €${num(c.avg)}/m²${c.peak ? " (upper figure €" + num(c.peak) + ")" : ""}. A high figure is a reason to inspect the invoices. Landlords must keep operating costs reasonable (§ 556 Abs. 3 Satz 1 BGB).`
      };
    },
    consumption() {
      return {
        tag: "15% reduction",
        t: "Heating was not billed by consumption",
        p: "Where consumption-based billing is required, billing by floor area alone can entitle you to deduct 15% of your full heating share (§ 12 Abs. 1 Satz 1 HeizkostenV)."
      };
    },
    co2(heat) {
      return {
        tag: "3% reduction",
        t: "CO₂ cost details are missing",
        p: `If the CO₂ cost-sharing law applies, the heating statement must show the tenant share, classification and calculation basis. Missing information may give you a 3% reduction (§ 7 Abs. 4 CO2KostAufG). Check the actual heating billing period and fuel invoice dates (§ 11 Abs. 2). The amount shown is an estimate based on your entries.`
      };
    },
    checkMeter() {
      return {
        tag: "Check",
        t: "No monthly consumption information",
        p: "Check whether your meters can be read remotely. The monthly information requirement in § 6a HeizkostenV applies to remotely readable equipment. If it applies, missing reports can give rise to a 3% reduction (§ 12 HeizkostenV)."
      };
    },
    monthly() {
      return {
        tag: "3% reduction",
        t: "No monthly consumption information",
        p: "With remotely readable meters you should receive monthly consumption information (§ 6a HeizkostenV). If it is missing, a 3% reduction may apply (§ 12 Abs. 1 HeizkostenV)."
      };
    },
    meter() {
      return {
        tag: "Check",
        t: "Meters cannot be read remotely",
        p: "The general deadline for fitting remotely readable equipment was 31 December 2026 (§ 5 HeizkostenV). If the duty applies and no exception covers your building, a 3% reduction may be available for time from 2027 (§ 12 HeizkostenV). Ask the landlord why the meters were not upgraded."
      };
    },
    futureMeter() {
      return {
        tag: "Meter rules",
        t: "From 2027: check older meters",
        p: "The general retrofit deadline is 31 December 2026 (§ 5 HeizkostenV). For later statements, check whether the duty applies and whether the building qualifies for an exception."
      };
    },
    average(totPm, AVG_TOTAL) {
      return {
        tag: "Comparison",
        t: `Your operating costs: €${num(totPm)}/m² per month`,
        p: `The national average for 2024 was €${num(AVG_TOTAL)}/m² per month. ${totPm > AVG_TOTAL * 1.3 ? "Your costs are well above average." : totPm > AVG_TOTAL ? "Your costs are slightly above average." : "Your costs are at or below average."}`
      };
    },
    records() {
      return {
        tag: "Next step",
        t: "Ask to inspect the supporting documents",
        p: "You may inspect the invoices and contracts behind your statement (§ 259 BGB). If access is refused, you may have a right to withhold the additional payment. You may photograph the records."
      };
    }
  };
  return {
    period(months) {
      return {
        tag: 'Formfehler',
        t: 'Abrechnungszeitraum länger als 12 Monate',
        p: 'Ihr Abrechnungszeitraum umfasst '+months+' Monate. Nach § 556 Abs. 3 Satz 1 BGB muss jährlich abgerechnet werden – ein Zeitraum über 12 Monate macht die Abrechnung angreifbar.'
      };
    },
    late(end, deadline, zug) {
      return {
        tag: 'Frist prüfen',
        t: 'Zugang nach dem rechnerischen Fristende',
        p: 'Zeitraum bis '+fmtDate(end)+', rechnerisches Ende der zwölf Monate: '+fmtDate(deadline)+', Zugang: '+fmtDate(zug)+'. Prüfen Sie Fristende und Grund der Verzögerung. Eine Nachforderung kann nach § 556 Abs. 3 BGB ausgeschlossen sein, wenn der Vermieter die Verspätung zu vertreten hat. Für diesen Hinweis wird kein Betrag abgezogen.'
      };
    },
    onTime(deadline) {
      return {
        tag: 'Fristgerecht',
        t: 'Abrechnungsfrist eingehalten',
        p: 'Die Abrechnung ist innerhalb der 12-Monats-Frist (bis '+fmtDate(deadline)+') angekommen.'
      };
    },
    expired() {
      return {
        tag: 'Einwendungsfrist',
        t: 'Ihre Einwendungsfrist ist wahrscheinlich abgelaufen',
        p: 'Einwendungen müssen innerhalb von 12 Monaten nach Zugang erhoben werden (§ 556 Abs. 3 Satz 5 und 6 BGB). Haben Sie die Verspätung nicht zu vertreten, können spätere Einwendungen zulässig sein. Ist die Abrechnung formell unwirksam, läuft die Frist gar nicht erst an. Lassen Sie das im Zweifel beim Mieterverein prüfen.'
      };
    },
    timeLeft(einw, left) {
      return {
        tag: 'Ihre Frist',
        t: 'Widersprechen Sie bis spätestens '+fmtDate(einw),
        p: 'Noch '+left+' Tage. Danach sind Einwendungen grundsätzlich ausgeschlossen (§ 556 Abs. 3 Satz 6 BGB). Gehen Sie auf Nummer sicher und schicken Sie den Widerspruch deutlich früher – nachweisbar, z. B. per Einwurf-Einschreiben.'
      };
    },
    incomplete(missing) {
      return {
        tag: 'Formfehler',
        t: 'Pflichtangaben fehlen – Abrechnung formell unwirksam',
        p: 'Es fehlt: '+missing+'. Eine formell unwirksame Abrechnung macht eine Nachzahlung nicht fällig, bis der Vermieter eine korrekte Abrechnung vorlegt. Wichtig: Bei formellen Fehlern beginnt Ihre Einwendungsfrist nicht zu laufen (BGH, VIII ZR 27/10).'
      };
    },
    excluded(r) {
      return {
        tag: 'Nicht umlagefähig',
        t: r.label+': '+eur(r.amount),
        p: 'Verwaltungs-, Instandhaltungs- und Reparaturkosten sind keine Betriebskosten und dürfen nicht auf Mieter umgelegt werden (§ 1 Abs. 2 BetrKV) – auch nicht, wenn der Mietvertrag etwas anderes sagt.'
      };
    },
    cable(share, sv) {
      return {
        tag: 'Nicht mehr umlagefähig',
        t: 'Kabel-TV-Gebühren nach dem 30.06.2024',
        p: 'Mit dem Ende des Nebenkostenprivilegs dürfen Kabelgebühren seit dem 1. Juli 2024 nicht mehr über die Nebenkosten abgerechnet werden. '+(share<1?'Für die Zeit davor bleiben sie zulässig. Anteilig sind ':'Damit sind ')+'rund '+eur(sv)+' zu viel.'
      };
    },
    other(bad, r) {
      return {
        tag: bad?'Nicht vereinbart':'Prüfen',
        t: '„Sonstige Betriebskosten“: '+eur(r.amount),
        p: 'Sonstige Betriebskosten (§ 2 Nr. 17 BetrKV) dürfen nur umgelegt werden, wenn sie im Mietvertrag konkret benannt sind (z. B. „Wartung der Rauchmelder“). Ein pauschaler Verweis reicht nicht.'
      };
    },
    caretaker(r) {
      return {
        tag: 'Prüfen',
        t: 'Hauswart: '+eur(r.amount),
        p: 'Hausmeisterkosten sind nur umlagefähig, soweit es um Pflege, Reinigung und Kontrolle geht. Anteile für Reparaturen, Verwaltung oder Wohnungsabnahmen müssen herausgerechnet sein. Verlangen Sie den Hausmeistervertrag und die Tätigkeitsaufstellung.'
      };
    },
    custom(r) {
      return {
        tag: 'Prüfen',
        t: r.label+': '+eur(r.amount),
        p: 'Diesen Posten kann das Tool nicht automatisch zuordnen. Prüfen Sie, ob er in § 2 BetrKV aufgeführt und im Mietvertrag vereinbart ist. Begriffe wie „Verwaltung“, „Reparatur“, „Wartung Fenster/Türen“ oder „Rücklage“ deuten auf nicht umlagefähige Kosten hin.'
      };
    },
    high(r, ratio, pm, c) {
      return {
        tag: 'Auffällig hoch',
        t: r.label+' liegt beim '+num(ratio)+'-fachen des Durchschnitts',
        p: 'Sie zahlen '+num(pm)+' €/m² im Monat, der bundesweite Durchschnitt liegt bei '+num(c.avg)+' €/m²'+(c.peak?' (Spitzenwert '+num(c.peak)+' €)':'')+'. Das ist kein Beweis für einen Fehler, aber ein guter Grund für eine Belegeinsicht. Der Vermieter muss wirtschaftlich handeln (§ 556 Abs. 3 Satz 1 BGB).'
      };
    },
    consumption() {
      return {
        tag: 'Kürzungsrecht 15 %',
        t: 'Heizkosten nicht nach Verbrauch abgerechnet',
        p: 'Wird entgegen der Heizkostenverordnung nicht verbrauchsabhängig abgerechnet (z. B. nur nach Wohnfläche), dürfen Sie Ihren Heizkostenanteil um 15 % kürzen (§ 12 Abs. 1 Satz 1 HeizkostenV) – vom gesamten Heizkostenanteil, nicht nur von der Nachzahlung.'
      };
    },
    co2(heat) {
      return {
        tag: 'Kürzungsrecht 3 %',
        t: 'CO₂-Kosten nicht ausgewiesen',
        p: 'Wenn das CO₂-Kostenaufteilungsgesetz gilt, muss die Heizkostenabrechnung den Mieteranteil, die Einstufung und die Berechnungsgrundlagen ausweisen. Fehlende Angaben können zu einer Kürzung um 3 % berechtigen (§ 7 Abs. 4 CO2KostAufG). Prüfen Sie den tatsächlichen Heizkosten-Abrechnungszeitraum und die Brennstoff-Rechnungsdaten (§ 11 Abs. 2). Der Betrag ist eine Schätzung nach Ihren Angaben.'
      };
    },
    checkMeter() {
      return {
        tag: 'Prüfen',
        t: 'Keine monatliche Verbrauchsinformation',
        p: 'Eine monatliche Verbrauchsinformation muss der Vermieter nur schicken, wenn fernablesbare Zähler eingebaut sind (§ 6a HeizkostenV). Klären Sie zuerst, ob Ihre Zähler fernablesbar sind, also ob noch jemand zum Ablesen in die Wohnung kommt. Nur dann dürfen Sie wegen fehlender Monatsinfos um 3 % kürzen (§ 12 Abs. 1 HeizkostenV).'
      };
    },
    monthly() {
      return {
        tag: 'Kürzungsrecht 3 %',
        t: 'Keine monatliche Verbrauchsinformation',
        p: 'Bei fernablesbaren Zählern muss der Vermieter Ihnen monatlich Ihren Verbrauch mitteilen (§ 6a HeizkostenV). Bleibt das aus, dürfen Sie um 3 % kürzen (§ 12 Abs. 1 HeizkostenV).'
      };
    },
    meter() {
      return {
        tag: 'Prüfen',
        t: 'Zähler nicht fernablesbar',
        p: 'Bis 31. Dezember 2026 mussten Heizkostenverteiler und Wärmezähler grundsätzlich fernablesbar sein (§ 5 HeizkostenV). Gilt diese Pflicht für Ihr Haus und gibt es keine Ausnahme, kann ein Kürzungsrecht von 3 % für die Zeit ab 2027 bestehen (§ 12 HeizkostenV). Ob das bei Ihnen zutrifft, kann dieser Check nicht feststellen. Fragen Sie den Vermieter, warum nicht umgerüstet wurde, oder lassen Sie es beim Mieterverein prüfen.'
      };
    },
    futureMeter() {
      return {
        tag: 'Gut zu wissen',
        t: 'Ab 2027: mögliches Kürzungsrecht bei alten Zählern',
        p: 'Bis 31. Dezember 2026 müssen Heizkostenverteiler und Wärmezähler grundsätzlich fernablesbar sein (§ 5 HeizkostenV). Hängen danach noch alte Geräte und gilt keine Ausnahme, kann in späteren Abrechnungen ein Kürzungsrecht bestehen. Prüfen Sie das dann im Einzelfall.'
      };
    },
    average(totPm, AVG_TOTAL) {
      return {
        tag: 'Vergleich',
        t: 'Ihre Nebenkosten: '+num(totPm)+' €/m² im Monat',
        p: 'Bundesdurchschnitt laut Betriebskostenspiegel: '+num(AVG_TOTAL)+' €/m² im Monat (Abrechnungsjahr 2024). '+(totPm>AVG_TOTAL*1.3?'Sie liegen deutlich darüber.':(totPm>AVG_TOTAL?'Sie liegen etwas darüber.':'Sie liegen im oder unter dem Durchschnitt.'))
      };
    },
    records() {
      return {
        tag: 'Tipp',
        t: 'Belegeinsicht verlangen',
        p: 'Sie dürfen die Rechnungen und Verträge zur Abrechnung einsehen (§ 259 BGB). Solange der Vermieter die Einsicht verweigert, müssen Sie eine Nachzahlung nicht leisten. Bei der Einsicht dürfen Sie Belege abfotografieren.'
      };
    }
  };
}

