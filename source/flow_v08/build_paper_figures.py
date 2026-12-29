#!/usr/bin/env python3
"""Build analytical plates from source pixels; no reconstructed lettering."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'research/0.8/figures'
WORK=ROOT/'build/manuscript-study'
BG='#f5f2e9'; INK='#203b35'; MUTED='#596761'
FONT='/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf'
BOLD='/usr/share/fonts/truetype/open-sans/OpenSans-Semibold.ttf'
records=[]
def f(s,b=False): return ImageFont.truetype(BOLD if b else FONT,s)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def base(title,sub,h):
 im=Image.new('RGB',(1800,h),BG);d=ImageDraw.Draw(im)
 d.text((64,38),title,font=f(49,True),fill=INK)
 d.text((66,112),sub,font=f(27),fill=MUTED)
 return im,d
def crop_source(path,box,key,url,kind):
 src=Image.open(path).convert('RGB');box=box or (0,0,src.width,src.height)
 assert 0<=box[0]<box[2]<=src.width and 0<=box[1]<box[3]<=src.height
 records.append(dict(id=key,input_path=str(path.relative_to(ROOT)),source_url=url,input_kind=kind,input_sha256=sha(path),input_dimensions=list(src.size),crop=list(box),coordinate_convention='LTRB, exclusive right/bottom, exact input raster pixels'))
 return src.crop(box)
def paste_integer(im,crop,y,factor=1):
 c=crop.resize((crop.width*factor,crop.height*factor),Image.Resampling.NEAREST)
 assert c.width<=1680
 im.paste(c,((im.width-c.width)//2,y))
def save(im,name):
 p=OUT/name;im.save(p)
 return dict(path=str(p.relative_to(ROOT)),sha256=sha(p),dimensions=list(im.size))
def main():
 OUT.mkdir(parents=True,exist_ok=True);outputs=[]
 c=crop_source(ROOT/'research/0.6/work/research_v06/report/figures/reference-passage.png',None,'user-reference-existing-detail',None,'Existing 7x nearest-neighbour crop; original not reacquired')
 im,d=base('The selected reference: flow and visible gaps','Existing passage detail from the user-selected image; writer and writing date unknown.',720)
 paste_integer(im,c,205)
 d.text((66,580),'Eight sampled within-word base adjacencies remained detached at the recorded thresholds.',font=f(29,True),fill=INK)
 d.text((66,636),'Prior project mapping; not a new independent transcription. Source imagery, not a font proof.',font=f(26),fill=MUTED)
 outputs.append(save(im,'Reference-Passage-Evidence.png'))
 im,d=base('Historical forms require their own reading','Two bounded facsimile excerpts. Different sources and scales; no new joining rule is assigned.',1250)
 a=crop_source(WORK/'raadhavalhi-gippert-p25.jpg',(108,130,685,296),'raadhavalhi-c-first-two-lines','https://www.degruyterbrill.com/document/doi/10.1515/9783111380544-002/pdf','Web PDF screenshot p25 / printed37 Fig15; same specimen as Mohamed2004 Fig5')
 d.text((66,190),'A  Raadhavalhi C, page 2 — described as late eighteenth century',font=f(31,True),fill=INK)
 paste_integer(im,a,257,2)
 d.text((66,615),'More upright bodies and long extensions; separate marks and mixed-script material.',font=f(27),fill=MUTED)
 b=crop_source(ROOT/'research/0.8/work/wilson-christopher-1841-p2.png',(65,175,680,322),'1841-letter-first-two-lines','https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf','Locally rendered PDF p2; printed facsimile; publication1841; original date unknown')
 d.text((66,700),'B  Letter plate in the 1841 publication — original writing date unconfirmed',font=f(31,True),fill=INK)
 paste_integer(im,b,765,2)
 d.text((66,1100),'The second line includes Arabic. Its joined strokes are excluded from Thaana pair evidence.',font=f(27),fill=MUTED)
 d.text((66,1162),'Pixels enlarged 2x without smoothing. Full-page context and source records accompany the study.',font=f(25),fill=MUTED)
 outputs.append(save(im,'Historical-Forms-Comparison.png'))
 im,d=base('Archival controls: script and paper ruling','The connected script, long tail and apparent line of contact must be distinguished.',1120)
 d.text((66,194),'A  1942 constitution, PDF page 9 — Arabic at right, Thaana at left',font=f(32,True),fill=INK)
 a=crop_source(ROOT/'research/0.8/validation/majlis-crops/1942-p9-mixed-script.png',None,'majlis-1942-script-control','https://archive.majlis.gov.mv/handle/123456789/742','Documented 2x crop; majlis-observations.json M42-03')
 paste_integer(im,a,280)
 d.text((66,508),'Arabic connections do not license the same treatment for the neighbouring Thaana.',font=f(29),fill=MUTED)
 d.text((66,632),'B  1932 speech, PDF page 6 — a detached tail crosses a blue paper rule',font=f(32,True),fill=INK)
 b=crop_source(ROOT/'research/0.8/validation/majlis-crops/1932-p6-tail-endpoints.png',None,'majlis-1932-ruling-control','https://archive.majlis.gov.mv/handle/123456789/504','Documented 4x crop; majlis-observations.json M32-03')
 paste_integer(im,b,710)
 d.text((66,940),'The rule continues through and beyond the letters. It is not a drawn connecting stroke.',font=f(29),fill=MUTED)
 d.text((66,1015),'Exact crop coordinates and hashes are documented. No inferred pair names.',font=f(25),fill=MUTED)
 outputs.append(save(im,'Archival-Script-and-Ruling-Controls.png'))
 (OUT/'paper-figures-provenance.json').write_text(json.dumps(dict(date='2026-12-29',method='Crops and integer nearest-neighbour enlargement; no retouching, reconstruction, smoothing or tracing. Annotations are separate.',inputs=records,outputs=outputs),indent=2)+'\n')
 for x in outputs: print(x['path'],x['dimensions'],x['sha256'])
if __name__=='__main__': main()
