const fs=require('fs'),path=require('path'),zlib=require('zlib'),assert=require('assert/strict'),{performance}=require('perf_hooks');
const {createFiliEngine}=require('./engine-v2');
const start=performance.now(),model=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(__dirname,'model.json.gz'))));
const engine=createFiliEngine(model),loadMs=performance.now()-start;let checks=0;
function eq(a,b,label){checks++;assert.deepEqual(a,b,label)}
function ok(a,label){checks++;assert.ok(a,label)}
for(const w of model[0].slice(1))eq(engine.review(w,{mode:'off',proof:true}).length,0,'known word '+w);
let sampled=0;
for(let i=1;i<model[0].length;i+=47){
 const word=model[0][i],j=word.search(/[\u07A6-\u07B0]/u),raw=word.slice(0,j)+word.slice(j+1);
 const options=engine.candidates(raw);
 if(engine.has(raw)){eq(options.length,0,'existing valid spelling protected');continue;}
 ok(options.includes(word),'original is a compatible candidate');
 for(const target of options)ok(engine.preservesTypedMarks(raw,target),'typed marks preserved');sampled++;
}
function recommend(s,mode='explore',context=true){return engine.apply(s,engine.review(s,{mode,context}).map(r=>({...r,pick:r.recommended})));}
eq(recommend('ވނ އަހަރު'),'ވަނަ އަހަރު','first learned context');
eq(recommend('ވނ ޖެހޭނީ'),'ވާން ޖެހޭނީ','second learned context');
eq(recommend('ވނ ޖެހޭނީ','explore',false),'ވނ ޖެހޭނީ','context disabled');
eq(recommend('ދވހ'),'ދވހ','ambiguous isolated reading');
eq(recommend('ހުކުރު ދވހ ރާއްޖެ'),'ހުކުރު ދވހ ރާއްޖެ','opposing contexts abstain');
for(const sep of ['\n',', ','؟ ','. ',' 123 '])eq(recommend('ވނ'+sep+'އަހަރު'),'ވނ'+sep+'އަހަރު','context boundary');
eq(engine.structure('ފަނގި').length,0,'bare nun convention');
ok(engine.structure('ަދިވެހި').some(x=>x.type==='orphan'),'orphan fili');
ok(engine.structure('ދިިވެހި').some(x=>x.type==='duplicate'),'duplicate fili');
ok(engine.structure('ދިވހ').some(x=>x.type==='missing'),'missing fili');
const bad='ދިވެހިޓް';const review=engine.review(bad,{mode:'off',proof:true});
eq(review.length,1,'nonword review');eq(review[0].type,'spelling','unknown is unlisted');eq(review[0].recommended,'','no auto spelling recommendation');
ok(review[0].options.some(x=>x.word==='ދިވެހި'),'plausible original offered');
eq(engine.apply(bad,review),bad,'no user choice leaves original');
eq(engine.apply(bad,[{...review[0],pick:'ދިވެހި'}]),'ދިވެހި','explicit replacement');
eq(engine.review(bad,{mode:'off',proof:true,allowed:new Set([bad])}).length,0,'allow unknown/name');
for(const raw of ['ަދިވެހި','ދިިވެހި']){
 const rows=engine.review(raw,{mode:'off',proof:true});eq(rows[0].type,'structure','structural separate');eq(rows[0].recommended,'','no auto structural correction');
 ok(rows[0].options.some(x=>x.word==='ދިވެހި'),'structural suggested repair');
 eq(engine.apply(raw,[{...rows[0],pick:'ދިވެހި'}]),'ދިވެހި','explicit structural repair');
}
for(const text of ['ދިވހ','ަދިވެހި',bad,'names 😀 ދވހ'])eq(engine.review(text,{mode:'off',proof:false}).length,0,'all off');
const emoji='🐟 ދޯނ / '+bad+'!';const erows=engine.review(emoji,{mode:'careful',proof:true});
eq(engine.apply(emoji,erows.map(r=>({...r,pick:r.type==='fili'?r.recommended:''}))),'🐟 ދޯނި / '+bad+'!','Unicode offsets/selected only');
checks++;assert.throws(()=>engine.apply('ދޫނ',engine.review('ދޯނ',{mode:'careful'}).map(r=>({...r,pick:r.recommended}))),'stale edit');
let corrupted=0,targetInTopTen=0;
for(let i=1;i<model[0].length&&corrupted<100;i+=13){const word=model[0][i];if(word.length<4)continue;const raw='ޥ'+word.slice(1);if(engine.has(raw)||raw===word)continue;const options=engine.spellingCandidates(raw);corrupted++;if(options.some(x=>x.word===word))targetInTopTen++;for(const c of options){ok(engine.has(c.word),'suggested word in corpus');ok(engine.distance(raw,c.word)<=2,'bounded spelling edit');}}
const passage=Array.from({length:200},(_,i)=>i%3?'ދޯނ':bad).join(' '),t=performance.now();
engine.review(passage,{mode:'explore',proof:true});const review200Ms=performance.now()-t;
const report={passed:checks,failed:0,model:engine.stats,known_words_checked:model[0].length-1,partial_forms_sampled:sampled,synthetic_spelling_sample:{inputs:corrupted,target_in_top_ten:targetInTopTen,note:'Synthetic candidate-recall smoke test, not a linguistic spelling benchmark.'},timing_ms:{model_load:Math.round(loadMs),review_200_repeated_words:Math.round(review200Ms)},browser_ui_tested:false};
fs.writeFileSync(path.join(__dirname,'editor-test-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));
