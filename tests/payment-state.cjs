const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
// Run after python3 build.py. Pass a different checkout path optionally.
const root=process.argv[2]||process.cwd(), src=fs.readFileSync(root+'/src/assets/app.js','utf8');
const messages=fs.readFileSync(root+'/src/assets/finding-messages.js','utf8');
function make(lang, saved=null, now='2026-12-28T12:00:00'){
 const html=fs.readFileSync(root+'/dist/'+(lang==='en'?'en/':'')+'index.html','utf8');
 class FixtureDate extends Date { constructor(...args){super(...(args.length?args:[now]));} static now(){return new Date(now).getTime()}}
 const ids={},radio={},all=[],trlist=[],events={}, options={}, actions={copied:[],downloaded:0,printed:0};
 let storage=saved, confirmAnswer=true;
 function node(id='',value='',classes=''){ const obj={id,value,disabled:false,textContent:'',handlers:{},classes:new Set(classes.split(/\s+/).filter(Boolean)),
 classList:{contains(c){return obj.classes.has(c)},add(c){obj.classes.add(c)},remove(c){obj.classes.delete(c)},toggle(c,force){if(force===undefined)force=!obj.classes.has(c);force?obj.classes.add(c):obj.classes.delete(c)}},
 addEventListener(ev,fn){(obj.handlers[ev]??=[]).push(fn)}, fire(ev){for(const f of obj.handlers[ev]||[]) f.call(obj,{target:obj})}, select(){},scrollIntoView(){},appendChild(){},remove(){},click(){obj.fire('click')},innerHTML:''};return obj}
 for(const m of html.matchAll(/<([a-z0-9]+)\s+([^>]*\bid="([^"]+)"[^>]*)>/gi)){
   const [,tag,attrs,id]=m;
   const val=attrs.match(/\bvalue="([^"]*)"/)?.[1]||'';
   const el=node(id,val,attrs.match(/\bclass="([^"]*)"/)?.[1]||'');
   el.inputMode=attrs.match(/inputmode="([^"]*)"/)?.[1]||''; el.saved=attrs.includes('data-save'); ids[id]=el; all.push(el);
   if(tag==='input'&&attrs.includes('type="radio"')){el.name=attrs.match(/name="([^"]+)"/)[1];radio[el.name]??={};radio[el.name][val]=el;el.checked=attrs.includes(' checked')}
   if(tag==='select'){
      const inner=html.slice(m.index+m[0].length,html.indexOf('</select>',m.index));
      const opts=[...inner.matchAll(/<option value="([^"]*)"/g)].map(o=>node('',o[1]));
      if(opts.length)el.value=opts[0].value;
      options[id]=opts; el.options=opts;
   }
 }
 const tbody=ids['cost-rows'];
 Object.defineProperty(tbody,'innerHTML',{get(){return ''},set(){trlist.length=0}});
 tbody.appendChild=tr=>trlist.push(tr);
 function makeTr(){let tr=node(), parts={}; for(const selector of ['.r-cat','.r-amt','.r-label','.hint','.icon-btn'])parts[selector]=node();
 Object.defineProperty(tr,'innerHTML',{set(v){parts['.r-cat'].value=v.match(/<option value="([^"]+)" selected>/)?.[1]||v.match(/<option value="([^"]+)"/)?.[1]||'andere'}, get(){return ''}});
 tr.parts=parts;tr.remove=()=>{trlist.splice(trlist.indexOf(tr),1)};
 tr.querySelector=s=>parts[s]||null;return tr}
 function qs(sel){
   if(sel.startsWith('#')){let m=sel.match(/^#([^ ]+) option\[value="([^"]+)"\]$/);if(m)return options[m[1]]?.find(o=>o.value===m[2])||null;return ids[sel.slice(1)]||null}
   const r=sel.match(/^input\[name="([^"]+)"\](?::checked|\[value="([^"]+)"\])$/);if(r)return r[2]?radio[r[1]]?.[r[2]]:Object.values(radio[r[1]]||{}).find(e=>e.checked);
   return null;
 }
 function qsa(sel){
 if(sel==='[data-save]')return all.filter(e=>e.saved);
 if(sel==='.q input[type=radio]:checked'||sel==='.q input:checked')return Object.values(radio).flatMap(r=>Object.values(r)).filter(e=>e.checked);
 if(sel==='.q input')return Object.values(radio).flatMap(r=>Object.values(r));
 return [];
 }
 tbody.querySelectorAll=s=>s==='tr'?trlist:[];
 tbody.querySelector=s=>s==='tr:last-child .r-amt'?trlist.at(-1)?.parts['.r-amt']:null;
 for(const r of Object.values(radio))for(const e of Object.values(r))Object.defineProperty(e,'checked',{get(){return this._checked||false},set(v){if(v)for(const peer of Object.values(r))peer._checked=false;this._checked=v}});
 // Restore browser default for each radio group, after redefining accessors.
 for(const r of Object.values(radio))if(r.unklar)r.unklar.checked=true;
 const doc={querySelector:qs,querySelectorAll:qsa,getElementById:id=>ids[id],createElement(tag){return tag==='tr'?makeTr():Object.assign(node(),{click(){actions.downloaded++}})},readyState:'loading',addEventListener(ev,fn){events[ev]=fn},documentElement:Object.assign(node(),{lang}),body:node(),execCommand(){return true}};
 const context={Date:FixtureDate,document:doc,window:{print(){actions.printed++}},localStorage:{getItem(){return storage},setItem(k,v){storage=v},removeItem(){storage=null}},location:{reload(){}},navigator:{clipboard:{writeText(v){actions.copied.push(v);return Promise.resolve()}}},Blob,URL:{createObjectURL(){return 'blob:test'},revokeObjectURL(){}}, confirm:()=>confirmAnswer, setTimeout:()=>{},alert:m=>{throw Error(m)},console};
 vm.createContext(context);
 vm.runInContext(messages,context); vm.runInContext(src,context); events.DOMContentLoaded();
 function set(id,val){ids[id].value=String(val);ids[id].fire('input')}
 function setRadio(name,val){radio[name][val].checked=true;radio[name][val].fire('change')}
 function fill({start='2025-01-01',end='2025-12-31',receipt='2026-12-18',paid='700',water='800',admin='',area='',key='unklar',heat='',fern='unklar'}={}){
   set('abr-beginn',start);set('abr-ende',end);set('zugang',receipt);set('vorauszahlung',paid);set('flaeche',area);
   for(const tr of trlist){tr.parts['.r-amt'].value='';}
   const row=c=>trlist.find(tr=>tr.parts['.r-cat'].value===c);
   if(water){row('wasser').parts['.r-amt'].value=water;row('wasser').parts['.r-amt'].fire('input')}
   if(admin){ids['add-row-cat'].value='verwaltung';ids['add-row-cat'].fire('change');row('verwaltung').parts['.r-amt'].value=admin;row('verwaltung').parts['.r-amt'].fire('input')}
   if(heat){row('heizung').parts['.r-amt'].value=heat;row('heizung').parts['.r-amt'].fire('input')}
   setRadio('q-schluessel',key);setRadio('q-fern',fern);
   ids.run.click();
   return result();
 }
 function result(){return {findings:ids.findings.innerHTML,letter:ids.brief.value,payment:ids['l-zahlung'].value,visible:!ids.ergebnis.classList.contains('hidden')}}
 return {ids,radio,fill,result,set,setRadio,options,stored:()=>storage,confirmAnswer:v=>confirmAnswer=v,actions};
}

const cases=[];
function pass(name,fn){try{fn();cases.push([name,'PASS'])}catch(e){cases.push([name,'FAIL',String(e.message).slice(0,200)])}}
function neutral(m){assert.equal(m.result().payment,'keine');assert.doesNotMatch(m.result().letter,/Zurückbehaltungsrecht geltend|Vorbehalt der Rückforderung|Guthaben innerhalb von 14 Tagen/)}
// Regression cases for explicit zero, unknown contract basis, and the CO2 transition.
for(const lang of ['de','en']){
 const balance=lang==='en'?'Balance due after checks':'Nachzahlung geprüft';
 const num=n=>n.toLocaleString(lang==='en'?'en-GB':'de-DE',{minimumFractionDigits:2,maximumFractionDigits:2});
 function hasBalance(m,n){assert.ok(m.result().findings.includes(balance+'</span><b>'+num(n)+'&nbsp;€'))}
 function noBalance(m){assert.doesNotMatch(m.result().findings,/<div class="total">/)}
 for(const paid of ['0','0,00','0.00','€ 0']){
  pass(lang+' explicit zero '+paid,()=>{let m=make(lang);m.fill({paid});hasBalance(m,800);assert.match(m.ids['cost-diff'].textContent,/800/);neutral(m)});
 }
 for(const paid of ['','   ','abc','0abc','12abc','-0.01']){
  pass(lang+' missing/invalid advance '+JSON.stringify(paid),()=>{let m=make(lang);m.fill({paid});noBalance(m);assert.equal(m.ids['cost-diff'].textContent,'');neutral(m)});
 }
 pass(lang+' restore zero from other locale',()=>{let m=make(lang,JSON.stringify({locale:lang==='en'?'de-DE':'en-GB',f:{vorauszahlung:lang==='en'?'0,00':'0.00'},q:{},rows:[['wasser','800','']]}));m.ids.run.click();hasBalance(m,800)});
 pass(lang+' restore invalid advance from other locale',()=>{let m=make(lang,JSON.stringify({locale:lang==='en'?'de-DE':'en-GB',f:{vorauszahlung:'invalid'},q:{},rows:[['wasser','800','']]}));m.ids.run.click();noBalance(m);assert.equal(m.ids.vorauszahlung.value,'invalid')});
 pass(lang+' clear advance after zero',()=>{let m=make(lang);m.fill({paid:'0'});hasBalance(m,800);m.set('vorauszahlung','');m.ids.run.click();noBalance(m);neutral(m)});
 const makeCosts=(answer)=>make(lang,JSON.stringify({locale:lang==='en'?'en-GB':'de-DE',f:{'abr-beginn':'2025-01-01','abr-ende':'2025-12-31','zugang':'2026-12-18','vorauszahlung':'700'},q:{'q-sonstige':answer},rows:[['wasser','800',''],['sonstige','50','']]}));
 for(const response of ['unklar','nein','ja'])pass(lang+' other costs '+response,()=>{let m=makeCosts(response);m.ids.run.click();hasBalance(m,response==='nein'?100:150);let letter=m.result().letter;if(response==='unklar'){assert.match(letter,/vertragliche Grundlage/);assert.doesNotMatch(letter,/nicht umlagefähig, da diese Kosten/)}else if(response==='nein'){assert.match(letter,/nicht umlagefähig, da diese Kosten/)}else{assert.doesNotMatch(letter,/Sonstige Betriebskosten/)}});
 for(const [start,end,expected] of [
  ['2022-07-01','2023-06-30',0],['2022-12-31','2023-12-30',0],['2023-01-01','2023-12-31',30],['','2023-12-31',0],['2023-02-31','2023-12-31',0],['2023-12-31','2023-01-01',0]
 ])pass(lang+' CO2 '+start+' to '+end,()=>{let m=make(lang,JSON.stringify({locale:lang==='en'?'en-GB':'de-DE',f:{'abr-beginn':start,'abr-ende':end,'vorauszahlung':'800','heizart':'gas'},q:{'q-co2':'nein'},rows:[['heizung','1000','']]}));m.ids.run.click();hasBalance(m,200-expected);if(expected)assert.match(m.result().letter,/§ 7 Abs. 4 CO2KostAufG/);else assert.doesNotMatch(m.result().letter,/§ 7 Abs. 4 CO2KostAufG/)});
 for(const [heat,answer,expected] of [['oel','nein',30],['gas','ja',0],['gas','unklar',0],['fern','nein',0],['wp','nein',0]])pass(lang+' CO2 applicability '+heat+' '+answer,()=>{let m=make(lang,JSON.stringify({locale:lang==='en'?'en-GB':'de-DE',f:{'abr-beginn':'2023-01-01','abr-ende':'2023-12-31','vorauszahlung':'800','heizart':heat},q:{'q-co2':answer},rows:[['heizung','1000','']]}));m.ids.run.click();hasBalance(m,200-expected);if(expected)assert.match(m.result().letter,/§ 7 Abs. 4 CO2KostAufG/);else assert.doesNotMatch(m.result().letter,/§ 7 Abs. 4 CO2KostAufG/)});

}
for(const lang of ['de','en']){
 const fixture=(choice,paid='800')=>JSON.stringify({locale:lang==='en'?'en-GB':'de-DE',f:{'abr-beginn':'2025-01-01','abr-ende':'2025-12-31','zugang':'2026-12-31','vorauszahlung':paid,'l-name':'Test Person','l-zahlung':choice},q:{},rows:[['wasser','800','']]});
 const enabled=m=>m.options['l-zahlung'].filter(o=>!o.disabled).map(o=>o.value);
 for(const pay of ['zurueck','vorbehalt','guthaben']) pass(lang+' legacy '+pay,()=>{let m=make(lang,fixture(pay));assert.equal(m.ids['l-zahlung'].value,'keine');m.ids.run.click();neutral(m);assert.deepEqual(enabled(m),['keine']);assert.match(m.result().letter,/Test Person/);m.set('l-zahlung',pay);neutral(m);assert.ok(!('l-zahlung' in JSON.parse(m.stored()).f))});
 pass(lang+' positive balance: explicit selection and reset after calculation',()=>{let m=make(lang);m.fill({paid:'700'});neutral(m);assert.deepEqual(enabled(m),['keine','zurueck','vorbehalt']);m.set('l-zahlung','zurueck');assert.match(m.result().letter,/Zurückbehaltungsrecht geltend/);assert.ok(!('l-zahlung' in JSON.parse(m.stored()).f));m.set('l-name','Test Person');assert.match(m.result().letter,/Zurückbehaltungsrecht geltend/);m.set('l-zahlung','vorbehalt');assert.match(m.result().letter,/Vorbehalt der Rückforderung/);m.set('l-zahlung','guthaben');neutral(m);m.set('l-zahlung','zurueck');m.ids.run.click();neutral(m)});
 pass(lang+' credit: only credit text allowed',()=>{let m=make(lang);m.fill({paid:'900'});neutral(m);assert.deepEqual(enabled(m),['keine','guthaben']);m.set('l-zahlung','guthaben');assert.match(m.result().letter,/Guthaben innerhalb von 14 Tagen/);m.set('l-zahlung','zurueck');neutral(m)});
 pass(lang+' missing advance: all non-neutral choices disabled',()=>{let m=make(lang);m.fill({paid:''});neutral(m);assert.deepEqual(enabled(m),['keine']);m.set('l-zahlung','zurueck');neutral(m)});
 pass(lang+' credit after deduction: payment selection still intentional',()=>{let m=make(lang);m.fill({paid:'700',water:'650',admin:'150'});neutral(m);assert.deepEqual(enabled(m),['keine','zurueck','vorbehalt','guthaben']);m.set('l-zahlung','guthaben');assert.match(m.result().letter,/Guthaben innerhalb von 14 Tagen/)});
 pass(lang+' year-end mixed-cost regression',()=>{for(const receipt of ['2026-12-31','2027-01-02']){let m=make(lang),out=m.fill({paid:'700',water:'750',admin:'50',receipt});const amount=lang==='en'?'50.00':'50,00',label=lang==='en'?'Balance due after checks':'Nachzahlung geprüft';assert.ok(out.findings.includes(label+'</span><b>'+amount+'&nbsp;€'));assert.ok(out.findings.includes('<b>−'+amount+'</b>'));neutral(m)}});
}
// The demo's receipt must follow the selected billing year, even in early January.
for(const lang of ['de','en']) for(const button of ['example-hero','example']){
 for(const [now,year,receipt] of [
   ['2026-12-28',2025,'2026-12-07'], ['2026-12-31',2025,'2026-12-10'],
   ['2027-01-01',2026,'2027-01-01'], ['2027-01-15',2026,'2027-01-01'],
   ['2027-01-21',2026,'2027-01-01'], ['2027-01-22',2026,'2027-01-01'],
   ['2027-01-23',2026,'2027-01-02']
 ]) pass(lang+' '+button+' '+now,()=>{
   const m=make(lang,null,now+'T12:00:00');m.ids[button].click();
   assert.equal(m.ids['abr-beginn'].value,year+'-01-01');
   assert.equal(m.ids['abr-ende'].value,year+'-12-31');
   assert.equal(m.ids.zugang.value,receipt);
   assert.ok(m.ids.zugang.value>m.ids['abr-ende'].value && m.ids.zugang.value<=now);
   assert.equal(m.ids['cost-sum'].textContent.replace(/\s/g,''),lang==='en'?'€2,901.70':'2.901,70€');
   m.ids.run.click();
   const amount=lang==='en'?'631.89':'631,89';
   assert.ok(m.result().findings.includes(amount+'&nbsp;€'));
   neutral(m);
 });
}
console.log(cases.map(c=>c.join(' | ')).join('\n'));console.log(cases.filter(c=>c[1]==='PASS').length+'/'+cases.length+' passed');if(cases.some(c=>c[1]==='FAIL'))process.exitCode=1;

