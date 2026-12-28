#!/usr/bin/env python3
"""Assemble the research bundle only after the final focused gate passes."""
from pathlib import Path
import hashlib,json,zipfile,shutil
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'output/akuru-luma-v06';PROTO=ROOT/'work/prototype_v06';REPORT=ROOT/'work/research_v06/report'
PREFIX='Akuru-Luma-06-Research'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
summary=json.loads((PROTO/'build-summary.json').read_text());v=json.loads((PROTO/'validation.json').read_text())
smart=json.loads((PROTO/'smart-validation.json').read_text())
font=PROTO/'FiliManuscriptResearch06-Regular.ttf'
assert v['pass'] and v['total_fail']==0,'Final gate must pass before packaging'
assert smart['pass'] and smart['total_fail']==0 and smart['font_sha256']==sha(font)
assert v['font_sha256']==summary['ttf_sha256']==sha(font),'Mismatched font'
assert json.loads((OUT/'comparison-metadata.json').read_text())['new_font_sha256']==sha(font),'Refresh proofs'
assert json.loads((REPORT/'final-facts.json').read_text())['font_sha256']==sha(font),'Refresh report'
md=(REPORT/'Akuru-Luma-06-Handwriting-Study.md').read_text()
assert '{{' not in md and 'Layout draft:' not in md
selected=[]
def add(relative):
 p=ROOT/relative
 if not p.is_file():raise FileNotFoundError(p)
 selected.append((p,relative))
for name in ['FiliManuscript-Regular.ttf','FiliManuscript-Regular.woff2','FiliManuscript-Regular.connections.json','LICENSE-Noto.txt','README.md']:add('handwriting_v05/'+name)
for name in ['connected-pairs.json','optical-kerning.json','smart-rules.json']:add('handwriting_v05/source/data/'+name)
for name in ['model.json.gz','NOTICE.md']:add('handwriting_v05/source/editor/'+name)
add('work/research_v05/calligraphy/reference-contact-observations.json')
for name in ['release_checks.py','baseline-metadata.json']:add('handwriting_v05/validation/'+name)
for p in PROTO.iterdir():
 if p.suffix in ['.ttf','.woff2','.fea','.py','.json','.md','.txt']:add(str(p.relative_to(ROOT)))
for name in ['measure_connection_candidates.py','candidate-geometric-measurements.json','engineering-audit.md','engineering-audit.json']:add('work/research_v06/engineering/'+name)
for relative in ['ductus/ductus-evidence-v06.json','ductus/ductus-independent-contact-review.json','history/history-evidence.json']:add('work/research_v06/'+relative)
for name in ['render_comparison.py','render_evidence.py','requirements-research.txt','package_prototype.py','BUNDLE-README.md']:add('work/research_v06/'+name)
for name in ['build_report.py','research-report-template.md','Akuru-Luma-06-Handwriting-Study.md','final-facts.json','report-build.json','figure-provenance.json']:add('work/research_v06/report/'+name)
for p in (REPORT/'figures').glob('*.png'):add(str(p.relative_to(ROOT)))
for name in ['Akuru-Luma-Handwriting-Evidence.png','Akuru-Luma-06-Font-Comparison.png','Akuru-Luma-06-Optional-Joins.png','Akuru-Luma-06-Comparison.html','Akuru-Luma-06-Handwriting-Study.pdf','comparison-metadata.json','handwriting-evidence.json']:add('output/akuru-luma-v06/'+name)
readme=(ROOT/'work/research_v06/BUNDLE-README.md').read_text()
manifest=[{'path':rel,'bytes':p.stat().st_size,'sha256':sha(p)} for p,rel in selected]
archive=OUT/'Akuru-Luma-06-Research-Prototype.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 z.writestr(PREFIX+'/README.md',readme)
 for p,rel in selected:z.write(p,PREFIX+'/'+rel)
 z.writestr(PREFIX+'/MANIFEST.json',json.dumps({'font_sha256':sha(font),'validation_pass':True,'files':manifest},indent=2)+'\n')
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
shutil.copyfile(font,OUT/font.name)
result={'zip':str(archive),'zip_sha256':sha(archive),'zip_bytes':archive.stat().st_size,'files':len(manifest)+2,'font_sha256':sha(font),'validation_total_pass':v['total_pass']+smart['total_pass'],'validation_total_fail':v['total_fail']+smart['total_fail']}
(OUT/'package-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
