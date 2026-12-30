/* Kostenlupe – Nebenkostenabrechnung prüfen. Läuft komplett im Browser, keine Datenübertragung. */
(function(){
'use strict';
var english = document.documentElement.lang === 'en';
var locale = english ? 'en-GB' : 'de-DE';
function ui(de, en){ return english ? en : de; }

// Durchschnitt Euro/m²/Monat laut DMB-Betriebskostenspiegel (Abrechnungsjahr 2024, veröffentlicht 18.12.2025)
var AVG_TOTAL = 2.67;
var CATS = [
  {id:'heizung',   name:'Heizung & Warmwasser', en:'Heating & hot water',            avg:1.32, peak:2.18, ok:'yes', heat:true, hint:ui('Inkl. Wartung, Messdienst, CO₂-Kosten', 'Includes servicing, metering and CO₂ costs')},
  {id:'wasser',    name:'Wasser & Abwasser', en:'Water & wastewater',               avg:0.29, ok:'yes', hint:ui('Kaltwasser, Entwässerung', 'Cold water and drainage')},
  {id:'grundsteuer',name:'Grundsteuer', en:'Property tax',                    avg:0.18, ok:'yes'},
  {id:'muell',     name:'Müllbeseitigung', en:'Waste collection',                 avg:0.16, ok:'yes'},
  {id:'reinigung', name:'Gebäudereinigung', en:'Building cleaning',                avg:0.21, ok:'yes', hint:ui('Treppenhaus, Ungezieferbekämpfung', 'Common areas and pest control')},
  {id:'garten',    name:'Gartenpflege', en:'Garden upkeep',                    avg:0.15, ok:'yes'},
  {id:'versicherung',name:'Sach- & Haftpflichtversicherung', en:'Property & liability insurance',avg:0.31, ok:'yes', hint:ui('Gebäude-, Glas-, Haftpflichtversicherung', 'Building, glass and liability cover')},
  {id:'hauswart',  name:'Hauswart / Hausmeister', en:'Caretaker',          avg:0.32, ok:'part', hint:ui('Nur Pflege & Kontrolle, keine Reparatur oder Verwaltung', 'Exclude repairs and administration')},
  {id:'beleuchtung',name:'Allgemeinstrom / Beleuchtung', en:'Communal electricity / lighting',   avg:0.06, ok:'yes'},
  {id:'aufzug',    name:'Aufzug', en:'Lift',                          avg:0.20, ok:'yes'},
  {id:'strasse',   name:'Straßenreinigung / Winterdienst', en:'Street cleaning / winter service', avg:0.04, ok:'yes'},
  {id:'schornstein',name:'Schornsteinreinigung', en:'Chimney sweeping',           avg:0.04, ok:'yes'},
  {id:'kabel',     name:'Kabel-TV / Gemeinschaftsantenne', en:'Cable TV / shared antenna', avg:0.07, ok:'cable', hint:ui('Seit 1.7.2024 nicht mehr umlagefähig', 'Cable subscriptions excluded from 1 July 2024')},
  {id:'sonstige',  name:'Sonstige Betriebskosten', en:'Other operating costs',         avg:0.07, ok:'contract', hint:ui('Nur wenn im Mietvertrag einzeln benannt', 'Must be individually named in the tenancy agreement')},
  {id:'verwaltung',name:'Verwaltungskosten', en:'Administration',               ok:'no', hint:ui('Nicht umlagefähig (§ 1 Abs. 2 BetrKV)', 'Cannot be passed on (§ 1 Abs. 2 BetrKV)')},
  {id:'reparatur', name:'Reparatur / Instandhaltung', en:'Repairs and maintenance',      ok:'no', hint:ui('Nicht umlagefähig (§ 1 Abs. 2 BetrKV)', 'Cannot be passed on (§ 1 Abs. 2 BetrKV)')},
  {id:'bank',      name:'Kontoführung / Porto / Mahnkosten', en:'Bank fees / postage / reminder fees',ok:'no', hint:ui('Gehören zu den Verwaltungskosten', 'Part of administration costs')},
  {id:'ruecklage', name:'Instandhaltungsrücklage', en:'Maintenance reserve',         ok:'no', hint:ui('Nicht umlagefähig', 'Cannot be passed on')},
  {id:'andere',    name:'Anderer Posten (frei benennen)', en:'Custom item',  ok:'unknown'}
];
var DEFAULT_ROWS = ['heizung','wasser','grundsteuer','muell','reinigung','garten','versicherung','hauswart','beleuchtung'];
var CAT = {}; CATS.forEach(function(c){CAT[c.id]=c;});

var $ = function(s,r){return (r||document).querySelector(s);};
var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
var eur = function(v, lang){return (Math.round(v*100)/100).toLocaleString(lang || locale,{style:'currency',currency:'EUR'});};
var num = function(v, lang){return v.toLocaleString(lang || locale,{minimumFractionDigits:2,maximumFractionDigits:2});};
// Accept both notations when copying a value with cents from a German bill.
function parseNum(raw, lang, optionalAdvance){
  var value = String(raw == null ? '' : raw).replace(/[\s€]/g, '');
  var comma = value.lastIndexOf(','), dot = value.lastIndexOf('.');
  if (comma >= 0 && dot >= 0){
    value = comma > dot ? value.replace(/\./g, '').replace(',', '.') : value.replace(/,/g, '');
  } else if (comma >= 0){
    var grouped = (lang || locale) === 'en-GB' && /^-?\d{1,3}(,\d{3})+$/.test(value);
    value = grouped ? value.replace(/,/g, '') : value.replace(',', '.');
  }
  // For advance payments, blank/malformed values are unknown, not zero.
  if(optionalAdvance && !/^-?(?:\d+(?:\.\d*)?|\.\d+)$/.test(value)) return null;
  var n = parseFloat(value);
  if(optionalAdvance && (!Number.isFinite(n) || n<0)) return null;
  return isNaN(n) ? 0 : n;
}
var fmtDate = function(d, lang){return d? d.toLocaleDateString(lang || locale,{day:'2-digit',month:'2-digit',year:'numeric'}):'–';};
var messages = findingMessages(english, eur, num, fmtDate);
var parseDate = function(s){ if(!s) return null; var p=s.split('-'); if(p.length!==3) return null; return new Date(+p[0],+p[1]-1,+p[2]); };
function addMonths(d,m){ var day=d.getDate(); var r=new Date(d.getFullYear(), d.getMonth()+m, 1);
  var last=new Date(r.getFullYear(), r.getMonth()+1, 0).getDate(); r.setDate(Math.min(day,last));
  // Monatsende bleibt Monatsende
  var lastOfD=new Date(d.getFullYear(), d.getMonth()+1, 0).getDate(); if(day===lastOfD) r.setDate(last); return r; }
function daysBetween(a,b){ return Math.round((b-a)/86400000); }
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}

/* ---------- Tabelle Kostenposten ---------- */
var tbody = $('#cost-rows');
function catOptions(sel){ return CATS.map(function(c){return '<option value="'+c.id+'"'+(c.id===sel?' selected':'')+'>'+esc(ui(c.name, c.en))+'</option>';}).join(''); }
function addRow(catId, amount, label){
  var tr=document.createElement('tr');
  tr.innerHTML='<td><select class="r-cat" aria-label="'+ui('Kostenart', 'Cost category')+'">'+catOptions(catId||'andere')+'</select>'+
    '<input type="text" class="r-label'+((catId||'andere')==='andere'?'':' hidden')+'" placeholder="'+ui('Bezeichnung wie in der Abrechnung', 'Name as shown on your statement')+'" aria-label="'+ui('Bezeichnung', 'Item name')+'" style="margin-top:6px">'+
    '<span class="hint"></span></td>'+
    '<td class="amt"><input type="text" inputmode="decimal" class="r-amt" placeholder="'+ui('0,00', '0.00')+'" aria-label="'+ui('Ihr Anteil in Euro', 'Your share in euros')+'"></td>'+
    '<td class="del"><button type="button" class="icon-btn" title="'+ui('Zeile entfernen', 'Remove item')+'" aria-label="'+ui('Zeile entfernen', 'Remove item')+'">×</button></td>';
  tbody.appendChild(tr);
  if(amount!=null) $('.r-amt',tr).value = String(amount).replace('.', ui(',', '.'));
  if(label) $('.r-label',tr).value = label;
  updateHint(tr);
  $('.r-cat',tr).addEventListener('change',function(){ updateHint(tr); $('.r-label',tr).classList.toggle('hidden', this.value!=='andere'); updateSum(); save(); });
  $('.r-amt',tr).addEventListener('input',function(){ updateSum(); save(); });
  $('.r-label',tr).addEventListener('input',save);
  $('.icon-btn',tr).addEventListener('click',function(){ tr.remove(); updateSum(); save(); });
}
function updateHint(tr){ var c=CAT[$('.r-cat',tr).value]; $('.hint',tr).textContent = c.hint||''; }
function rows(){ return $$('tr',tbody).map(function(tr){ var id=$('.r-cat',tr).value; var lbl=$('.r-label',tr).value.trim();
  return {cat:CAT[id], amount:parseNum($('.r-amt',tr).value), label: id==='andere' ? (lbl||ui('Sonstiger Posten', 'Other item')) : ui(CAT[id].name, CAT[id].en)}; }); }
function updateSum(){ var s=rows().reduce(function(a,r){return a+r.amount;},0); $('#cost-sum').textContent=eur(s);
  var vz=parseNum($('#vorauszahlung').value, locale, true); var diff=s-vz; var el=$('#cost-diff');
  if(vz==null){ el.textContent=''; return; }
  el.textContent = diff>0.005 ? ui('Nachzahlung laut Ihren Zahlen: ', "Balance due from your figures: ")+eur(diff) : (diff< -0.005 ? ui('Guthaben laut Ihren Zahlen: ', "Credit from your figures: ")+eur(-diff) : ui('Ausgeglichen', "Nothing outstanding")); }

/* ---------- Speichern im Browser (nur lokal) ---------- */
var STORE='kostenlupe-v1';
function collect(){ var d={locale:locale,f:{},q:{},rows:[]};
  $$('[data-save]').forEach(function(el){ if(el.id!=='l-zahlung') d.f[el.id]=el.value; });
  $$('.q input[type=radio]:checked').forEach(function(el){ d.q[el.name]=el.value; });
  $$('tr',tbody).forEach(function(tr){ d.rows.push([$('.r-cat',tr).value,$('.r-amt',tr).value,$('.r-label',tr).value]); });
  return d; }
function save(){ try{ localStorage.setItem(STORE, JSON.stringify(collect())); }catch(e){} }
function restore(){ var d=null; try{ d=JSON.parse(localStorage.getItem(STORE)||'null'); }catch(e){}
  if(!d||!d.rows) return false;
  // Older drafts used German input formatting.
  function restoredAmount(value, optionalAdvance){
    var from = d.locale || 'de-DE';
    if (from === locale || !value) return value;
    var parsed = parseNum(value, from, optionalAdvance);
    return parsed==null ? value : String(parsed).replace('.', ui(',', '.'));
  }
  // The payment wording belongs to the current calculation, not a stored draft.
  Object.keys(d.f||{}).forEach(function(k){ if(k==='l-zahlung') return; var el=document.getElementById(k); if(el) el.value=el.inputMode === 'decimal' ? restoredAmount(d.f[k],k==='vorauszahlung') : d.f[k]; });
  Object.keys(d.q||{}).forEach(function(k){ var el=$('input[name="'+k+'"][value="'+d.q[k]+'"]'); if(el) el.checked=true; });
  tbody.innerHTML=''; d.rows.forEach(function(r){ addRow(r[0], null, r[2]); $('tr:last-child .r-amt',tbody).value=restoredAmount(r[1]); });
  return true; }
function reset(){ try{ localStorage.removeItem(STORE);}catch(e){} location.reload(); }

/* ---------- Beispiel ---------- */
function loadExample(){
  var y=new Date().getFullYear()-1, z=new Date(); z.setDate(z.getDate()-21);
  var iso=function(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');};
  // The fictitious statement cannot arrive before the billing year ends.
  var firstReceipt = new Date(y+1,0,1); if(z<firstReceipt) z=firstReceipt;
  var dl=new Date(y+1,11,31); if(z>dl) z=dl;
  $('#abr-beginn').value=y+'-01-01'; $('#abr-ende').value=y+'-12-31'; $('#zugang').value=iso(z);
  $('#flaeche').value='68'; $('#vorauszahlung').value=num(2040); $('#heizart').value='gas';
  tbody.innerHTML='';
  [['heizung',1180.40],['wasser',262.10],['grundsteuer',151.30],['muell',139.80],['reinigung',248.00],
   ['versicherung',265.50],['hauswart',412.00],['beleuchtung',48.20],['kabel',98.40],['verwaltung',96.00]]
   .forEach(function(r){ addRow(r[0]); $('tr:last-child .r-amt',tbody).value=num(r[1]); });
  setQ('q-gesamt','ja'); setQ('q-schluessel','ja'); setQ('q-vz','ja'); setQ('q-verbrauch','ja'); setQ('q-co2','nein');
  setQ('q-info','unklar'); setQ('q-fern','unklar'); setQ('q-hauswart','unklar'); setQ('q-sonstige','unklar');
  updateSum(); save();
  $('#step-daten').scrollIntoView({behavior:'smooth'});
}
function setQ(n,v){ var el=$('input[name="'+n+'"][value="'+v+'"]'); if(el) el.checked=true; }
function q(n){ var el=$('input[name="'+n+'"]:checked'); return el?el.value:'unklar'; }

/* ---------- Prüfung ---------- */
function check(){
  var F=[]; // findings
  var start=parseDate($('#abr-beginn').value), end=parseDate($('#abr-ende').value), zug=parseDate($('#zugang').value);
  var area=parseNum($('#flaeche').value), vz=parseNum($('#vorauszahlung').value, locale, true), heat=$('#heizart').value;
  var R=rows().filter(function(r){return r.amount>0;});
  var total=R.reduce(function(a,r){return a+r.amount;},0);
  var nach = vz==null ? null : total-vz;
  var today=new Date(); today.setHours(0,0,0,0);
  var months = (start&&end)? Math.max(1, Math.round((daysBetween(start,end)+1)/30.4375)) : 12;
  var savings=0, blocksAll=false;

  if(!R.length){ alert(ui('Bitte tragen Sie mindestens einen Kostenposten mit Betrag ein.', "Enter an amount for at least one cost item.")); return; }

  // 1. Abrechnungszeitraum
  if(start&&end){
    var periodDays=daysBetween(start,end)+1;
    if(periodDays>366){ F.push({lvl:'bad', ...messages.period(months),
        letter:'Der Abrechnungszeitraum ('+fmtDate(start, 'de-DE')+' bis '+fmtDate(end, 'de-DE')+') überschreitet zwölf Monate und verstößt damit gegen § 556 Abs. 3 Satz 1 BGB.'}); blocksAll=true; }
  }

  // 2. Abrechnungsfrist
  if(end&&zug){
    var deadline=addMonths(end,12);
    if(zug>deadline){
      // Receipt alone cannot establish whether the landlord is responsible for a delay.
      // Keep the deadline separate from monetary corrections to individual items.
      F.push({lvl:'warn', ...messages.late(end, deadline, zug),
        letter:'Die Abrechnung ist mir am '+fmtDate(zug, 'de-DE')+' zugegangen. Bitte erläutern Sie, ob die Abrechnungsfrist gewahrt wurde und gegebenenfalls aus welchem Grund die Abrechnung später zuging (§ 556 Abs. 3 BGB).'});
    } else {
      F.push({lvl:'ok', ...messages.onTime(deadline)});
    }
  }

  // 3. Einwendungsfrist
  if(zug){
    var einw=addMonths(zug,12); var left=daysBetween(today,einw);
    if(left<0) F.push({lvl:'warn', ...messages.expired()});
    else F.push({lvl:'info', ...messages.timeLeft(einw, left)});
  }

  // 4. Formelle Mindestangaben
  var formal=[];
  if(q('q-gesamt')==='nein') formal.push(['die Gesamtkosten je Kostenart', 'total building costs by category']);
  if(q('q-schluessel')==='nein') formal.push(['den Verteilerschlüssel', 'the basis for dividing costs']);
  if(q('q-vz')==='nein') formal.push(['den Abzug meiner Vorauszahlungen', 'the deduction of advance payments']);
  if(formal.length){
    var missing = formal.map(function(item){return ui(item[0], item[1]);}).join(', ');
    F.push({lvl:'bad', ...messages.incomplete(missing),
        letter:'Die Abrechnung ist formell unwirksam, da sie '+formal.map(function(item){return item[0];}).join(', ')+' nicht enthält. Eine Nachforderung ist daher nicht fällig.'});
    blocksAll=true;
  }

  // 5. Posten prüfen
  var bench=[];
  R.forEach(function(r){
    var c=r.cat;
    if(c.ok==='no'){
      F.push({lvl:'bad', ...messages.excluded(r),
        save:r.amount, letter:'Die Position „'+r.cat.name+'“ ('+eur(r.amount, 'de-DE')+') ist nach § 1 Abs. 2 BetrKV nicht umlagefähig und ist zu streichen.'});
      savings+=r.amount;
    }
    if(c.ok==='cable' && end){
      var cut=new Date(2024,6,1);
      if(end>=cut){
        var s0 = start||addMonths(end,-12); var tot=daysBetween(s0,end)+1;
        var after=daysBetween(s0>cut?s0:cut,end)+1; var share=Math.max(0,Math.min(1,after/tot));
        var sv=r.amount*share;
        F.push({lvl:'bad', ...messages.cable(share, sv),
        save:sv, letter:'Die Kosten für den Kabelanschluss sind seit dem 01.07.2024 nicht mehr umlagefähig (Wegfall des sogenannten Nebenkostenprivilegs nach Ablauf der Übergangsfrist am 30.06.2024). Für den Zeitraum ab dem 01.07.2024 sind '+eur(sv, 'de-DE')+' zu streichen.'});
        savings+=sv;
      }
    }
    if(c.ok==='contract' && q('q-sonstige')!=='ja'){
      var bad=q('q-sonstige')==='nein';
      F.push({lvl:bad?'bad':'warn', ...messages.other(bad, r),
        save:bad?r.amount:0, letter:bad ? 'Die Position „Sonstige Betriebskosten“ ('+eur(r.amount, 'de-DE')+') ist nicht umlagefähig, da diese Kosten im Mietvertrag nicht im Einzelnen vereinbart sind.' : 'Bitte erläutern Sie für die Position „Sonstige Betriebskosten“ ('+eur(r.amount, 'de-DE')+') die konkrete vertragliche Grundlage und benennen Sie die vereinbarten Kostenarten.'});
      if(bad) savings+=r.amount;
    }
    if(c.ok==='part' && q('q-hauswart')!=='ja'){
      F.push({lvl:'warn', ...messages.caretaker(r),
        letter:'In den Hauswartkosten ('+eur(r.amount, 'de-DE')+') sind voraussichtlich nicht umlagefähige Anteile für Instandhaltung und Verwaltung enthalten. Ich bitte um Vorlage des Hauswartvertrags und um Herausrechnung dieser Anteile.'});
    }
    if(c.ok==='unknown'){
      F.push({lvl:'warn', ...messages.custom(r)});
    }
    if(c.avg && area>0){
      var pm=r.amount/area/months; bench.push({label:r.label,pm:pm,avg:c.avg,peak:c.peak});
      var ratio=pm/c.avg;
      if(c.ok!=='cable' && ratio>=1.6 && r.amount>30){
        F.push({lvl:'warn', ...messages.high(r, ratio, pm, c),
        letter:'Die Kosten für „'+r.cat.name+'“ liegen mit '+num(pm, 'de-DE')+' €/m²/Monat erheblich über dem Bundesdurchschnitt von '+num(c.avg, 'de-DE')+' €/m²/Monat (Betriebskostenspiegel des Deutschen Mieterbunds). Ich bitte um Erläuterung und Prüfung im Hinblick auf das Wirtschaftlichkeitsgebot.'});
      }
    }
  });

  // 6. Heizkosten
  var heizRow=R.filter(function(r){return r.cat.heat;}); var heiz=heizRow.reduce(function(a,r){return a+r.amount;},0);
  if(heiz>0){
    var pct=0;
    if(q('q-verbrauch')==='nein'){ pct+=15; F.push({lvl:'bad', ...messages.consumption(),
        save:heiz*0.15, letter:'Die Heiz- und Warmwasserkosten wurden nicht verbrauchsabhängig abgerechnet. Ich mache daher mein Kürzungsrecht nach § 12 Abs. 1 Satz 1 HeizkostenV geltend und kürze meinen Anteil um 15 % ('+eur(heiz*0.15, 'de-DE')+').'}); }
    if((heat==='gas'||heat==='oel'||heat==='fern') && q('q-co2')==='nein'){
      // § 11 Abs. 2 CO2KostAufG: the heating billing period must begin on or after 01.01.2023.
      function exactDate(raw, d){
        return !!d && String(d.getFullYear()).padStart(4,'0')+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')===raw;
      }
      var periodKnown=exactDate($('#abr-beginn').value,start)&&exactDate($('#abr-ende').value,end)&&start<=end;
      if(!periodKnown){
        F.push({lvl:'warn',tag:ui('Prüfen','Check'),t:ui('CO₂-Kosten: Abrechnungszeitraum prüfen','CO₂ costs: check the billing period'),p:ui('Ohne einen gültigen Heizkosten-Abrechnungszeitraum lässt sich die Anwendbarkeit des CO₂-Kostenaufteilungsgesetzes nicht beurteilen. Kein automatischer Abzug.','Without a valid heating billing period, the applicability of the CO₂ cost-sharing law cannot be assessed. No automatic reduction.')});
      } else if(start<new Date(2023,0,1)){
        F.push({lvl:'info',tag:ui('Hinweis','Note'),t:ui('CO₂-Kosten: früherer Abrechnungszeitraum','CO₂ costs: earlier billing period'),p:ui('Die Regeln zur CO₂-Kostenaufteilung gelten für Heizkosten-Abrechnungszeiträume ab einem Beginn am 01.01.2023 (§ 11 Abs. 2 CO2KostAufG). Für diesen früher begonnenen Zeitraum wird kein Abzug berechnet.','The CO₂ cost-sharing rules apply to heating billing periods beginning on or after 1 January 2023 (§ 11 Abs. 2 CO2KostAufG). No deduction is calculated for this earlier period.')});
      } else if(heat==='fern'){
        // A district heat entry alone cannot establish scope under § 2 CO2KostAufG.
        F.push({lvl:'warn',tag:ui('Prüfen','Check'),t:ui('CO₂-Kosten bei Fernwärme prüfen','Check CO₂ costs for district heating'),p:ui('Ob das CO₂-Kostenaufteilungsgesetz für diese Wärmelieferung gilt, hängt unter anderem von der Erzeugung und gegebenenfalls dem Anschlussdatum ab (§ 2 CO2KostAufG). Bitte prüfen Sie das mit dem Vermieter. Kein automatischer Abzug.','Whether the CO₂ cost-sharing law applies to this heat supply depends, among other things, on generation and, where relevant, the connection date (§ 2 CO2KostAufG). Check with your landlord. No automatic reduction.')});
      } else {
        pct+=3; F.push({lvl:'bad', ...messages.co2(heat),
          save:heiz*0.03, letter:'Nach meinen Angaben fehlen die erforderlichen Angaben zu den Kohlendioxidkosten in der Heizkostenabrechnung ganz oder teilweise. Soweit die Voraussetzungen des § 7 Abs. 4 CO2KostAufG vorliegen, mache ich eine Kürzung meines Heizkostenanteils um 3 % ('+eur(heiz*0.03, 'de-DE')+') geltend.'});
      }
    }
    // Monatliche Verbrauchsinfo (§ 6a HeizkostenV) ist nur bei fernablesbarer Ausstattung Pflicht
    if(q('q-info')==='nein' && q('q-fern')==='unklar'){ F.push({lvl:'warn', ...messages.checkMeter()}); }
    if(q('q-info')==='nein' && q('q-fern')==='ja'){ pct+=3; F.push({lvl:'warn', ...messages.monthly(),
        save:heiz*0.03, letter:'Trotz fernablesbarer Ausstattung habe ich keine monatlichen Verbrauchsinformationen nach § 6a HeizkostenV erhalten. Ich kürze meinen Heizkostenanteil daher gemäß § 12 Abs. 1 HeizkostenV um 3 % ('+eur(heiz*0.03, 'de-DE')+').'}); }
    var period2027 = end && end>=new Date(2027,0,1);
    if(q('q-fern')==='nein'){
      // Ob die Umrüstpflicht (§ 5 HeizkostenV) im Einzelfall gilt, klärt das Formular nicht – daher nur Prüfhinweis, kein Abzug, kein Brieftext
      if(period2027){ F.push({lvl:'warn', ...messages.meter()}); }
      else F.push({lvl:'info', ...messages.futureMeter()});
    }
    savings+=heiz*Math.min(pct,24)/100;
  }

  // 7. Gesamtvergleich
  var totPm = area>0 ? total/area/months : null;
  if(totPm!=null){
    var lvl = totPm>AVG_TOTAL*1.3 ? 'warn':'info';
    F.push({lvl:lvl, ...messages.average(totPm, AVG_TOTAL)});
  }

  // 8. Belegeinsicht immer
  F.push({lvl:'info', ...messages.records()});

  render(F, {savings:savings, total:total, nach:nach, blocksAll:blocksAll, bench:bench, totPm:totPm, start:start, end:end, zug:zug});
}

var LAST=null;
function estimatedBalance(S){
  if(S.nach==null) return null;
  var gp=S.nach-S.savings;
  if(S.blocksAll && S.nach>0 && gp<0) gp=0;
  return gp;
}
function paymentAllowed(S, pay){
  if(pay==='keine') return true;
  if(S.nach==null) return false;
  // A positive balance on the statement is required for wording about paying
  // or withholding a demand. A credit request needs an estimated credit.
  if(pay==='zurueck' || pay==='vorbehalt') return S.nach>0.005;
  if(pay==='guthaben') return estimatedBalance(S)<-0.005;
  return false;
}
function syncPaymentOptions(S, resetChoice){
  var select=$('#l-zahlung');
  Array.prototype.forEach.call(select.options,function(o){ o.disabled=!paymentAllowed(S,o.value); });
  if(resetChoice || !paymentAllowed(S,select.value)) select.value='keine';
}
function render(F, S){
  LAST={F:F,S:S};
  var order={bad:0,warn:1,info:2,ok:3};
  F.sort(function(a,b){return order[a.lvl]-order[b.lvl];});
  var nBad=F.filter(function(f){return f.lvl==='bad';}).length, nWarn=F.filter(function(f){return f.lvl==='warn';}).length;
  var html='<p class="c t">*** KOSTENLUPE ***</p><p class="c sm">'+ui('Prüfbeleg · ', 'Review summary · ')+fmtDate(new Date())+'<br>'+ui('nur auf Ihrem Gerät erstellt', 'created on your device')+'</p>'+
    '<div class="summary">'+
    '<div class="kpi sum"><div class="l">'+(S.savings>0?ui('Zu viel berechnet', "Estimated overcharge"):ui('Mögliche Ersparnis', "Potential savings"))+'</div><div class="v">'+eur(S.savings)+'</div><div class="s">'+ui('Schätzung nach Ihren Angaben', 'Estimate based on your entries')+'</div></div>'+
    '<div class="kpi '+(nBad?'bad':'')+'"><div class="v">'+nBad+'</div><div class="l">'+ui('klare Fehler gefunden', 'errors flagged')+'</div></div>'+
    '<div class="kpi '+(nWarn?'warn':'')+'"><div class="v">'+nWarn+'</div><div class="l">'+ui('Punkte zum Nachprüfen', 'items to review')+'</div></div>'+
    '</div>';
  F.forEach(function(f){
    html+='<div class="finding '+f.lvl+'"><h3><span class="tag">'+esc(f.tag)+'</span>'+esc(f.t)+'</h3><p>'+esc(f.p)+'</p>'+(f.save?'<p class="save"><small>'+ui('mögliche Ersparnis', 'potential savings')+'</small>−'+num(f.save)+'&nbsp;€</p>':'')+'</div>';
  });
  // Summenblock wie am Ende eines Kassenbons
  if(S.nach!=null){
    var gp=estimatedBalance(S);
    html+='<div class="total"><div class="ln"><span>'+(S.nach>=0?ui('Nachzahlung', "Balance due"):ui('Guthaben', "Credit"))+ui(' laut Vermieter', ' on the statement')+'</span><b>'+num(Math.abs(S.nach))+'</b></div>'+
      (S.savings>0?'<div class="ln x"><span>'+ui('Zu viel berechnet', 'Estimated overcharge')+'</span><b>−'+num(S.savings)+'</b></div>':'')+
      '<div class="ln tot"><span>'+(gp<-0.005?ui('Guthaben', "Credit"):ui('Nachzahlung', "Balance due"))+ui(' geprüft', ' after checks')+'</span><b>'+num(Math.abs(gp))+'&nbsp;€</b></div>'+
      '<p class="note">'+ui('Schätzung nach Ihren Angaben. Verbindlich ist erst die korrigierte Abrechnung.', 'Estimate based on your entries. The corrected statement determines the actual balance.')+'</p></div>';
  }
  if(S.bench.length){
    html+='<h3 style="margin-top:26px">'+ui('Ihre Posten im Vergleich zum Bundesdurchschnitt', 'Your costs compared with the German average')+'</h3><table class="bench"><thead><tr><th>'+ui('Posten', 'Cost item')+'</th><th class="num">'+ui('Sie', 'You')+'</th><th class="num">'+ui('Ø', 'Avg.')+'</th><th style="width:30%"></th></tr></thead><tbody>';
    S.bench.forEach(function(b){ var ratio=b.pm/b.avg; var w=Math.min(100,ratio/2.5*100); var cls=ratio>=2.2?'vhi':(ratio>=1.6?'hi':'');
      html+='<tr><td>'+esc(b.label)+'</td><td class="num">'+num(b.pm)+'</td><td class="num">'+num(b.avg)+'</td><td><div class="bar" title="'+num(ratio)+ui('-fach', ' times the average')+'"><i class="'+cls+'" style="width:'+w+'%"></i></div></td></tr>'; });
    html+='</tbody></table><p class="note">'+ui('Werte in €/m² pro Monat. Quelle der Durchschnittswerte: Betriebskostenspiegel des Deutschen Mieterbunds, Abrechnungsjahr 2024.', 'Figures in €/m² per month. Source: Deutscher Mieterbund operating cost index, 2024 billing year.')+'</p>';
  }
  html+='<div class="bon-foot"><p class="c sm">'+ui('Widerspruch: 12 Monate ab Zugang', 'Objection period: 12 months from receipt')+'<br>§ 556 Abs. 3 BGB</p><div class="barcode"></div><p class="c sm">'+ui('Vielen Dank fürs Nachrechnen.', 'Thank you for checking your statement.')+'</p></div>';
  $('#findings').innerHTML=html;
  // Druck-Animation nur beim ersten Ergebnis pro Seitenaufruf (reine Anzeige, siehe style.css „Bewegung“)
  if(!render.printed){ render.printed=true; var eg=$('#ergebnis'); eg.classList.add('print');
    if(!document.documentElement.classList.contains('seek')) setTimeout(function(){ eg.classList.remove('print'); },1700); }
  $('#ergebnis').classList.remove('hidden');
  var hasLetter=F.some(function(f){return f.letter;});
  $('#letter-box').classList.toggle('hidden', false);
  $('#no-letter').classList.toggle('hidden', hasLetter);
  syncPaymentOptions(S, true);
  buildLetter();
  $('#ergebnis').scrollIntoView({behavior:'smooth'});
}

function buildLetter(){
  if(!LAST) return;
  var F=LAST.F, S=LAST.S;
  var me=$('#l-name').value.trim()||'[Ihr Name]', addr=$('#l-adresse').value.trim()||'[Ihre Anschrift]';
  var ll=$('#l-vermieter').value.trim()||'[Name und Anschrift Vermieter/Hausverwaltung]';
  // Check again when a letter is generated, including after a selection event.
  syncPaymentOptions(S, false);
  var pay=$('#l-zahlung').value;
  var period=(S.start&&S.end)? fmtDate(S.start, 'de-DE')+' bis '+fmtDate(S.end, 'de-DE') : '[Abrechnungszeitraum]';
  var pts=F.filter(function(f){return f.letter;}).map(function(f,i){return (i+1)+'. '+f.letter;});
  var today=new Date().toLocaleDateString('de-DE');
  var t=me+'\n'+addr+'\n\n'+ll+'\n\n'+today+'\n\n'+
  'Widerspruch gegen die Betriebskostenabrechnung für den Zeitraum '+period+'\n\n'+
  'Sehr geehrte Damen und Herren,\n\n'+
  'hiermit erhebe ich Einwendungen gegen die Betriebskostenabrechnung für den Zeitraum '+period+(S.zug?', die mir am '+fmtDate(S.zug, 'de-DE')+' zugegangen ist':'')+'.\n\n';
  if(pts.length) t+='Im Einzelnen beanstande ich:\n\n'+pts.join('\n\n')+'\n\n';
  t+='Zudem bitte ich um Einsicht in sämtliche der Abrechnung zugrunde liegenden Belege, Rechnungen und Verträge gemäß § 259 BGB. Bitte nennen Sie mir hierfür zeitnah einen Termin.\n\n';
  if(pay==='zurueck') t+='Hinsichtlich des streitigen Betrags mache ich, soweit die Voraussetzungen vorliegen, ein Zurückbehaltungsrecht geltend.\n\n';
  else if(pay==='vorbehalt') t+='Die geforderte Nachzahlung leiste ich ausschließlich unter dem Vorbehalt der Rückforderung. Darin liegt kein Anerkenntnis der Abrechnung.\n\n';
  else if(pay==='guthaben') t+='Ich fordere Sie auf, das sich nach Korrektur ergebende Guthaben innerhalb von 14 Tagen auf mein Konto zu überweisen.\n\n';
  t+='Ich bitte um eine korrigierte Abrechnung innerhalb von vier Wochen.\n\nMit freundlichen Grüßen\n\n\n'+me;
  $('#brief').value=t;
}

/* ---------- Brief-Aktionen ---------- */
function copyLetter(){ var b=$('#brief'); b.select(); var done=function(){ var o=$('#copy-btn').textContent; $('#copy-btn').textContent=ui('Kopiert ✓', "Copied ✓"); setTimeout(function(){$('#copy-btn').textContent=o;},1800); };
  if(navigator.clipboard){ navigator.clipboard.writeText(b.value).then(done,function(){ try{document.execCommand('copy');done();}catch(e){} }); } else { try{document.execCommand('copy');done();}catch(e){} } }
function downloadLetter(){ var blob=new Blob([$('#brief').value],{type:'text/plain;charset=utf-8'}); var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='Widerspruch-Nebenkostenabrechnung.txt'; document.body.appendChild(a); a.click(); setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500); }
function printLetter(){ $('#print-letter').textContent=$('#brief').value; window.print(); }

/* ---------- Init ---------- */
function init(){
  if(!tbody) return;
  if(!restore()) DEFAULT_ROWS.forEach(function(id){addRow(id);});
  $('#l-zahlung').value='keine';
  updateSum();
  $('#add-row').addEventListener('click',function(){ addRow('andere'); });
  $('#add-row-cat').addEventListener('change',function(){ if(this.value){ addRow(this.value); this.value=''; save(); } });
  $('#add-row-cat').innerHTML='<option value="">'+ui('+ Weitere Kostenart wählen …', '+ Add a cost category …')+'</option>'+CATS.map(function(c){return '<option value="'+c.id+'">'+esc(ui(c.name, c.en))+'</option>';}).join('');
  $$('[data-save]').forEach(function(el){ el.addEventListener('input',function(){ updateSum(); save(); }); el.addEventListener('change',save); });
  $$('.q input').forEach(function(el){ el.addEventListener('change',save); });
  $('#run').addEventListener('click',check);
  $('#example').addEventListener('click',loadExample);
  var exHero=$('#example-hero'); if(exHero) exHero.addEventListener('click',loadExample);
  $('#reset').addEventListener('click',reset);
  ['#l-name','#l-adresse','#l-vermieter','#l-zahlung'].forEach(function(s){ $(s).addEventListener('input',buildLetter); $(s).addEventListener('change',buildLetter); });
  $('#copy-btn').addEventListener('click',copyLetter);
  $('#dl-btn').addEventListener('click',downloadLetter);
  $('#print-btn').addEventListener('click',printLetter);
}
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();

