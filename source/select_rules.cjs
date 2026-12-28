// Derive conservative OpenType rules from the user's recovered Fili Lab 0.3
// corpus. This is finite corpus evidence, not a calibrated probability/model.
const fs = require('fs');
const path = require('path');
require('./prior/corpus.js');
require('./prior/engine.js');
const [words, freq, start, targets, counts] = FiliModel;
const out = path.join(__dirname, 'data');fs.mkdirSync(out,{recursive:true});
const key=w=>w.replace(/[ަ-ް]/gu,'');
const ids=new Map(words.map((w,i)=>[w,i]));
const grouped=new Map();
for(let i=1;i<words.length;i++){
 const k=key(words[i]);if(!grouped.has(k))grouped.set(k,[]);grouped.get(k).push(i);
}
const careful=new Map(), partial=new Map(), bare=new Map(), ambiguous=new Map();
const limits={single_word_ranks:32000,two_missing_word_ranks:5000,
 single_share:0.985,multiple_share:0.99,bare_share:0.985,context_share:0.99,
 min_target_count:25,min_bare_count:80,min_context_pair_count:30,
 careful_context_budget:10000,explore_context_budget:16000};
function consider(raw,mode){
 const p=Fili.predict(raw,'','',!!mode);
 if(!p)return;
 if(p.options.length>1){
   for(const w of p.options){if(!ambiguous.has(w))ambiguous.set(w,new Set());ambiguous.get(w).add(raw);}
 }
 if(p.pick && p.share >= (mode?limits.multiple_share:limits.single_share) && freq[ids.get(p.pick)]>=limits.min_target_count){
   (mode?partial:careful).set(raw,p.pick);
 }
}
for(let i=1;i<=Math.min(limits.single_word_ranks,words.length-1);i++){
 const w=words[i], marks=[...w.matchAll(/[ަ-ް]/gu)].map(x=>x.index);
 for(const j of marks)consider(w.slice(0,j)+w.slice(j+1),0);
 if(i<=limits.two_missing_word_ranks && marks.length>=3){
  for(let a=0;a<marks.length;a++)for(let b=a+1;b<marks.length;b++){
   consider(w.slice(0,marks[a])+w.slice(marks[a]+1,marks[b])+w.slice(marks[b]+1),1);
  }
 }
}
console.log('one missing',careful.size,'two missing',partial.size);
for(const [raw,candidates] of grouped){
 if(raw.length<3)continue;
 const p=Fili.predict(raw,'','',true);
 if(p?.pick && p.share>=limits.bare_share && freq[ids.get(p.pick)]>=limits.min_bare_count)bare.set(raw,p.pick);
}
for(const raw of ['ދވހ','ވނ','ދނ','ރއޖ','ތނ','މސ','މލ'])bare.delete(raw);
const links=[];
for(let a=1;a<words.length;a++)for(let j=start[a];j<start[a+1];j++){
 if(counts[j]>=limits.min_context_pair_count)links.push([a,targets[j],counts[j]]);
}
links.sort((a,b)=>b[2]-a[2]);
const contexts=[new Map(),new Map()];
const contextInfo=[];
function contextRule(raw,w,near,left,n,mode){
 const map=contexts[mode];
 if(map.size>=(mode?limits.explore_context_budget:limits.careful_context_budget))return;
 const fallback=(mode?(bare.get(raw)||partial.get(raw)||careful.get(raw)):careful.get(raw));
 if(fallback===w)return;
 const p=Fili.predict(raw,left?near:'',left?'':near,!!mode);
 if(p?.pick!==w||p.share<limits.context_share||p.evidence<limits.min_context_pair_count)return;
 const src=left?near+' '+raw:raw+' '+near;
 const target=left?near+' '+w:w+' '+near;
 if(!map.has(src))contextInfo.push({raw,word:w,near,left,mode,count:n,share:p.share});
 map.set(src,target);
}
for(const [a,b,n] of links){
 for(const left of [true,false]){
  const w=words[left?b:a],near=words[left?a:b];
  if(ambiguous.has(w))for(const raw of ambiguous.get(w)){
   const removed=w.length-raw.length;
   if(removed===1)contextRule(raw,w,near,left,n,0);
   else contextRule(raw,w,near,left,n,1);
  }
  const raw=key(w);
  if(grouped.get(raw)?.length>1)contextRule(raw,w,near,left,n,1);
 }
 if(contexts[0].size>=limits.careful_context_budget && contexts[1].size>=limits.explore_context_budget)break;
}
// Preserve the user's teaching examples, with explicit conflict abstention.
for(const x of [
 {raw:'ދވހ',word:'ދުވަހު',near:'ހުކުރު',left:true},
 {raw:'ދވހ',word:'ދިވެހި',near:'ރާއްޖެ',left:false},
 {raw:'ވނ',word:'ވަނަ',near:'އަހަރު',left:false},
 {raw:'ވނ',word:'ވާން',near:'ޖެހޭނީ',left:false},
]){
 const src=x.left?x.near+' '+x.raw:x.raw+' '+x.near;
 const dst=x.left?x.near+' '+x.word:x.word+' '+x.near;
 contexts[x.raw==='ދވހ'?0:1].set(src,dst);
 contextInfo.push({...x,mode:x.raw==='ދވހ'?0:1,count:null,share:null,origin:'retained teaching example'});
}
function conflicts(mode){
 const group=new Map();
 for(const c of contextInfo){
  if(c.mode>mode)continue;
  if(!group.has(c.raw))group.set(c.raw,[new Map(),new Map()]);
  group.get(c.raw)[c.left?0:1].set(c.near,c.word);
 }
 const result=[];
 for(const [raw,[left,right]] of group){
  for(const [l,lw] of left)for(const [r,rw] of right){
   if(lw!==rw)result.push([l+' '+raw+' '+r,l.length+1]);
  }
 }
 return result;
}
const carefulRows=[...contexts[0],...careful];
const allExplore=new Map([...contexts[0],...contexts[1],...careful,...partial,...bare]);
// Keep contexts ahead of fallbacks; a context match can override the frequency rule.
const exploreRows=[...allExplore].sort((a,b)=>(b[0].includes(' ')-a[0].includes(' ')));
const corpusCount=freq.reduce((a,b)=>a+b,0);
const stats={corpus_spellings:words.length-1,corpus_pairs:targets.length,
 selection:limits,careful_rules:carefulRows.length,explore_rules:exploreRows.length,
 careful_context_rules:contexts[0].size,explore_context_rules:exploreRows.filter(x=>x[0].includes(' ')).length,
 single_missing_rules:careful.size,two_missing_rules:partial.size,bare_word_rules:bare.size,
 careful_distinct_target_spellings:new Set(carefulRows.flatMap(x=>x[1].split(' '))).size,
 explore_distinct_target_spellings:new Set(exploreRows.flatMap(x=>x[1].split(' '))).size,
 candidate_rank_corpus_count_share:freq.slice(1,limits.single_word_ranks+1).reduce((a,b)=>a+b,0)/corpusCount,
 explanation:'Rank coverage is a share of retained corpus occurrence counts, not recovery accuracy. Shares are relative corpus ranking scores, not calibrated probabilities.'};
const payload={schema:1,features:{ss01:'Careful fili',ss02:'Explore bare words',calt:'Handwriting alternates'},
 careful:carefulRows,explore:exploreRows,
 careful_conflicts:conflicts(0),explore_conflicts:conflicts(1),stats};
stats.careful_conflict_guards=payload.careful_conflicts.length;
stats.explore_conflict_guards=payload.explore_conflicts.length;
fs.writeFileSync(path.join(out,'smart-rules.json'),JSON.stringify(payload));
fs.writeFileSync(path.join(out,'smart-stats.json'),JSON.stringify(stats,null,2));
fs.writeFileSync(path.join(out,'context-evidence.json'),JSON.stringify(contextInfo));
console.log(JSON.stringify(stats,null,2));
