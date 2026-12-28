'use strict';
const FONT_META=__FONT_META__,DEFAULT_TEXT=__DEFAULT_JSON__;
const $=id=>document.getElementById(id),input=$('source'),preview=$('preview');
const selected=new Map(),allowed=new Set(),ignored=new Set(),history=[];
let engine=null,rows=[],timer=null,fontBlobURL=null;
const hasFeature=tag=>FONT_META.features.includes(tag);
function announce(s){$('status').textContent=s;}
function fontDraw(){
 let mode=$('mode').value;
 if((mode==='careful'&&!hasFeature('ss01'))||(mode==='explore'&&!hasFeature('ss02'))){mode='off';$('mode').value='off';}
 if(!hasFeature('ss03'))$('fontproof').checked=false;
 if(!hasFeature('ss04'))$('connected').checked=false;
 preview.textContent=input.value;preview.classList.toggle('empty',!input.value);
 preview.style.fontFeatureSettings=`"calt" ${$('natural').checked?1:0}, "ss01" ${mode==='careful'?1:0}, "ss02" ${mode==='explore'?1:0}, "ss03" ${$('fontproof').checked?1:0}, "ss04" ${$('connected').checked?1:0}`;
 preview.style.fontSize=$('size').value+'px';$('size-value').textContent=$('size').value+' px';$('char-count').textContent=Array.from(input.value).length+' Unicode characters';
 $('preview-mode').textContent={off:'Original spelling',careful:'Careful fili · visual suggestion',explore:'Explore fili · visual suggestion'}[mode];
}
function buttons(){
 const count=rows.filter(r=>selected.has(r.key)).length;$('apply').disabled=!count;$('apply').textContent=count?`Apply ${count} reviewed ${count===1?'change':'changes'}`:'Apply reviewed changes';
 $('select-fili').disabled=!rows.some(r=>r.type==='fili'&&r.recommended&&!r.conflict);$('clear-choices').disabled=!selected.size;
 const last=history[history.length-1];$('undo').disabled=!last||last.after!==input.value;
 $('allowed-count').textContent=allowed.size?`${allowed.size} allowed for this session`:'';$('clear-allowed').hidden=!allowed.size;
}
function evidenceText(r,word){
 const c=r.options.find(c=>c.word===word);if(!c)return 'Choose a reading to inspect its evidence.';const facts=[];
 if(c.distance!==undefined)facts.push(`${c.distance} ${c.distance===1?'character edit':'character edits'}`);
 facts.push(`${c.occurrences.toLocaleString()} corpus observations`);
 if(c.previousPairs||c.nextPairs)facts.push(`${(c.previousPairs+c.nextPairs).toLocaleString()} with nearby words`);
 return facts.join(' · ')+'. These are corpus counts, not a correctness probability.';
}
function renderRows(){
 const list=$('suggestion-list');list.replaceChildren();
 rows.forEach(r=>{
  const card=document.createElement('article');card.className='review-card '+r.type;
  const head=document.createElement('div');head.className='review-card-head';
  const raw=document.createElement('bdi');raw.dir='rtl';raw.lang='dv';raw.className='raw-word';raw.textContent=r.raw;
  const badge=document.createElement('span');badge.className='review-badge';badge.textContent={fili:'Missing fili',structure:'Mark structure',spelling:'Unlisted word'}[r.type];head.append(raw,badge);
  const why=document.createElement('p');why.className='review-why';why.textContent=r.reason;
  if(r.type==='spelling')why.textContent+='; it may be a name, dialect form or word the corpus does not contain.';
  if(r.type==='structure'&&r.issues.every(i=>i.type==='missing'))why.textContent+='; this may be intentional shorthand.';card.append(head,why);
  if(r.recommended){const p=document.createElement('p');p.className='proposal';p.append(document.createTextNode('Proposed reading: '));const b=document.createElement('bdi');b.lang='dv';b.dir='rtl';b.textContent=r.recommended;p.append(b);card.append(p);}
  const select=document.createElement('select');select.className='reading-choice';select.dir='rtl';select.lang='dv';select.setAttribute('aria-label','Choose a reading for '+r.raw);
  select.add(new Option('Keep original',''));for(const c of r.options)select.add(new Option(c.word,c.word));select.value=selected.get(r.key)||'';select.disabled=!r.options.length;
  const evidence=document.createElement('p');evidence.className='evidence';evidence.textContent=r.options.length?evidenceText(r,select.value):'No nearby suggestion in this word list. Edit the text yourself or keep it.';
  select.addEventListener('change',()=>{if(select.value)selected.set(r.key,select.value);else selected.delete(r.key);evidence.textContent=evidenceText(r,select.value);buttons();});card.append(select,evidence);
  const actions=document.createElement('div');actions.className='word-actions';
  const ignore=document.createElement('button');ignore.type='button';ignore.className='text-button';ignore.textContent='Ignore once';ignore.addEventListener('click',()=>{ignored.add(r.key);selected.delete(r.key);review(false);});
  const allow=document.createElement('button');allow.type='button';allow.className='text-button';allow.textContent='Allow this word for this session';allow.addEventListener('click',()=>{allowed.add(r.raw);selected.delete(r.key);review(false);announce('That spelling is allowed for this session. The font and corpus have not changed.');});
  actions.append(ignore,allow);card.append(actions);list.append(card);
 });
 const counts={fili:0,spelling:0,structure:0};rows.forEach(r=>counts[r.type]++);$('review-count').textContent=rows.length?`${rows.length} ${rows.length===1?'item':'items'} to review`:'No review items for this text';
 $('review-stats').textContent=[counts.fili?counts.fili+' fili':null,counts.spelling?counts.spelling+' unlisted':null,counts.structure?counts.structure+' mark structure':null].filter(Boolean).join(' · ');
 $('review-empty').hidden=rows.length>0;$('review-empty').textContent=$('mode').value==='off'&&!$('proof').checked?'Turn on fili assistance or spelling review to see suggestions.':'The enabled checks found no review items. This is not a guarantee that the text is correct.';
}
function review(reset=true){
 if(timer){clearTimeout(timer);timer=null;}if(reset)selected.clear();if(!engine){buttons();return;}
 rows=engine.review(input.value,{mode:$('mode').value,context:$('context').checked,proof:$('proof').checked,allowed}).filter(r=>!ignored.has(r.key));
 const active=new Set(rows.map(r=>r.key));for(const k of selected.keys())if(!active.has(k))selected.delete(k);renderRows();buttons();
}
input.addEventListener('input',()=>{ignored.clear();selected.clear();fontDraw();buttons();announce('');if(timer)clearTimeout(timer);timer=setTimeout(()=>review(),180);});
$('mode').addEventListener('change',()=>{fontDraw();review();announce('The preview changed. Your stored text is unchanged.');});
$('natural').addEventListener('change',fontDraw);$('fontproof').addEventListener('change',fontDraw);$('size').addEventListener('input',fontDraw);
$('connected').addEventListener('change',()=>{fontDraw();announce('The font’s selected experimental pair connections changed. Your stored text is unchanged.');});
$('context').addEventListener('change',()=>review());$('proof').addEventListener('change',()=>review());
$('select-fili').addEventListener('click',()=>{for(const r of rows)if(r.type==='fili'&&r.recommended&&!r.conflict)selected.set(r.key,r.recommended);renderRows();buttons();announce('Proposed fili selected for review. Press Apply to write them into your text.');});
$('clear-choices').addEventListener('click',()=>{selected.clear();renderRows();buttons();});
$('clear-allowed').addEventListener('click',()=>{allowed.clear();ignored.clear();review();announce('Session word exceptions cleared.');});
$('apply').addEventListener('click',()=>{
 if(!engine)return;const chosen=rows.filter(r=>selected.has(r.key)).map(r=>({...r,pick:selected.get(r.key)}));if(!chosen.length)return;
 try{const before=input.value,after=engine.apply(before,chosen);history.push({before,after});if(history.length>30)history.shift();input.value=after;ignored.clear();fontDraw();review();announce(`${chosen.length} reviewed ${chosen.length===1?'change applied':'changes applied'} as real Unicode text.`);}catch(error){review();announce(error.message);}
});
$('undo').addEventListener('click',()=>{const last=history[history.length-1];if(!last||last.after!==input.value)return;history.pop();input.value=last.before;ignored.clear();fontDraw();review();announce('Last apply undone. Your earlier text is restored.');});
$('copy').addEventListener('click',async()=>{try{if(!navigator.clipboard||!window.isSecureContext)throw new Error();await navigator.clipboard.writeText(input.value);announce('Copied the actual text, including only changes you typed or applied.');}catch(_){input.focus();input.select();input.setSelectionRange(0,input.value.length);announce('Your actual text is selected. Use your device’s Copy command.');}});
document.querySelectorAll('[data-example]').forEach(b=>b.addEventListener('click',()=>{
 const examples={paragraph:{text:DEFAULT_TEXT,mode:'off'},careful:{text:'ދިވެހ ފެނއި',mode:'careful'},context:{text:'ވނ އަހަރު\nވނ ޖެހޭނީ\nވނ',mode:'explore'},ambiguous:{text:'ދވހ\nހުކުރު ދވހ\nދވހ ރާއްޖެ\nހުކުރު ދވހ ރާއްޖެ',mode:'explore'},proof:{text:'ދިވެހި\nދިވެހިޓް\nަދިވެހި\nދިިވެހި',mode:'off'},alphabet:{text:'ހަ ށަ ނަ ރަ ބަ ޅަ ކަ އަ ވަ މަ ފަ ދަ ތަ ލަ ގަ ޏަ ސަ ޑަ ޒަ ޓަ ޔަ ޕަ ޖަ ޗަ\nހަ ހާ ހި ހީ ހު ހޫ ހެ ހޭ ހޮ ހޯ ހް',mode:'off'}};
 const key=b.dataset.example,ex=examples[key];if(key==='paragraph'){$('connected').checked=false;$('natural').checked=true;}input.value=ex.text;$('mode').value=ex.mode;$('proof').checked=key!=='alphabet';$('fontproof').checked=key==='proof'&&hasFeature('ss03');history.length=0;ignored.clear();fontDraw();review();
 announce(key==='paragraph'?'Reference style loaded: contextual handwriting and optical spacing, with experimental connections off.':key==='proof'?'Examples include an unlisted form, an orphan fili and a repeated fili. Choose any replacement explicitly.':'Example loaded. Suggested readings remain visual until you apply a reviewed choice.');
}));
async function inflateBase64(encoded){
 if(typeof DecompressionStream==='undefined')throw new Error('This browser cannot unpack the embedded language data. Use a recent browser. Font rendering still works.');
 const data=Uint8Array.from(atob(encoded.trim()),c=>c.charCodeAt(0));return new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
$('download-font').addEventListener('click',async()=>{
 try{if(!fontBlobURL){const bytes=await inflateBase64($('font-ttf-gzip').textContent);fontBlobURL=URL.createObjectURL(new Blob([bytes],{type:'font/ttf'}));}const a=document.createElement('a');a.href=fontBlobURL;a.download='FiliManuscript-Regular.ttf';a.click();announce('The TTF download is ready.');}catch(error){announce(error.message);}
});
input.value=DEFAULT_TEXT;for(const [id,tag] of [['careful-option','ss01'],['explore-option','ss02']])$(id).disabled=!hasFeature(tag);
$('fontproof').disabled=!hasFeature('ss03');$('connected').disabled=!hasFeature('ss04');fontDraw();buttons();
if(document.fonts)document.fonts.ready.then(()=>{$('font-status').textContent=document.fonts.check('32px "Fili Manuscript"')?'Font ready · works offline':'Font loading issue';});
setTimeout(async()=>{try{const bytes=await inflateBase64($('language-data').textContent);engine=createFiliEngine(JSON.parse(new TextDecoder().decode(bytes)));$('model-status').textContent=`${engine.stats.spellings.toLocaleString()} spellings · ${engine.stats.pairs.toLocaleString()} word pairs · offline`;$('model-status').classList.add('ready');review();}catch(error){$('model-status').textContent=error.message;$('model-status').classList.add('error');announce('The font remains usable. Spelling and context review could not load.');}},0);
