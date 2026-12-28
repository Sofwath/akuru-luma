#!/usr/bin/env python3
"""Verify compiled font selection, boundaries, preservation and proof cues."""
from pathlib import Path
import argparse,json,random,time,gzip
from collections import Counter
from functools import lru_cache
import uharfbuzz as hb
from fontTools.ttLib import TTFont


def run(font_path,rules_path,corpus_path,output):
    begun=time.perf_counter();data=json.loads(rules_path.read_text())
    corpus=json.loads(gzip.decompress(corpus_path.read_bytes())) if corpus_path.suffix=='.gz' else json.loads(corpus_path.read_text().split('=',1)[1].rstrip(';\n'))
    words=corpus[0][1:];blob=font_path.read_bytes();font=hb.Font(hb.Face(blob));tt=TTFont(font_path);order=tt.getGlyphOrder()
    upm=tt['head'].unitsPerEm;font.scale=(upm,upm)
    stats={};errors=[];rng=random.Random(260128)
    def shape(s,mode=0,calt=True,proof=False):
        b=hb.Buffer();b.add_str(s);b.direction='rtl';b.script='Thaa';b.language='dv'
        hb.shape(font,b,{'ss01':mode==1,'ss02':mode==2,'ss03':proof,'calt':calt})
        return tuple((i.codepoint,p.x_advance,p.y_advance,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions))
    @lru_cache(maxsize=16000)
    def reference(s,calt=True):return shape(s,0,calt)
    def check(group,ok,s='',**more):
        stats.setdefault(group,Counter())['pass' if ok else 'fail']+=1
        if not ok and len(errors)<100:errors.append({'group':group,'input':s,**more})
    maps={1:dict(data['careful']),2:dict(data['explore'])}
    for mode,label in [(1,'careful'),(2,'explore')]:
        for raw,target in data[label]:
            check(label+'_all_rules_calt_on',shape(raw,mode)==reference(target),raw,target=target)
        print(label,'rules checked',flush=True)
        for raw,target in rng.sample(data[label],min(10000,len(data[label]))):
            check(label+'_rules_calt_off_sample',shape(raw,mode,False)==reference(target,False),raw,target=target)
        for word in words:
            check(label+'_all_retained_spellings_preserved',shape(word,mode)==reference(word),word)
        print(label,'typed spellings checked',flush=True)
        for raw,index in data[label+'_conflicts']:
            check(label+'_all_conflict_guards',shape(raw,mode)==reference(raw),raw)
        print(label,'conflicts checked',flush=True)
        for raw,target in rng.sample(data[label],min(5000,len(data[label]))):
            char=chr(rng.randrange(0x780,0x798))
            for mutated in [char+raw,raw+char]:
                # Adding to an unmodified neighbor may leave the other word's
                # unconditional fallback legitimate. Compare its isolated
                # baseline decisions instead of requiring zero changes.
                expected=[]
                for word in mutated.split(' '):expected.append(maps[mode].get(word,word))
                expected=' '.join(expected)
                # If this whole phrase is another learned context, it is an
                # intentional exact match and excluded from this guard check.
                if mutated in maps[mode]:continue
                check(label+'_longer_word_boundary_sample',shape(mutated,mode)==reference(expected),mutated,target=expected)
    for raw in ['ދވހ','ވނ','ދނ','ރއޖ','ތނ','މސ','މލ']:
        for mode in [1,2]:check('explicit_ambiguous_abstention',shape(raw,mode)==reference(raw),raw,mode=mode)
    for base in list(range(0x780,0x7a6))+[0x7b1]:
        for mark in range(0x7a6,0x7b1):
            raw=chr(base)+chr(mark)
            check('proof_leaves_valid_pairs',shape(raw,0,True,True)==reference(raw),raw)
    for base in [0x780,0x78b,0x790]:
        for m1 in range(0x7a6,0x7b1):
            for m2 in range(0x7a6,0x7b1):
                raw=chr(base)+chr(m1)+chr(m2);got=shape(raw,0,True,True)
                proof_names=[order[x[0]] for x in got if order[x[0]].endswith('.proof')]
                check('proof_marks_second_fili',len(proof_names)==1,raw)
    for mark in range(0x7a6,0x7b1):
        raw=chr(mark);got=shape(raw,0,True,True)
        check('proof_marks_orphan_fili',any(order[x[0]].endswith('.proof') for x in got),raw)
    for word in rng.sample(words,5000):
        got=shape(word,0,True,True)
        check('proof_leaves_retained_spellings',not any(order[x[0]].endswith('.proof') for x in got),word)
    long_text=' '.join(words[100:600])
    timings={}
    for mode in [0,1,2]:
        starts=time.perf_counter();shape(long_text,mode)
        timings[str(mode)]=round(1000*(time.perf_counter()-starts),2)
    report={'font':str(font_path),'pass':not errors,'groups':stats,
            'total_pass':sum(x['pass'] for x in stats.values()),'total_fail':sum(x['fail'] for x in stats.values()),
            'failure_examples':errors,'seconds':round(time.perf_counter()-begun,2),'shape_500_word_ms':timings,
            'scope':['Every compiled rule with calt on; 10,000 per mode additionally with calt off.',
            'All 94,916 retained fully spelled vocabulary entries in both modes.',
            'All conflict guards and sampled longer word boundaries.',
            'Proofing structurally checked for valid pairs, duplicate and orphan fili.',
            'This checks compiler behavior; it is not a new held-out linguistic accuracy evaluation.']}
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='failure_examples'},ensure_ascii=False,indent=2),flush=True)
    if errors:print(json.dumps(errors[:5],ensure_ascii=False,indent=2),flush=True)
    return not errors


if __name__=='__main__':
    d=Path(__file__).parent;p=argparse.ArgumentParser();p.add_argument('font',type=Path)
    p.add_argument('--rules',type=Path,default=d.parent/'source/data/smart-rules.json')
    p.add_argument('--corpus',type=Path,default=d.parent/'source/editor/model.json.gz')
    p.add_argument('--output',type=Path,default=d/'smart-validation.json')
    a=p.parse_args();raise SystemExit(0 if run(a.font,a.rules,a.corpus,a.output) else 1)
