/* Fili Manuscript editor v2. Derived aggregate data: see NOTICE.md.
   Corpus ranks are not calibrated probabilities or a spelling authority. */
function createFiliEngine(model){
  const [words,freq,start,targets,counts]=model;
  if(!Array.isArray(words)||start.length!==words.length+1||targets.length!==counts.length)throw new Error('Language tables are incomplete.');
  const ids=new Map(),groups=new Map(),spellingCache=new Map();
  const BASE=/[\u0780-\u07A5\u07B1]/u,MARK=/[\u07A6-\u07B0]/u;
  const alphabet=Array.from({length:38},(_,i)=>String.fromCharCode(0x780+i)).concat('ޱ');
  const key=s=>s.replace(/[\u07A6-\u07B0]/gu,'');
  const chunks=s=>s.match(/[\u0780-\u07A5\u07B1][\u07A6-\u07B0]?/gu)||[];
  for(let i=1;i<words.length;i++){const w=words[i],k=key(w);ids.set(w,i);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(i);}
  function choices(raw){
    if(!raw||raw.length>64)return [];
    if(ids.has(raw))return [ids.get(raw)];
    const parts=chunks(raw),group=groups.get(key(raw));if(!group||parts.join('')!==raw)return [];
    return group.filter(i=>{const c=chunks(words[i]);return c.length===parts.length&&parts.every((p,j)=>c[j].startsWith(p));});
  }
  function candidates(raw){return ids.has(raw)?[]:choices(raw).map(i=>words[i]);}
  function preservesTypedMarks(raw,target){const a=chunks(raw),b=chunks(target);return a.length>0&&a.length===b.length&&a.join('')===raw&&b.join('')===target&&a.every((p,i)=>b[i].startsWith(p));}
  function edge(a,b){let lo=start[a],hi=start[a+1];while(lo<hi){const mid=(lo+hi)>>>1;if(targets[mid]<b)lo=mid+1;else hi=mid;}return lo<start[a+1]&&targets[lo]===b?counts[lo]:0;}
  function predict(raw,previous='',next='',explore=false,context=true){
    if(ids.has(raw))return null;const possible=choices(raw);if(!possible.length)return null;
    const prev=context?choices(previous).slice(0,8):[],after=context?choices(next).slice(0,8):[];
    const rows=possible.map(i=>{let a=0,b=0;for(const x of prev)a+=edge(x,i);for(const x of after)b+=edge(i,x);return {word:words[i],occurrences:freq[i]||1,previousPairs:a,nextPairs:b};});
    const sum=rows.reduce((s,r)=>s+r.occurrences,0),A=rows.reduce((s,r)=>s+r.previousPairs,0),B=rows.reduce((s,r)=>s+r.nextPairs,0);
    for(const r of rows){const prior=r.occurrences/sum,smooth=(v,t)=>(v+6*prior)/(t+6);r.mass=smooth(r.previousPairs,A)*smooth(r.nextPairs,B)/Math.max(prior,.00001)**.85;}
    rows.sort((a,b)=>b.mass-a.mass);const best=rows[0],share=best.mass/rows.reduce((s,r)=>s+r.mass,0),one=best.word.length===raw.length+1,evidence=best.previousPairs+best.nextPairs;
    let recommended='',reason='Choose a reading',conflict=false;const threshold=one?(explore?.78:.94):.84;
    if((one||explore)&&share>=threshold&&(one||best.occurrences>=25||evidence>=8)){recommended=best.word;reason=rows.length===1?'One compatible corpus form':evidence?'Nearby-word evidence':'Common corpus reading';}
    const left=[...rows].sort((a,b)=>b.previousPairs-a.previousPairs)[0],right=[...rows].sort((a,b)=>b.nextPairs-a.nextPairs)[0];
    if(A&&B&&left.word!==right.word&&left.previousPairs>=12&&right.nextPairs>=12&&left.previousPairs/A>=.9&&right.nextPairs/B>=.9){conflict=true;recommended='';reason='Neighbors suggest different readings';}
    if(context&&raw==='ދވހ'){const a=previous==='ހުކުރު',b=next==='ރާއްޖެ';if(a&&b){recommended='';conflict=true;reason='Conflicting phrase examples';}else if(a||b){recommended=a?'ދުވަހު':'ދިވެހި';reason='Reviewed phrase example';conflict=false;}}
    return {raw,options:rows.map(r=>({word:r.word,occurrences:r.occurrences,previousPairs:r.previousPairs,nextPairs:r.nextPairs})),recommended,reason,evidence,relativeShare:share,conflict,oneMissing:one,previous,next};
  }
  function structure(raw){
    const issues=[];let missing=0,duplicates=0,orphans=0;
    for(let i=0;i<raw.length;){if(MARK.test(raw[i])){orphans++;i++;continue;}if(!BASE.test(raw[i])){i++;continue;}const base=raw[i++];let marks='';while(i<raw.length&&MARK.test(raw[i]))marks+=raw[i++];if(marks.length>1)duplicates++;if(!marks&&!(base==='ނ'&&/[ގދޑ]/u.test(raw[i]||'')))missing++;}
    if(orphans)issues.push({type:'orphan',count:orphans,label:`${orphans} fili ${orphans===1?'has':'have'} no base letter`});
    if(duplicates)issues.push({type:'duplicate',count:duplicates,label:`${duplicates} ${duplicates===1?'letter has':'letters have'} more than one fili`});
    if(missing)issues.push({type:'missing',count:missing,label:`${missing} ${missing===1?'letter is':'letters are'} unmarked`});return issues;
  }
  function distance(a,b,limit=2){
    if(Math.abs(a.length-b.length)>limit)return limit+1;let before=null,prev=Array.from({length:b.length+1},(_,i)=>i);
    for(let i=1;i<=a.length;i++){const row=[i];let low=i;for(let j=1;j<=b.length;j++){let v=Math.min(row[j-1]+1,prev[j]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,before[j-2]+1);row[j]=v;low=Math.min(low,v);}if(low>limit)return limit+1;before=prev;prev=row;}return prev[b.length];
  }
  function spellingCandidates(raw,previous='',next='',context=true){
    if(!raw||raw.length>48||ids.has(raw))return [];let pool=spellingCache.get(raw);
    if(!pool){const bare=key(raw),found=new Set(),seen=new Set();const take=k=>{if(seen.has(k))return;seen.add(k);for(const id of groups.get(k)||[])found.add(id);};take(bare);
      if(bare.length>0&&bare.length<=20){for(let i=0;i<bare.length;i++){take(bare.slice(0,i)+bare.slice(i+1));if(i+1<bare.length)take(bare.slice(0,i)+bare[i+1]+bare[i]+bare.slice(i+2));for(const c of alphabet)if(c!==bare[i])take(bare.slice(0,i)+c+bare.slice(i+1));}for(let i=0;i<=bare.length;i++)for(const c of alphabet)take(bare.slice(0,i)+c+bare.slice(i));}
      pool=[];for(const id of found){const d=distance(raw,words[id],2);if(d>0&&d<=2)pool.push({id,word:words[id],distance:d,occurrences:freq[id]||1});}pool.sort((a,b)=>a.distance-b.distance||b.occurrences-a.occurrences);if(spellingCache.size>500)spellingCache.clear();spellingCache.set(raw,pool);
    }
    const p=context?choices(previous).slice(0,8):[],n=context?choices(next).slice(0,8):[];
    return pool.map(x=>{let a=0,b=0;for(const i of p)a+=edge(i,x.id);for(const j of n)b+=edge(x.id,j);return {...x,previousPairs:a,nextPairs:b};}).sort((a,b)=>a.distance-b.distance||(b.previousPairs+b.nextPairs)-(a.previousPairs+a.nextPairs)||b.occurrences-a.occurrences).slice(0,10).map(({id,...rest})=>rest);
  }
  function review(text,options={}){
    const mode=options.mode||'careful',context=options.context!==false,proof=!!options.proof,allowed=options.allowed||new Set();
    const tokens=[...text.matchAll(/[\u0780-\u07B1]+/gu)],out=[];
    for(let i=0;i<tokens.length;i++){
      const t=tokens[i],p=tokens[i-1],q=tokens[i+1],offset=t.index,end=offset+t[0].length,raw=t[0];if(allowed.has(raw))continue;
      const previous=p&&/^[ \t]+$/u.test(text.slice(p.index+p[0].length,offset))?p[0]:'';
      const next=q&&/^[ \t]+$/u.test(text.slice(end,q.index))?q[0]:'';
      const issues=structure(raw),malformed=issues.some(x=>x.type!=='missing');
      const r=mode!=='off'&&!malformed?predict(raw,previous,next,mode==='explore',context):null;
      if(r&&(mode==='explore'||r.oneMissing||r.reason.toLowerCase().includes('phrase'))){out.push({...r,type:'fili',issues,start:offset,end,key:`${offset}:${end}:${raw}`});continue;}
      if(!proof)continue;
      if(issues.length)out.push({raw,type:'structure',issues,options:spellingCandidates(raw,previous,next,context),recommended:'',reason:issues.map(x=>x.label).join('; '),start:offset,end,key:`${offset}:${end}:${raw}`,previous,next});
      else if(!ids.has(raw))out.push({raw,type:'spelling',issues:[],options:spellingCandidates(raw,previous,next,context),recommended:'',reason:'Not in this word list — review spelling',start:offset,end,key:`${offset}:${end}:${raw}`,previous,next});
    }return out;
  }
  function apply(text,edits){
    let out=text,last=text.length;
    for(const e of [...edits].sort((a,b)=>b.start-a.start)){
      const pick=e.pick||'';if(!pick)continue;
      const valid=e.type==='fili'?candidates(e.raw).includes(pick)&&preservesTypedMarks(e.raw,pick):spellingCandidates(e.raw,e.previous,e.next,true).some(x=>x.word===pick)||spellingCandidates(e.raw,e.previous,e.next,false).some(x=>x.word===pick);
      if(e.start<0||e.end>last||text.slice(e.start,e.end)!==e.raw||!valid)throw new Error('The text changed. Review the choices again.');out=out.slice(0,e.start)+pick+out.slice(e.end);last=e.start;
    }return out;
  }
  return {candidates,predict,review,apply,preservesTypedMarks,structure,spellingCandidates,distance,has:w=>ids.has(w),stats:{spellings:words.length-1,skeletons:groups.size,pairs:targets.length}};
}
if(typeof module!=='undefined'&&module.exports)module.exports={createFiliEngine};
