#!/usr/bin/env python3
"""Render the source-linked smart-font research paper as an A4 PDF."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT/'research/0.9/SMART-FONTS-2026.md'
OUTPUT = ROOT/'research/0.9/Akuru-Luma-Smart-Fonts-Research-2026-12-30.pdf'
INK, TEAL = colors.HexColor('#173332'), colors.HexColor('#116E6A')
BODY, MUTED = colors.HexColor('#26383A'), colors.HexColor('#657878')
PALE, RULE = colors.HexColor('#EFF5F3'), colors.HexColor('#CBD9D5')
WIDTH, HEIGHT = A4
MARGIN = 48
CONTENT_WIDTH = WIDTH-2*MARGIN

def register_fonts():
    base=Path('/usr/share/fonts/truetype/open-sans')
    for name,file in [('OpenSans','OpenSans-Regular.ttf'),('OpenSans-Bold','OpenSans-Bold.ttf'),('OpenSans-Italic','OpenSans-Italic.ttf'),('OpenSans-BoldItalic','OpenSans-BoldItalic.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(base/file)))
    pdfmetrics.registerFontFamily('OpenSans',normal='OpenSans',bold='OpenSans-Bold',italic='OpenSans-Italic',boldItalic='OpenSans-BoldItalic')
    pdfmetrics.registerFont(TTFont('ResearchMono','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))

def normalize(text):
    return text.replace('\u2013','-').replace('\u2014','-').replace('\u2011','-')

TOKEN=re.compile(r'(`[^`]+`|\*\*.+?\*\*|\[[^\]]+\]\(https?://[^\s)]+\)|https?://[^\s<>]+)')
def inline(text,link_size=None):
    out=[]
    for token in TOKEN.split(normalize(text)):
        if not token: continue
        if token.startswith('`') and token.endswith('`'):
            out.append('<font name="ResearchMono" size="8.7" color="#234D4B">'+html.escape(token[1:-1])+'</font>')
        elif token.startswith('**') and token.endswith('**'):
            out.append('<b>'+inline(token[2:-2],link_size)+'</b>')
        elif token.startswith('[') and '](' in token and token.endswith(')'):
            label,url=token[1:-1].split('](',1)
            out.append('<link href="'+html.escape(url,quote=True)+'" color="#116E6A">'+html.escape(label)+'</link>')
        elif token.startswith(('https://','http://')):
            url=token.rstrip('.,;'); suffix=token[len(url):]; label=html.escape(url)
            if link_size: label=f'<font size="{link_size}">'+label+'</font>'
            out.append('<link href="'+html.escape(url,quote=True)+'" color="#116E6A">'+label+'</link>'+html.escape(suffix))
        else:
            token=html.escape(token)
            token=re.sub(r'\[(\d+(?:\s*[-,]\s*\d+)*)\]',lambda m:'<link href="#ref-'+re.match(r'\d+',m.group(1)).group()+'" color="#116E6A">['+m.group(1)+']</link>',token)
            out.append(token)
    return ''.join(out)

def styles():
    body=ParagraphStyle('Body',fontName='OpenSans',fontSize=10.5,leading=15.1,textColor=BODY,spaceAfter=8,allowWidows=0,allowOrphans=0,splitLongWords=1)
    return {
        'body':body,
        'title':ParagraphStyle('Title',parent=body,fontName='OpenSans-Bold',fontSize=24,leading=29,textColor=INK,spaceAfter=12,keepWithNext=True),
        'subtitle':ParagraphStyle('Subtitle',parent=body,fontSize=12.5,leading=18,textColor=TEAL,spaceAfter=16,keepWithNext=True),
        'h2':ParagraphStyle('Heading2',parent=body,fontName='OpenSans-Bold',fontSize=15,leading=20,textColor=INK,spaceBefore=17,spaceAfter=9,keepWithNext=True),
        'h3':ParagraphStyle('Heading3',parent=body,fontName='OpenSans-Bold',fontSize=11.5,leading=16.5,textColor=TEAL,spaceBefore=10,spaceAfter=6,keepWithNext=True),
        'bullet':ParagraphStyle('Bullet',parent=body,leftIndent=13,firstLineIndent=0,bulletIndent=0,spaceAfter=5),
        'numbered':ParagraphStyle('Numbered',parent=body,leftIndent=19,firstLineIndent=0,bulletIndent=0,spaceAfter=5),
        'table':ParagraphStyle('Table',parent=body,fontSize=9.5,leading=13,spaceAfter=0,allowWidows=1,allowOrphans=1),
        'table_head':ParagraphStyle('TableHead',parent=body,fontName='OpenSans-Bold',fontSize=9.4,leading=13,textColor=colors.white,spaceAfter=0),
        'source':ParagraphStyle('Source',parent=body,fontSize=9.5,leading=13.4,leftIndent=19,firstLineIndent=0,bulletIndent=0,spaceAfter=7,allowWidows=1,allowOrphans=1),
        'code':ParagraphStyle('Code',parent=body,fontName='ResearchMono',fontSize=8.7,leading=13,backColor=PALE,borderColor=RULE,borderWidth=.45,borderPadding=9,spaceBefore=4,spaceAfter=12),
    }

def table_flow(lines,st):
    rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in lines]
    rows=[r for r in rows if not all(re.fullmatch(r':?-+:?',c.replace(' ','')) for c in r)]
    count=len(rows[0])
    if count==3:
        proportions=[.245,.235,.52] if rows[0][0]=='Project' else [.24,.32,.44] if rows[0][0]=='Observation' else [.30,.30,.40]
    elif count==4: proportions=[.18,.29,.265,.265]
    else: proportions=[1/count]*count
    data=[[Paragraph(inline(c,8.8),st['table_head' if i==0 else 'table']) for c in row] for i,row in enumerate(rows)]
    t=Table(data,colWidths=[CONTENT_WIDTH*p for p in proportions],repeatRows=1,hAlign='LEFT',splitByRow=1)
    vertical_padding=4.5 if rows[0][0]=='Observation' else 7
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),INK),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
        ('TOPPADDING',(0,0),(-1,-1),vertical_padding),('BOTTOMPADDING',(0,0),(-1,-1),vertical_padding),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),
        ('LINEBELOW',(0,0),(-1,0),.6,TEAL),('LINEBELOW',(0,1),(-1,-1),.35,RULE)]))
    return t

class ResearchDoc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=58,bottomMargin=48,title='Making Akuru Luma a smarter handwritten Thaana font',author='Akuru Luma research',subject='Research paper and next-build specification',pageCompression=1)
        frame=Frame(MARGIN,48,CONTENT_WIDTH,HEIGHT-106,id='body',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates(PageTemplate(id='research',frames=frame,onPage=self.decorate))
        self.headings=[]
    def decorate(self,canvas,doc):
        canvas.saveState(); canvas.setFillColor(TEAL)
        canvas.rect(MARGIN,HEIGHT-31,23,3,fill=1,stroke=0)
        canvas.setFont('OpenSans-Bold',8); canvas.drawString(MARGIN+31,HEIGHT-31,'AKURU LUMA')
        canvas.setFont('OpenSans',8); canvas.setFillColor(MUTED)
        canvas.drawRightString(WIDTH-MARGIN,HEIGHT-31,'SMART FONT RESEARCH  /  30 DECEMBER 2026')
        canvas.setStrokeColor(RULE); canvas.setLineWidth(.45); canvas.line(MARGIN,35,WIDTH-MARGIN,35)
        canvas.setFont('OpenSans',7.8); canvas.drawString(MARGIN,23,'Research and next-build specification - proposed features are not released')
        canvas.setFont('OpenSans-Bold',8.5); canvas.drawRightString(WIDTH-MARGIN,23,str(doc.page))
        canvas.restoreState()
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name in ('Heading2','Heading3'):
            title=f.getPlainText(); key='section-'+str(len(self.headings)+1)
            level=0 if f.style.name=='Heading2' else 1
            self.canv.bookmarkPage(key); self.canv.addOutlineEntry(title,key,level=level,closed=False)
            self.headings.append({'page':self.page,'title':title})

def build(source=SOURCE,output=OUTPUT):
    register_fonts(); st=styles(); source_text=source.read_text(); lines=source_text.splitlines()
    story=[]; i=0; references=False; blocks=0
    while i<len(lines):
        line=lines[i]
        if not line.strip(): i+=1; continue
        if line.startswith('# '):
            story.extend([Spacer(1,12),Paragraph(inline(line[2:]),st['title'])]); blocks+=1; i+=1; continue
        if line.startswith('## '):
            title=line[3:]
            if title=='Research paper and next-build specification': story.append(Paragraph(inline(title),st['subtitle']))
            else:
                if title=='Primary sources': story.append(PageBreak()); references=True
                elif title=='Project evidence and reproducibility': story.append(PageBreak()); references=False
                story.append(Paragraph(inline(title),st['h2']))
            blocks+=1; i+=1; continue
        if line.startswith('### '):
            story.append(Paragraph(inline(line[4:]),st['h3'])); blocks+=1; i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i+=1
            story.extend([Spacer(1,3),table_flow(rows,st),Spacer(1,10)]); blocks+=1; continue
        bullet=re.match(r'^- (.+)$',line); number=re.match(r'^(\d+)\. (.+)$',line)
        if bullet or number:
            if bullet: story.append(Paragraph(inline(bullet.group(1)),st['bullet'],bulletText='\u2022'))
            else:
                n=number.group(1); text=inline(number.group(2),9.2 if references else None)
                if references: text='<a name="ref-'+n+'"/>'+text
                story.append(Paragraph(text,st['source' if references else 'numbered'],bulletText=n+'.'))
            blocks+=1; i+=1; continue
        if line.startswith('`') and line.endswith('`'):
            story.append(Paragraph(html.escape(normalize(line[1:-1])),st['code'])); blocks+=1; i+=1; continue
        parts=[]
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#{1,3} |\||- |\d+\. )',lines[i]):
            raw=lines[i]; parts.append(inline(raw.rstrip())+('<br/>' if raw.endswith('  ') else ' ')); i+=1
        story.append(Paragraph(''.join(parts).rstrip(),st['body'])); blocks+=1
    output.parent.mkdir(parents=True,exist_ok=True); doc=ResearchDoc(output); doc.build(story)
    proof=ROOT/'build/research-v09-pdf'; proof.mkdir(parents=True,exist_ok=True)
    manifest={'source':str(source.relative_to(ROOT)),'source_sha256':hashlib.sha256(source_text.encode()).hexdigest(),'output':str(output.relative_to(ROOT)),'output_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'pages':doc.page,'flow_blocks':blocks,'headings':doc.headings,'body_font':'Open Sans','body_point_size':10.5,'page_size':'A4'}
    (proof/'render-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n'); print(json.dumps(manifest,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=SOURCE); parser.add_argument('--output',type=Path,default=OUTPUT)
    args=parser.parse_args(); build(args.source.resolve(),args.output.resolve())
