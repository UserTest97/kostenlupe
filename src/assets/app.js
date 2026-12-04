/* Kostenlupe – Nebenkostenabrechnung prüfen. Läuft komplett im Browser, keine Datenübertragung. */
(function(){
'use strict';

// Durchschnitt Euro/m²/Monat laut DMB-Betriebskostenspiegel (Abrechnungsjahr 2024, veröffentlicht 18.12.2025)
var AVG_TOTAL = 2.67;
var CATS = [
  {id:'heizung',   name:'Heizung & Warmwasser',            avg:1.32, peak:2.18, ok:'yes', heat:true, hint:'Inkl. Wartung, Messdienst, CO₂-Kosten'},
  {id:'wasser',    name:'Wasser & Abwasser',               avg:0.29, ok:'yes', hint:'Kaltwasser, Entwässerung'},
  {id:'grundsteuer',name:'Grundsteuer',                    avg:0.18, ok:'yes'},
  {id:'muell',     name:'Müllbeseitigung',                 avg:0.16, ok:'yes'},
  {id:'reinigung', name:'Gebäudereinigung',                avg:0.21, ok:'yes', hint:'Treppenhaus, Ungezieferbekämpfung'},
  {id:'garten',    name:'Gartenpflege',                    avg:0.15, ok:'yes'},
  {id:'versicherung',name:'Sach- & Haftpflichtversicherung',avg:0.31, ok:'yes', hint:'Gebäude-, Glas-, Haftpflichtversicherung'},
  {id:'hauswart',  name:'Hauswart / Hausmeister',          avg:0.32, ok:'part', hint:'Nur Pflege & Kontrolle, keine Reparatur oder Verwaltung'},
  {id:'beleuchtung',name:'Allgemeinstrom / Beleuchtung',   avg:0.06, ok:'yes'},
  {id:'aufzug',    name:'Aufzug',                          avg:0.20, ok:'yes'},
  {id:'strasse',   name:'Straßenreinigung / Winterdienst', avg:0.04, ok:'yes'},
  {id:'schornstein',name:'Schornsteinreinigung',           avg:0.04, ok:'yes'},
  {id:'kabel',     name:'Kabel-TV / Gemeinschaftsantenne', avg:0.07, ok:'cable', hint:'Seit 1.7.2024 nicht mehr umlagefähig'},
  {id:'sonstige',  name:'Sonstige Betriebskosten',         avg:0.07, ok:'contract', hint:'Nur wenn im Mietvertrag einzeln benannt'},
  {id:'verwaltung',name:'Verwaltungskosten',               ok:'no', hint:'Nicht umlagefähig (§ 1 Abs. 2 BetrKV)'},
  {id:'reparatur', name:'Reparatur / Instandhaltung',      ok:'no', hint:'Nicht umlagefähig (§ 1 Abs. 2 BetrKV)'},
  {id:'bank',      name:'Kontoführung / Porto / Mahnkosten',ok:'no', hint:'Gehören zu den Verwaltungskosten'},
  {id:'ruecklage', name:'Instandhaltungsrücklage',         ok:'no', hint:'Nicht umlagefähig'},
  {id:'andere',    name:'Anderer Posten (frei benennen)',  ok:'unknown'}
];
var DEFAULT_ROWS = ['heizung','wasser','grundsteuer','muell','reinigung','garten','versicherung','hauswart','beleuchtung'];
var CAT = {}; CATS.forEach(function(c){CAT[c.id]=c;});

var $ = function(s,r){return (r||document).querySelector(s);};
var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
var eur = function(v){return (Math.round(v*100)/100).toLocaleString('de-DE',{style:'currency',currency:'EUR'});};
var num = function(v){return v.toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2});};
var parseNum = function(s){ if(s==null) return 0; s=String(s).trim().replace(/\s/g,'').replace(/€/g,''); if(!s) return 0;
  if(s.indexOf(',')>-1){ s=s.replace(/\./g,'').replace(',','.'); } var n=parseFloat(s); return isNaN(n)?0:n; };
var fmtDate = function(d){return d? d.toLocaleDateString('de-DE',{day:'2-digit',month:'2-digit',year:'numeric'}):'–';};
var parseDate = function(s){ if(!s) return null; var p=s.split('-'); if(p.length!==3) return null; return new Date(+p[0],+p[1]-1,+p[2]); };
function addMonths(d,m){ var day=d.getDate(); var r=new Date(d.getFullYear(), d.getMonth()+m, 1);
  var last=new Date(r.getFullYear(), r.getMonth()+1, 0).getDate(); r.setDate(Math.min(day,last));
  // Monatsende bleibt Monatsende
  var lastOfD=new Date(d.getFullYear(), d.getMonth()+1, 0).getDate(); if(day===lastOfD) r.setDate(last); return r; }
function daysBetween(a,b){ return Math.round((b-a)/86400000); }
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}

/* ---------- Tabelle Kostenposten ---------- */
var tbody = $('#cost-rows');
function catOptions(sel){ return CATS.map(function(c){return '<option value="'+c.id+'"'+(c.id===sel?' selected':'')+'>'+esc(c.name)+'</option>';}).join(''); }
function addRow(catId, amount, label){
  var tr=document.createElement('tr');
  tr.innerHTML='<td><select class="r-cat" aria-label="Kostenart">'+catOptions(catId||'andere')+'</select>'+
    '<input type="text" class="r-label'+((catId||'andere')==='andere'?'':' hidden')+'" placeholder="Bezeichnung wie in der Abrechnung" aria-label="Bezeichnung" style="margin-top:6px">'+
    '<span class="hint"></span></td>'+
    '<td class="amt"><input type="text" inputmode="decimal" class="r-amt" placeholder="0,00" aria-label="Ihr Anteil in Euro"></td>'+
    '<td class="del"><button type="button" class="icon-btn" title="Zeile entfernen" aria-label="Zeile entfernen">×</button></td>';
  tbody.appendChild(tr);
  if(amount!=null) $('.r-amt',tr).value = String(amount).replace('.',',');
  if(label) $('.r-label',tr).value = label;
  updateHint(tr);
  $('.r-cat',tr).addEventListener('change',function(){ updateHint(tr); $('.r-label',tr).classList.toggle('hidden', this.value!=='andere'); updateSum(); save(); });
  $('.r-amt',tr).addEventListener('input',function(){ updateSum(); save(); });
  $('.r-label',tr).addEventListener('input',save);
  $('.icon-btn',tr).addEventListener('click',function(){ tr.remove(); updateSum(); save(); });
}
function updateHint(tr){ var c=CAT[$('.r-cat',tr).value]; $('.hint',tr).textContent = c.hint||''; }
function rows(){ return $$('tr',tbody).map(function(tr){ var id=$('.r-cat',tr).value; var lbl=$('.r-label',tr).value.trim();
  return {cat:CAT[id], amount:parseNum($('.r-amt',tr).value), label: id==='andere' ? (lbl||'Sonstiger Posten') : CAT[id].name}; }); }
function updateSum(){ var s=rows().reduce(function(a,r){return a+r.amount;},0); $('#cost-sum').textContent=eur(s);
  var vz=parseNum($('#vorauszahlung').value); var diff=s-vz; var el=$('#cost-diff');
  if(!vz){ el.textContent=''; return; }
  el.textContent = diff>0.005 ? 'Nachzahlung laut Ihren Zahlen: '+eur(diff) : (diff< -0.005 ? 'Guthaben laut Ihren Zahlen: '+eur(-diff) : 'Ausgeglichen'); }

/* ---------- Speichern im Browser (nur lokal) ---------- */
var STORE='kostenlupe-v1';
function collect(){ var d={f:{},q:{},rows:[]};
  $$('[data-save]').forEach(function(el){ d.f[el.id]=el.value; });
  $$('.q input[type=radio]:checked').forEach(function(el){ d.q[el.name]=el.value; });
  $$('tr',tbody).forEach(function(tr){ d.rows.push([$('.r-cat',tr).value,$('.r-amt',tr).value,$('.r-label',tr).value]); });
  return d; }
function save(){ try{ localStorage.setItem(STORE, JSON.stringify(collect())); }catch(e){} }
function restore(){ var d=null; try{ d=JSON.parse(localStorage.getItem(STORE)||'null'); }catch(e){}
  if(!d||!d.rows) return false;
  Object.keys(d.f||{}).forEach(function(k){ var el=document.getElementById(k); if(el) el.value=d.f[k]; });
  Object.keys(d.q||{}).forEach(function(k){ var el=$('input[name="'+k+'"][value="'+d.q[k]+'"]'); if(el) el.checked=true; });
  tbody.innerHTML=''; d.rows.forEach(function(r){ addRow(r[0], null, r[2]); $('tr:last-child .r-amt',tbody).value=r[1]; });
  return true; }
function reset(){ try{ localStorage.removeItem(STORE);}catch(e){} location.reload(); }

/* ---------- Beispiel ---------- */
function loadExample(){
  var y=new Date().getFullYear()-1, z=new Date(); z.setDate(z.getDate()-21);
  var iso=function(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');};
  var dl=new Date(y+1,11,31); if(z>dl) z=dl;
  $('#abr-beginn').value=y+'-01-01'; $('#abr-ende').value=y+'-12-31'; $('#zugang').value=iso(z);
  $('#flaeche').value='68'; $('#vorauszahlung').value='2.040,00'; $('#heizart').value='gas';
  tbody.innerHTML='';
  [['heizung','1.180,40'],['wasser','262,10'],['grundsteuer','151,30'],['muell','139,80'],['reinigung','248,00'],
   ['versicherung','265,50'],['hauswart','412,00'],['beleuchtung','48,20'],['kabel','98,40'],['verwaltung','96,00']]
   .forEach(function(r){ addRow(r[0]); $('tr:last-child .r-amt',tbody).value=r[1]; });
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
  var area=parseNum($('#flaeche').value), vz=parseNum($('#vorauszahlung').value), heat=$('#heizart').value;
  var R=rows().filter(function(r){return r.amount>0;});
  var total=R.reduce(function(a,r){return a+r.amount;},0);
  var nach = vz? total-vz : null;
  var today=new Date(); today.setHours(0,0,0,0);
  var months = (start&&end)? Math.max(1, Math.round((daysBetween(start,end)+1)/30.4375)) : 12;
  var savings=0, blocksAll=false, S_einwOk=null;

  if(!R.length){ alert('Bitte tragen Sie mindestens einen Kostenposten mit Betrag ein.'); return; }

  // 1. Abrechnungszeitraum
  if(start&&end){
    var periodDays=daysBetween(start,end)+1;
    if(periodDays>366){ F.push({lvl:'bad',tag:'Formfehler',t:'Abrechnungszeitraum länger als 12 Monate',
      p:'Ihr Abrechnungszeitraum umfasst '+months+' Monate. Nach § 556 Abs. 3 Satz 1 BGB muss jährlich abgerechnet werden – ein Zeitraum über 12 Monate macht die Abrechnung angreifbar.',
      letter:'Der Abrechnungszeitraum ('+fmtDate(start)+' bis '+fmtDate(end)+') überschreitet zwölf Monate und verstößt damit gegen § 556 Abs. 3 Satz 1 BGB.'}); blocksAll=true; }
  }

  // 2. Abrechnungsfrist
  if(end&&zug){
    var deadline=addMonths(end,12);
    if(zug>deadline){
      var s = (nach!=null && nach>0)? nach : 0;
      F.push({lvl:'bad',tag:'Frist versäumt',t:'Die Abrechnung kam zu spät – Nachzahlung entfällt in der Regel',
        p:'Für den Zeitraum bis '+fmtDate(end)+' musste die Abrechnung spätestens am '+fmtDate(deadline)+' bei Ihnen sein. Sie kam am '+fmtDate(zug)+'. Nach § 556 Abs. 3 Satz 3 BGB kann der Vermieter dann keine Nachzahlung mehr verlangen, außer er hat die Verspätung nicht zu vertreten. Ein Guthaben muss er Ihnen trotzdem auszahlen.',
        save:s, letter:'Die Abrechnung ist mir erst am '+fmtDate(zug)+' zugegangen. Die Abrechnungsfrist endete am '+fmtDate(deadline)+'. Eine Nachforderung ist daher gemäß § 556 Abs. 3 Satz 3 BGB ausgeschlossen.'});
      if(s) savings+=s; blocksAll=true;
    } else {
      F.push({lvl:'ok',tag:'Fristgerecht',t:'Abrechnungsfrist eingehalten',p:'Die Abrechnung ist innerhalb der 12-Monats-Frist (bis '+fmtDate(deadline)+') angekommen.'});
    }
  }

  // 3. Einwendungsfrist
  if(zug){
    var einw=addMonths(zug,12); var left=daysBetween(today,einw);
    S_einwOk = left>=0;
    if(left<0) F.push({lvl:'warn',tag:'Einwendungsfrist',t:'Ihre Einwendungsfrist ist wahrscheinlich abgelaufen',
      p:'Einwendungen müssen innerhalb von 12 Monaten nach Zugang erhoben werden (§ 556 Abs. 3 Satz 5 und 6 BGB). Ausnahme: Ist die Abrechnung formell unwirksam, läuft die Frist gar nicht erst an. Lassen Sie das im Zweifel beim Mieterverein prüfen.'});
    else F.push({lvl:'info',tag:'Ihre Frist',t:'Widersprechen Sie bis spätestens '+fmtDate(einw),
      p:'Noch '+left+' Tage. Danach sind Einwendungen grundsätzlich ausgeschlossen (§ 556 Abs. 3 Satz 6 BGB). Gehen Sie auf Nummer sicher und schicken Sie den Widerspruch deutlich früher – nachweisbar, z. B. per Einwurf-Einschreiben.'});
  }

  // 4. Formelle Mindestangaben
  var formal=[];
  if(q('q-gesamt')==='nein') formal.push('die Gesamtkosten je Kostenart');
  if(q('q-schluessel')==='nein') formal.push('den Verteilerschlüssel');
  if(q('q-vz')==='nein') formal.push('den Abzug meiner Vorauszahlungen');
  if(formal.length){
    F.push({lvl:'bad',tag:'Formfehler',t:'Pflichtangaben fehlen – Abrechnung formell unwirksam',
      p:'Es fehlt: '+formal.join(', ')+'. Eine formell unwirksame Abrechnung macht eine Nachzahlung nicht fällig, bis der Vermieter eine korrekte Abrechnung vorlegt. Wichtig: Bei formellen Fehlern beginnt Ihre Einwendungsfrist nicht zu laufen (BGH, VIII ZR 27/10).',
      letter:'Die Abrechnung ist formell unwirksam, da sie '+formal.join(', ')+' nicht enthält. Eine Nachforderung ist daher nicht fällig.'});
    blocksAll=true;
  }

  // 5. Posten prüfen
  var bench=[];
  R.forEach(function(r){
    var c=r.cat;
    if(c.ok==='no'){
      F.push({lvl:'bad',tag:'Nicht umlagefähig',t:r.label+': '+eur(r.amount),
        p:'Verwaltungs-, Instandhaltungs- und Reparaturkosten sind keine Betriebskosten und dürfen nicht auf Mieter umgelegt werden (§ 1 Abs. 2 BetrKV) – auch nicht, wenn der Mietvertrag etwas anderes sagt.',
        save:r.amount, letter:'Die Position „'+r.label+'“ ('+eur(r.amount)+') ist nach § 1 Abs. 2 BetrKV nicht umlagefähig und ist zu streichen.'});
      savings+=r.amount;
    }
    if(c.ok==='cable' && end){
      var cut=new Date(2024,6,1);
      if(end>=cut){
        var s0 = start||addMonths(end,-12); var tot=daysBetween(s0,end)+1;
        var after=daysBetween(s0>cut?s0:cut,end)+1; var share=Math.max(0,Math.min(1,after/tot));
        var sv=r.amount*share;
        F.push({lvl:'bad',tag:'Nicht mehr umlagefähig',t:'Kabel-TV-Gebühren nach dem 30.06.2024',
          p:'Mit dem Ende des Nebenkostenprivilegs dürfen Kabelgebühren seit dem 1. Juli 2024 nicht mehr über die Nebenkosten abgerechnet werden. '+(share<1?'Für die Zeit davor bleiben sie zulässig. Anteilig sind ':'Damit sind ')+'rund '+eur(sv)+' zu viel.',
          save:sv, letter:'Die Kosten für den Kabelanschluss sind seit dem 01.07.2024 nicht mehr umlagefähig (Wegfall des sogenannten Nebenkostenprivilegs nach Ablauf der Übergangsfrist am 30.06.2024). Für den Zeitraum ab dem 01.07.2024 sind '+eur(sv)+' zu streichen.'});
        savings+=sv;
      }
    }
    if(c.ok==='contract' && q('q-sonstige')!=='ja'){
      var bad=q('q-sonstige')==='nein';
      F.push({lvl:bad?'bad':'warn',tag:bad?'Nicht vereinbart':'Prüfen',t:'„Sonstige Betriebskosten“: '+eur(r.amount),
        p:'Sonstige Betriebskosten (§ 2 Nr. 17 BetrKV) dürfen nur umgelegt werden, wenn sie im Mietvertrag konkret benannt sind (z. B. „Wartung der Rauchmelder“). Ein pauschaler Verweis reicht nicht.',
        save:bad?r.amount:0, letter:'Die Position „Sonstige Betriebskosten“ ('+eur(r.amount)+') ist nicht umlagefähig, da diese Kosten im Mietvertrag nicht im Einzelnen vereinbart sind.'});
      if(bad) savings+=r.amount;
    }
    if(c.ok==='part' && q('q-hauswart')!=='ja'){
      F.push({lvl:'warn',tag:'Prüfen',t:'Hauswart: '+eur(r.amount),
        p:'Hausmeisterkosten sind nur umlagefähig, soweit es um Pflege, Reinigung und Kontrolle geht. Anteile für Reparaturen, Verwaltung oder Wohnungsabnahmen müssen herausgerechnet sein. Verlangen Sie den Hausmeistervertrag und die Tätigkeitsaufstellung.',
        letter:'In den Hauswartkosten ('+eur(r.amount)+') sind voraussichtlich nicht umlagefähige Anteile für Instandhaltung und Verwaltung enthalten. Ich bitte um Vorlage des Hauswartvertrags und um Herausrechnung dieser Anteile.'});
    }
    if(c.ok==='unknown'){
      F.push({lvl:'warn',tag:'Prüfen',t:r.label+': '+eur(r.amount),
        p:'Diesen Posten kann das Tool nicht automatisch zuordnen. Prüfen Sie, ob er in § 2 BetrKV aufgeführt und im Mietvertrag vereinbart ist. Begriffe wie „Verwaltung“, „Reparatur“, „Wartung Fenster/Türen“ oder „Rücklage“ deuten auf nicht umlagefähige Kosten hin.'});
    }
    if(c.avg && area>0){
      var pm=r.amount/area/months; bench.push({label:r.label,pm:pm,avg:c.avg,peak:c.peak});
      var ratio=pm/c.avg;
      if(c.ok!=='cable' && ratio>=1.6 && r.amount>30){
        F.push({lvl:'warn',tag:'Auffällig hoch',t:r.label+' liegt beim '+num(ratio)+'-fachen des Durchschnitts',
          p:'Sie zahlen '+num(pm)+' €/m² im Monat, der bundesweite Durchschnitt liegt bei '+num(c.avg)+' €/m²'+(c.peak?' (Spitzenwert '+num(c.peak)+' €)':'')+'. Das ist kein Beweis für einen Fehler, aber ein guter Grund für eine Belegeinsicht. Der Vermieter muss wirtschaftlich handeln (§ 556 Abs. 3 Satz 1 BGB).',
          letter:'Die Kosten für „'+r.label+'“ liegen mit '+num(pm)+' €/m²/Monat erheblich über dem Bundesdurchschnitt von '+num(c.avg)+' €/m²/Monat (Betriebskostenspiegel des Deutschen Mieterbunds). Ich bitte um Erläuterung und Prüfung im Hinblick auf das Wirtschaftlichkeitsgebot.'});
      }
    }
  });

  // 6. Heizkosten
  var heizRow=R.filter(function(r){return r.cat.heat;}); var heiz=heizRow.reduce(function(a,r){return a+r.amount;},0);
  if(heiz>0){
    var pct=0;
    if(q('q-verbrauch')==='nein'){ pct+=15; F.push({lvl:'bad',tag:'Kürzungsrecht 15 %',t:'Heizkosten nicht nach Verbrauch abgerechnet',
      p:'Wird entgegen der Heizkostenverordnung nicht verbrauchsabhängig abgerechnet (z. B. nur nach Wohnfläche), dürfen Sie Ihren Heizkostenanteil um 15 % kürzen (§ 12 Abs. 1 Satz 1 HeizkostenV) – vom gesamten Heizkostenanteil, nicht nur von der Nachzahlung.',
      save:heiz*0.15, letter:'Die Heiz- und Warmwasserkosten wurden nicht verbrauchsabhängig abgerechnet. Ich mache daher mein Kürzungsrecht nach § 12 Abs. 1 Satz 1 HeizkostenV geltend und kürze meinen Anteil um 15 % ('+eur(heiz*0.15)+').'}); }
    if((heat==='gas'||heat==='oel'||heat==='fern') && q('q-co2')==='nein'){ pct+=3; F.push({lvl:'bad',tag:'Kürzungsrecht 3 %',t:'CO₂-Kosten nicht ausgewiesen',
      p:'Seit 2023 muss der Vermieter die CO₂-Kosten nach dem Stufenmodell aufteilen und in der Heizkostenabrechnung ausweisen, samt Einstufung des Gebäudes. Fehlt das, dürfen Sie Ihren Heizkostenanteil um 3 % kürzen (§ 7 Abs. 4 CO2KostAufG).'+(heat==='fern'?' Bei Fernwärme gilt das, soweit sie fossil erzeugt wird – fragen Sie nach.':''),
      save:heiz*0.03, letter:'Die Heizkostenabrechnung weist weder den auf mich entfallenden Anteil an den Kohlendioxidkosten noch die Einstufung des Gebäudes aus. Ich kürze meinen Heizkostenanteil daher gemäß § 7 Abs. 4 CO2KostAufG um 3 % ('+eur(heiz*0.03)+').'}); }
    // Monatliche Verbrauchsinfo (§ 6a HeizkostenV) ist nur bei fernablesbarer Ausstattung Pflicht
    if(q('q-info')==='nein' && q('q-fern')==='unklar'){ F.push({lvl:'warn',tag:'Prüfen',t:'Keine monatliche Verbrauchsinformation',
      p:'Eine monatliche Verbrauchsinformation muss der Vermieter nur schicken, wenn fernablesbare Zähler eingebaut sind (§ 6a HeizkostenV). Klären Sie zuerst, ob Ihre Zähler fernablesbar sind, also ob noch jemand zum Ablesen in die Wohnung kommt. Nur dann dürfen Sie wegen fehlender Monatsinfos um 3 % kürzen (§ 12 Abs. 1 HeizkostenV).'}); }
    if(q('q-info')==='nein' && q('q-fern')==='ja'){ pct+=3; F.push({lvl:'warn',tag:'Kürzungsrecht 3 %',t:'Keine monatliche Verbrauchsinformation',
      p:'Bei fernablesbaren Zählern muss der Vermieter Ihnen monatlich Ihren Verbrauch mitteilen (§ 6a HeizkostenV). Bleibt das aus, dürfen Sie um 3 % kürzen (§ 12 Abs. 1 HeizkostenV).',
      save:heiz*0.03, letter:'Trotz fernablesbarer Ausstattung habe ich keine monatlichen Verbrauchsinformationen nach § 6a HeizkostenV erhalten. Ich kürze meinen Heizkostenanteil daher gemäß § 12 Abs. 1 HeizkostenV um 3 % ('+eur(heiz*0.03)+').'}); }
    var period2027 = end && end>=new Date(2027,0,1);
    if(q('q-fern')==='nein'){
      // Ob die Umrüstpflicht (§ 5 HeizkostenV) im Einzelfall gilt, klärt das Formular nicht – daher nur Prüfhinweis, kein Abzug, kein Brieftext
      if(period2027){ F.push({lvl:'warn',tag:'Prüfen',t:'Zähler nicht fernablesbar',
        p:'Bis 31. Dezember 2026 mussten Heizkostenverteiler und Wärmezähler grundsätzlich fernablesbar sein (§ 5 HeizkostenV). Gilt diese Pflicht für Ihr Haus und gibt es keine Ausnahme, kann ein Kürzungsrecht von 3 % für die Zeit ab 2027 bestehen (§ 12 HeizkostenV). Ob das bei Ihnen zutrifft, kann dieser Check nicht feststellen. Fragen Sie den Vermieter, warum nicht umgerüstet wurde, oder lassen Sie es beim Mieterverein prüfen.'}); }
      else F.push({lvl:'info',tag:'Gut zu wissen',t:'Ab 2027: mögliches Kürzungsrecht bei alten Zählern',
        p:'Bis 31. Dezember 2026 müssen Heizkostenverteiler und Wärmezähler grundsätzlich fernablesbar sein (§ 5 HeizkostenV). Hängen danach noch alte Geräte und gilt keine Ausnahme, kann in späteren Abrechnungen ein Kürzungsrecht bestehen. Prüfen Sie das dann im Einzelfall.'});
    }
    savings+=heiz*Math.min(pct,24)/100;
  }

  // 7. Gesamtvergleich
  var totPm = area>0 ? total/area/months : null;
  if(totPm!=null){
    var lvl = totPm>AVG_TOTAL*1.3 ? 'warn':'info';
    F.push({lvl:lvl,tag:'Vergleich',t:'Ihre Nebenkosten: '+num(totPm)+' €/m² im Monat',
      p:'Bundesdurchschnitt laut Betriebskostenspiegel: '+num(AVG_TOTAL)+' €/m² im Monat (Abrechnungsjahr 2024). '+(totPm>AVG_TOTAL*1.3?'Sie liegen deutlich darüber.':(totPm>AVG_TOTAL?'Sie liegen etwas darüber.':'Sie liegen im oder unter dem Durchschnitt.'))});
  }

  // 8. Belegeinsicht immer
  F.push({lvl:'info',tag:'Tipp',t:'Belegeinsicht verlangen',
    p:'Sie dürfen die Rechnungen und Verträge zur Abrechnung einsehen (§ 259 BGB). Solange der Vermieter die Einsicht verweigert, müssen Sie eine Nachzahlung nicht leisten. Bei der Einsicht dürfen Sie Belege abfotografieren.'});

  render(F, {einwOk:S_einwOk, savings:savings, total:total, nach:nach, blocksAll:blocksAll, bench:bench, totPm:totPm, start:start, end:end, zug:zug});
}

var LAST=null;
function render(F, S){
  LAST={F:F,S:S};
  var order={bad:0,warn:1,info:2,ok:3};
  F.sort(function(a,b){return order[a.lvl]-order[b.lvl];});
  var nBad=F.filter(function(f){return f.lvl==='bad';}).length, nWarn=F.filter(function(f){return f.lvl==='warn';}).length;
  var html='<p class="c t">*** KOSTENLUPE ***</p><p class="c sm">Prüfbeleg · '+fmtDate(new Date())+'<br>nur auf Ihrem Gerät erstellt</p>'+
    '<div class="summary">'+
    '<div class="kpi sum"><div class="l">'+(S.savings>0?'Zu viel berechnet':'Mögliche Ersparnis')+'</div><div class="v">'+eur(S.savings)+'</div><div class="s">Schätzung nach Ihren Angaben</div></div>'+
    '<div class="kpi '+(nBad?'bad':'')+'"><div class="v">'+nBad+'</div><div class="l">klare Fehler gefunden</div></div>'+
    '<div class="kpi '+(nWarn?'warn':'')+'"><div class="v">'+nWarn+'</div><div class="l">Punkte zum Nachprüfen</div></div>'+
    '</div>';
  F.forEach(function(f){
    html+='<div class="finding '+f.lvl+'"><h3><span class="tag">'+esc(f.tag)+'</span>'+esc(f.t)+'</h3><p>'+esc(f.p)+'</p>'+(f.save?'<p class="save"><small>mögliche Ersparnis</small>−'+num(f.save)+'&nbsp;€</p>':'')+'</div>';
  });
  // Summenblock wie am Ende eines Kassenbons
  if(S.nach!=null){
    var gp=S.nach-S.savings; if(S.blocksAll && S.nach>0 && gp<0) gp=0;
    html+='<div class="total"><div class="ln"><span>'+(S.nach>=0?'Nachzahlung':'Guthaben')+' laut Vermieter</span><b>'+num(Math.abs(S.nach))+'</b></div>'+
      (S.savings>0?'<div class="ln x"><span>Zu viel berechnet</span><b>−'+num(S.savings)+'</b></div>':'')+
      '<div class="ln tot"><span>'+(gp<-0.005?'Guthaben':'Nachzahlung')+' geprüft</span><b>'+num(Math.abs(gp))+'&nbsp;€</b></div>'+
      '<p class="note">Schätzung nach Ihren Angaben. Verbindlich ist erst die korrigierte Abrechnung.</p></div>';
  }
  if(S.bench.length){
    html+='<h3 style="margin-top:26px">Ihre Posten im Vergleich zum Bundesdurchschnitt</h3><table class="bench"><thead><tr><th>Posten</th><th class="num">Sie</th><th class="num">Ø</th><th style="width:30%"></th></tr></thead><tbody>';
    S.bench.forEach(function(b){ var ratio=b.pm/b.avg; var w=Math.min(100,ratio/2.5*100); var cls=ratio>=2.2?'vhi':(ratio>=1.6?'hi':'');
      html+='<tr><td>'+esc(b.label)+'</td><td class="num">'+num(b.pm)+'</td><td class="num">'+num(b.avg)+'</td><td><div class="bar" title="'+num(ratio)+'-fach"><i class="'+cls+'" style="width:'+w+'%"></i></div></td></tr>'; });
    html+='</tbody></table><p class="note">Werte in €/m² pro Monat. Quelle der Durchschnittswerte: Betriebskostenspiegel des Deutschen Mieterbunds, Abrechnungsjahr 2024.</p>';
  }
  html+='<div class="bon-foot"><p class="c sm">Widerspruch: 12 Monate ab Zugang<br>§ 556 Abs. 3 BGB</p><div class="barcode"></div><p class="c sm">Vielen Dank fürs Nachrechnen.</p></div>';
  $('#findings').innerHTML=html;
  // Druck-Animation nur beim ersten Ergebnis pro Seitenaufruf (reine Anzeige, siehe style.css „Bewegung“)
  if(!render.printed){ render.printed=true; var eg=$('#ergebnis'); eg.classList.add('print');
    if(!document.documentElement.classList.contains('seek')) setTimeout(function(){ eg.classList.remove('print'); },1700); }
  $('#ergebnis').classList.remove('hidden');
  var hasLetter=F.some(function(f){return f.letter;});
  $('#letter-box').classList.toggle('hidden', false);
  $('#no-letter').classList.toggle('hidden', hasLetter);
  if(S.nach!=null && S.nach<0 && $('#l-zahlung').value==='zurueck') $('#l-zahlung').value='guthaben';
  if(S.nach!=null && S.nach>0 && $('#l-zahlung').value==='guthaben') $('#l-zahlung').value='zurueck';
  buildLetter();
  $('#ergebnis').scrollIntoView({behavior:'smooth'});
}

function buildLetter(){
  if(!LAST) return;
  var F=LAST.F, S=LAST.S;
  var me=$('#l-name').value.trim()||'[Ihr Name]', addr=$('#l-adresse').value.trim()||'[Ihre Anschrift]';
  var ll=$('#l-vermieter').value.trim()||'[Name und Anschrift Vermieter/Hausverwaltung]';
  var pay=$('#l-zahlung').value;
  var period=(S.start&&S.end)? fmtDate(S.start)+' bis '+fmtDate(S.end) : '[Abrechnungszeitraum]';
  var pts=F.filter(function(f){return f.letter;}).map(function(f,i){return (i+1)+'. '+f.letter;});
  var today=new Date().toLocaleDateString('de-DE');
  var t=me+'\n'+addr+'\n\n'+ll+'\n\n'+today+'\n\n'+
  'Widerspruch gegen die Betriebskostenabrechnung für den Zeitraum '+period+'\n\n'+
  'Sehr geehrte Damen und Herren,\n\n'+
  'hiermit erhebe ich '+(S.einwOk===false?'':'fristgerecht ')+'Einwendungen gegen die Betriebskostenabrechnung für den Zeitraum '+period+(S.zug?', die mir am '+fmtDate(S.zug)+' zugegangen ist':'')+'.\n\n';
  if(pts.length) t+='Im Einzelnen beanstande ich:\n\n'+pts.join('\n\n')+'\n\n';
  t+='Zudem bitte ich um Einsicht in sämtliche der Abrechnung zugrunde liegenden Belege, Rechnungen und Verträge gemäß § 259 BGB. Bitte nennen Sie mir hierfür zeitnah einen Termin.\n\n';
  if(pay==='zurueck') t+='Bis zur Vorlage einer korrigierten Abrechnung und zur Gewährung der Belegeinsicht mache ich von meinem Zurückbehaltungsrecht Gebrauch und leiste die geforderte Nachzahlung nicht.\n\n';
  else if(pay==='vorbehalt') t+='Die geforderte Nachzahlung leiste ich ausschließlich unter dem Vorbehalt der Rückforderung. Darin liegt kein Anerkenntnis der Abrechnung.\n\n';
  else if(pay==='guthaben') t+='Ich fordere Sie auf, das sich nach Korrektur ergebende Guthaben innerhalb von 14 Tagen auf mein Konto zu überweisen.\n\n';
  t+='Ich bitte um eine korrigierte Abrechnung innerhalb von vier Wochen.\n\nMit freundlichen Grüßen\n\n\n'+me;
  $('#brief').value=t;
}

/* ---------- Brief-Aktionen ---------- */
function copyLetter(){ var b=$('#brief'); b.select(); var done=function(){ var o=$('#copy-btn').textContent; $('#copy-btn').textContent='Kopiert ✓'; setTimeout(function(){$('#copy-btn').textContent=o;},1800); };
  if(navigator.clipboard){ navigator.clipboard.writeText(b.value).then(done,function(){ try{document.execCommand('copy');done();}catch(e){} }); } else { try{document.execCommand('copy');done();}catch(e){} } }
function downloadLetter(){ var blob=new Blob([$('#brief').value],{type:'text/plain;charset=utf-8'}); var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='Widerspruch-Nebenkostenabrechnung.txt'; document.body.appendChild(a); a.click(); setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500); }
function printLetter(){ $('#print-letter').textContent=$('#brief').value; window.print(); }

/* ---------- Init ---------- */
function init(){
  if(!tbody) return;
  if(!restore()) DEFAULT_ROWS.forEach(function(id){addRow(id);});
  updateSum();
  $('#add-row').addEventListener('click',function(){ addRow('andere'); });
  $('#add-row-cat').addEventListener('change',function(){ if(this.value){ addRow(this.value); this.value=''; save(); } });
  $('#add-row-cat').innerHTML='<option value="">+ Weitere Kostenart wählen …</option>'+CATS.map(function(c){return '<option value="'+c.id+'">'+esc(c.name)+'</option>';}).join('');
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
