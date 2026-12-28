#!/usr/bin/env python3
"""Render the approved research Markdown with hash-verified build facts.

Usage: build_report.py --font FONT.ttf --facts build-results.json --out REPORT.pdf
Portable: keep this script, template, facts and figures/ together. Font input is read only.
"""
from __future__ import annotations
import argparse, hashlib, html, io, json, re, shutil
from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import BaseDocTemplate, Flowable, Frame, Image, KeepInFrame, PageBreak, PageTemplate, Paragraph, Table, TableStyle

HERE=Path(__file__).resolve().parent
TEMPLATE=HERE/'research-report-template.md'
EDITABLE=HERE/'Akuru-Luma-Handwriting-Research.md'
PROOF=HERE.parent/'handwriting_proof_v05'
FONT_DIR=Path('/usr/share/fonts/truetype/open-sans')
PAPER=colors.HexColor('#F8F4EC'); INK=colors.HexColor('#30271E')
MUTED=colors.HexColor('#796D5C'); RULE=colors.HexColor('#D9CDBB')
PAGE_W,PAGE_H=A4; LEFT=RIGHT=49; TOP=58; BOTTOM=47
WIDTH=PAGE_W-LEFT-RIGHT; HEIGHT=PAGE_H-TOP-BOTTOM
PAGE_MARKER=re.compile(r'^\s*<!--\s*PAGE\s*-->\s*$',re.M)
IMAGE_RE=re.compile(r'^!\[([^\]]*)\]\(([^)]+)\)\s*$')
INLINE_RE=re.compile(r'(`[^`]+`|\*\*.+?\*\*|\[[^\]]+\]\([^)]+\)|(?<!\*)\*[^*]+\*(?!\*))')


def integer(v,label):
    if isinstance(v,bool) or not isinstance(v,int) or v<0:
        raise ValueError(f'{label} must be a nonnegative integer')
    return v


def verified_facts(font,path):
    facts=json.loads(path.read_text(encoding='utf-8')); expected=facts.get('font_sha256','')
    if not isinstance(expected,str) or not re.fullmatch(r'[0-9a-fA-F]{64}',expected):
        raise ValueError('font_sha256 must be a 64-character SHA-256')
    actual=hashlib.sha256(font.read_bytes()).hexdigest()
    if actual!=expected.lower(): raise ValueError(f'Font hash mismatch: facts={expected}, actual={actual}')
    for key in ('left_contexts','right_contexts'): integer(facts.get(key),key)
    gates=facts.get('gates')
    if not isinstance(gates,list) or not gates: raise ValueError('gates must be a nonempty array')
    for i,g in enumerate(gates):
        if not isinstance(g,dict) or not isinstance(g.get('label'),str) or not g['label'].strip() or '\n' in g['label']:
            raise ValueError(f'gates[{i}] requires a one-line label')
        integer(g.get('passed'),f'gates[{i}].passed')
        if integer(g.get('failed'),f'gates[{i}].failed'):
            raise ValueError(f'Refusing to render failed gate: {g["label"]}')
    return facts


def prepare_markdown(facts):
    text=TEMPLATE.read_text(encoding='utf-8')
    validation=['| Validation gate | Passed | Failed |','| --- | --- | --- |']
    for g in facts['gates']:
        label=g['label'].replace('|',r'\|')
        validation.append(f'| {label} | {g["passed"]:,} | {g["failed"]:,} |')
    replacements={
        '{{FONT_SHA}}':facts['font_sha256'],
        '{{OUTER_CONTEXTS}}':f'{facts["left_contexts"]+facts["right_contexts"]:,}',
        '{{LEFT_CONTEXTS}}':f'{facts["left_contexts"]:,}',
        '{{RIGHT_CONTEXTS}}':f'{facts["right_contexts"]:,}',
        '{{VALIDATION_TABLE}}':'\n'.join(validation),
    }
    for key,value in replacements.items():
        if key not in text: raise ValueError(f'Template missing {key}')
        text=text.replace(key,value)
    if re.search(r'\{\{[^}]+\}\}',text): raise ValueError('Unresolved template placeholder')
    figures=HERE/'figures'; figures.mkdir(parents=True,exist_ok=True)
    for name in ('reference-passage-photo.png','reference-passage-typed.png'):
        destination=figures/name
        if not destination.is_file():
            source=PROOF/name
            if not source.is_file(): raise FileNotFoundError(f'Required figure missing: {destination}; fallback: {source}')
            metadata_path=PROOF/'proof-metadata.json'
            if metadata_path.exists():
                metadata=json.loads(metadata_path.read_text(encoding='utf-8'))
                if metadata.get('font_sha256','').lower()!=facts['font_sha256'].lower():
                    raise ValueError('Proof images have a different font hash')
            shutil.copy2(source,destination)
        with PILImage.open(destination) as im: im.verify()
        old=f'../handwriting_proof_v05/{name}'
        if text.count(old)!=1: raise ValueError(f'Expected exactly one template image path for {name}')
        text=text.replace(old,f'figures/{name}')
    EDITABLE.write_text(text,encoding='utf-8')
    return text


def register_fonts():
    for name,file in [('OpenSans','OpenSans-Regular.ttf'),('OpenSans-Semibold','OpenSans-Semibold.ttf'),('OpenSans-Italic','OpenSans-Italic.ttf'),('OpenSans-SemiboldItalic','OpenSans-SemiboldItalic.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/file)))
    pdfmetrics.registerFontFamily('OpenSans',normal='OpenSans',bold='OpenSans-Semibold',italic='OpenSans-Italic',boldItalic='OpenSans-SemiboldItalic')


def inline(text,code_size=9.0):
    out=[]; cursor=0
    for m in INLINE_RE.finditer(text):
        out.append(html.escape(text[cursor:m.start()])); t=m.group()
        if t.startswith('`'): out.append(f'<font name="OpenSans" size="{code_size}">{html.escape(t[1:-1])}</font>')
        elif t.startswith('**'): out.append(f'<b>{inline(t[2:-2],code_size)}</b>')
        elif t.startswith('['):
            label,target=re.match(r'\[([^\]]+)\]\(([^)]+)\)',t).groups()
            out.append(f'<link href="{html.escape(target,quote=True)}" color="#6F6046">{inline(label,code_size)}</link>')
        else: out.append(f'<i>{inline(t[1:-1],code_size)}</i>')
        cursor=m.end()
    out.append(html.escape(text[cursor:]))
    return ''.join(out).replace('\u000b','<br/>')


def styles():
    base=ParagraphStyle('Body',fontName='OpenSans',fontSize=10.1,leading=14.7,textColor=INK,spaceAfter=8,allowWidows=0,allowOrphans=0,splitLongWords=True)
    def make(name,**kwargs): return ParagraphStyle(name,parent=base,**kwargs)
    return {'body':base,
        'title':make('Title',fontName='OpenSans-Semibold',fontSize=30,leading=35,spaceAfter=7),
        'h1':make('H1',fontName='OpenSans-Semibold',fontSize=21.5,leading=27,spaceAfter=13),
        'h2':make('H2',fontName='OpenSans-Semibold',fontSize=15.6,leading=20,spaceAfter=13),
        'h3':make('H3',fontName='OpenSans-Semibold',fontSize=11.5,leading=15.6,spaceBefore=7,spaceAfter=6),
        'bullet':make('Bullet',leftIndent=13,bulletIndent=1,firstLineIndent=0,spaceAfter=4),
        'caption':make('Caption',fontName='OpenSans-Italic',fontSize=8.4,leading=11.3,textColor=MUTED,spaceBefore=4,spaceAfter=9),
        'cell':make('Cell',fontSize=9.0,leading=12.2,spaceAfter=0),
        'cellhead':make('CellHead',fontName='OpenSans-Semibold',fontSize=9.0,leading=12.2,spaceAfter=0),
        'number':make('Number',fontSize=9.0,leading=12.2,alignment=TA_RIGHT,spaceAfter=0)}


def split_row(line): return [v.strip().replace(r'\|','|') for v in re.split(r'(?<!\\)\|',line.strip().strip('|'))]


def weights(headers):
    if len(headers)==2: return [.085,.915] if headers[0]=='ID' else [.405,.595]
    if headers[0]=='Validation gate': return [.64,.18,.18]
    if headers[0]=='Letter': return [.16,.14,.70]
    if headers[0]=='Feature': return [.16,.63,.21]
    if len(headers)==4: return [.25,.29,.30,.16]
    if len(headers)==3: return [.35,.29,.36]
    return [1/len(headers)]*len(headers)


def make_table(lines,sty):
    rows=[split_row(line) for line in lines]
    rows=[r for r in rows if not all(re.fullmatch(r':?-{3,}:?',c.replace(' ','')) for c in r)]
    if any(len(r)!=len(rows[0]) for r in rows): raise ValueError('Inconsistent Markdown table columns')
    numeric=rows[0][0]=='Validation gate'
    cells=[[Paragraph(inline(v,8.6),sty['cellhead' if ri==0 else ('number' if numeric and ci>0 else 'cell')]) for ci,v in enumerate(row)] for ri,row in enumerate(rows)]
    table=Table(cells,colWidths=[WIDTH*v for v in weights(rows[0])],hAlign='LEFT',repeatRows=1,splitByRow=1,spaceBefore=3,spaceAfter=10)
    table.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E8DFD1')),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#FCF9F3'),colors.HexColor('#F0EAE0')]),
        ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
        ('TOPPADDING',(0,0),(-1,-1),5.5),('BOTTOMPADDING',(0,0),(-1,-1),5.5),
        ('LINEBELOW',(0,0),(-1,0),.65,RULE),('LINEBELOW',(0,-1),(-1,-1),.45,RULE)]))
    return table


def section_flowables(section,index,sty):
    lines=section.strip().splitlines(); result=[]; title=''; i=0
    while i<len(lines):
        line=lines[i]; s=line.strip()
        if not s: i+=1; continue
        head=re.match(r'^(#{1,3})\s+(.+)$',s)
        if head:
            level=len(head[1]); content=head[2]; key='title' if index==0 and level==1 else f'h{level}'
            result.append(Paragraph(inline(content),sty[key])); title=title or content; i+=1; continue
        picture=IMAGE_RE.match(s)
        if picture:
            caption,relative=picture.groups(); path=(HERE/relative).resolve()
            with PILImage.open(path) as im: w,h=im.size
            draw_width=WIDTH-10
            result.extend([Image(str(path),width=draw_width,height=draw_width*h/w,hAlign='CENTER'),Paragraph(inline(caption),sty['caption'])])
            i+=1; continue
        if s.startswith('|'):
            group=[]
            while i<len(lines) and lines[i].strip().startswith('|'): group.append(lines[i]); i+=1
            result.append(make_table(group,sty)); continue
        if s.startswith('- '): result.append(Paragraph(inline(s[2:]),sty['bullet'],bulletText='\u2022')); i+=1; continue
        para=[]
        while i<len(lines) and lines[i].strip():
            current=lines[i]
            if para and (re.match(r'^#{1,3}\s',current) or current.startswith(('|','- ','!['))): break
            para.append(current.rstrip()+('\u000b' if current.endswith('  ') else ' ')); i+=1
        result.append(Paragraph(inline(''.join(para).strip()),sty['body']))
    return result,title


class OutlineAnchor(Flowable):
    def __init__(self,key,title):
        super().__init__(); self.key=key; self.title=title; self.width=self.height=0
    def draw(self):
        self.canv.bookmarkPage(self.key); self.canv.addOutlineEntry(self.title,self.key,level=0,closed=False)


def furniture(canvas,doc,total):
    canvas.saveState(); canvas.setFillColor(PAPER); canvas.rect(0,0,PAGE_W,PAGE_H,stroke=0,fill=1)
    canvas.setFillColor(MUTED); canvas.setFont('OpenSans-Semibold',7.4)
    canvas.drawString(LEFT,PAGE_H-28,'AKURU LUMA  /  HANDWRITING RESEARCH')
    canvas.setFont('OpenSans',7.4); canvas.drawRightString(PAGE_W-RIGHT,PAGE_H-28,'VERSION 0.5')
    canvas.setStrokeColor(RULE); canvas.setLineWidth(.55)
    canvas.line(LEFT,PAGE_H-38,PAGE_W-RIGHT,PAGE_H-38); canvas.line(LEFT,34,PAGE_W-RIGHT,34)
    canvas.setFont('OpenSans',7.2); canvas.drawString(LEFT,21,'Research and implementation  /  28 December 2026')
    canvas.drawRightString(PAGE_W-RIGHT,21,f'{doc.page:02d}  /  {total:02d}'); canvas.restoreState()


def render(markdown,out,facts):
    register_fonts(); sty=styles(); sections=[s for s in PAGE_MARKER.split(markdown) if s.strip()]
    planned=len(sections); measuring=Canvas(io.BytesIO(),pagesize=A4); story=[]; layout=[]
    for i,section in enumerate(sections):
        children,title=section_flowables(section,i,sty)
        page=KeepInFrame(WIDTH,HEIGHT-1,children,mode='shrink',hAlign='LEFT',vAlign='TOP')
        page.wrapOn(measuring,WIDTH,HEIGHT-1); scale=1/getattr(page,'_scale',1)
        if scale<.90: raise ValueError(f'Page {i+1} requires excessive scaling ({scale:.3f}); change layout, not prose')
        layout.append({'page':i+1,'title':title,'scale':round(scale,5),'content_height_pt':round(page.height,2)})
        story.extend([OutlineAnchor(f'section-{i+1}',title),page])
        if i+1<planned: story.append(PageBreak())
    measuring.save(); out.parent.mkdir(parents=True,exist_ok=True)
    temporary=out.with_name(out.stem+'.building.pdf')
    doc=BaseDocTemplate(str(temporary),pagesize=A4,leftMargin=LEFT,rightMargin=RIGHT,topMargin=TOP,bottomMargin=BOTTOM,pageCompression=1,
        title='Akuru Luma - Handwriting, connections and the original reference',author='Akuru Luma project',subject='Research and implementation report, version 0.5')
    frame=Frame(LEFT,BOTTOM,WIDTH,HEIGHT,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id='Report',frames=[frame],onPage=lambda c,d:furniture(c,d,planned))]); doc.build(story)
    from pypdf import PdfReader
    reader=PdfReader(temporary)
    if len(reader.pages)!=planned: raise ValueError(f'Pagination overflow: expected {planned}, produced {len(reader.pages)}')
    text='\n'.join(page.extract_text() or '' for page in reader.pages)
    if '{{' in text or facts['font_sha256'] not in text.replace('\n',''): raise ValueError('PDF has unresolved facts or lost the verified hash')
    links=sum(len(p.get('/Annots',[])) for p in reader.pages)
    temporary.replace(out)
    result={'pdf':str(out.resolve()),'editable_markdown':str(EDITABLE),'font_sha256':facts['font_sha256'],'pages':planned,'manual_page_boundaries':planned-1,
        'page_layout':layout,'link_annotations':links,'prose_source':str(TEMPLATE),'fact_source':'Provided --facts JSON only',
        'figures':['figures/reference-passage-photo.png','figures/reference-passage-typed.png']}
    (HERE/'report-build.json').write_text(json.dumps(result,indent=2),encoding='utf-8'); return result


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--font',type=Path,required=True); p.add_argument('--facts',type=Path,required=True); p.add_argument('--out',type=Path,required=True); a=p.parse_args()
    if a.out.suffix.lower()!='.pdf': p.error('--out must be a PDF filename')
    facts=verified_facts(a.font,a.facts); markdown=prepare_markdown(facts)
    print(json.dumps(render(markdown,a.out,facts),indent=2))

if __name__=='__main__': main()
