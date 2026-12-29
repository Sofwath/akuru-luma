#!/usr/bin/env python3
"""Typeset the Markdown working paper as an illustrated, bookmarked PDF."""
from pathlib import Path
import argparse,html,hashlib,re
from PIL import Image as PILImage,ImageDraw,ImageFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,
    PageBreak,Table,TableStyle,Image,KeepTogether,CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT=Path(__file__).resolve().parents[2]
W,H=A4
MARGIN=48
WIDTH=W-2*MARGIN
GREEN=colors.HexColor('#203b35')
MUTED=colors.HexColor('#58655f')
LIGHT=colors.HexColor('#eef2ee')
RULE=colors.HexColor('#ccd5cf')

def fonts():
    for name,path in [
        ('Body','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'),
        ('Body-Bold','/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'),
        ('Body-Italic','/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'),
        ('Body-BoldItalic','/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'),
        ('Sans','/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf'),
        ('Sans-Bold','/usr/share/fonts/truetype/open-sans/OpenSans-Semibold.ttf'),
        ('Sans-Italic','/usr/share/fonts/truetype/open-sans/OpenSans-Italic.ttf'),
        ('Mono','/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf')]:
        pdfmetrics.registerFont(TTFont(name,path))
    pdfmetrics.registerFontFamily('Body',normal='Body',bold='Body-Bold',italic='Body-Italic',boldItalic='Body-BoldItalic')
    pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='Sans-Bold',italic='Sans-Italic',boldItalic='Sans-Bold')

class PaperDoc(BaseDocTemplate):
    def __init__(self,path):
        super().__init__(str(path),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,
            topMargin=57,bottomMargin=49,title='Handwritten Thaana: Evidence and Rules for Akuru Luma',
            author='Akuru Luma project — prepared for Chopey',
            subject='Manuscript evidence and specification for selective Thaana letter joining')
        self.addPageTemplates(PageTemplate(id='paper',frames=Frame(MARGIN,49,WIDTH,H-106,id='text',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),onPage=self.page))
    def page(self,c,doc):
        c.saveState()
        c.setStrokeColor(RULE);c.setLineWidth(.5)
        c.line(MARGIN,H-37,W-MARGIN,H-37)
        c.setFillColor(GREEN);c.setFont('Sans-Bold',7.7)
        c.drawString(MARGIN,H-27,'AKURU LUMA  /  HANDWRITTEN THAANA')
        c.setFont('Sans',7.5);c.setFillColor(MUTED)
        c.drawRightString(W-MARGIN,H-27,'Research paper 1.0 · 29 December 2026')
        c.line(MARGIN,34,W-MARGIN,34)
        c.drawString(MARGIN,22,'Evidence, interpretation and implementation are recorded separately.')
        c.drawRightString(W-MARGIN,22,str(doc.page))
        c.restoreState()
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and hasattr(f,'bookmark'):
            self.canv.bookmarkPage(f.bookmark)
            self.canv.addOutlineEntry(f.getPlainText(),f.bookmark,level=0,closed=False)
            if getattr(f,'toc',False):self.notify('TOCEntry',(0,f.getPlainText(),self.page,f.bookmark))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--source',type=Path,default=ROOT/'research/0.8/Handwritten-Thaana-Joining-Paper.md')
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    temp=ROOT/'build/paper-render'
    temp.mkdir(parents=True,exist_ok=True)
    fonts()
    S={}
    S['body']=ParagraphStyle('body',fontName='Body',fontSize=10.8,leading=14.6,textColor=colors.HexColor('#25312d'),spaceAfter=7,allowWidows=0,allowOrphans=0,splitLongWords=True)
    S['title']=ParagraphStyle('title',fontName='Sans-Bold',fontSize=27,leading=34,textColor=GREEN,spaceBefore=18,spaceAfter=18)
    S['h2']=ParagraphStyle('h2',fontName='Sans-Bold',fontSize=15,leading=20,textColor=GREEN,spaceBefore=17,spaceAfter=9,keepWithNext=True)
    S['h3']=ParagraphStyle('h3',parent=S['h2'],fontSize=11.5,leading=15.8,spaceBefore=12,spaceAfter=6)
    S['h4']=ParagraphStyle('h4',parent=S['h3'],fontSize=10.4,leading=14,spaceBefore=9,spaceAfter=5)
    S['caption']=ParagraphStyle('caption',fontName='Sans',fontSize=8.5,leading=11.7,textColor=MUTED,spaceBefore=5,spaceAfter=13)
    S['small']=ParagraphStyle('small',parent=S['body'],fontName='Sans',fontSize=8.5,leading=11.7,spaceAfter=5)
    S['cell']=ParagraphStyle('cell',fontName='Sans',fontSize=8.2,leading=11.2,textColor=colors.HexColor('#25312d'),splitLongWords=True)
    S['headcell']=ParagraphStyle('headcell',parent=S['cell'],fontName='Sans-Bold',textColor=GREEN)
    S['bullet']=ParagraphStyle('bullet',parent=S['body'],leftIndent=12,firstLineIndent=-9,spaceAfter=5)
    S['code']=ParagraphStyle('code',fontName='Mono',fontSize=8.1,leading=11.2,backColor=LIGHT,borderPadding=8,spaceBefore=6,spaceAfter=10)

    thfont=ImageFont.truetype(str(ROOT/'fonts/0.7.1/AkuruLuma071-Regular.ttf'),144)
    def thaana(text,pt):
        key=hashlib.sha256(text.encode()).hexdigest()[:16]
        path=temp/(key+'.png')
        if not path.exists():
            box=thfont.getbbox(text,direction='rtl')
            im=PILImage.new('RGBA',(box[2]-box[0]+8,box[3]-box[1]+8),(255,255,255,0))
            ImageDraw.Draw(im).text((4-box[0],4-box[1]),text,font=thfont,direction='rtl',fill='#203b35')
            im.save(path)
        with PILImage.open(path) as im: iw,ih=im.size
        return '<img src="%s" width="%.2f" height="%.2f" valign="-2"/>'%(path,iw*pt/144,ih*pt/144)
    def inline(text,pt=10.8):
        stash=[]
        def hold(x):
            stash.append(x);return 'ZZPLACEHOLDER%04dZZ'%(len(stash)-1)
        def mklink(m):
            label,url=m.groups()
            if not re.match(r'https?://',url):
                resolved=(args.source.parent/url.split('#')[0]).resolve()
                if resolved.is_relative_to(ROOT):url='https://github.com/Sofwath/akuru-luma/blob/main/'+str(resolved.relative_to(ROOT))
            return hold('<link href="%s" color="#1b6559">%s</link>'%(html.escape(url,quote=True),inline(label,pt)))
        text=re.sub(r'\[([^\]\n]+)\]\(([^)\s]+)\)',mklink,text)
        text=re.sub(r'[\u0780-\u07bf]+(?:[ \u200c\u200d][\u0780-\u07bf]+)*',lambda m:hold(thaana(m.group(),pt)),text)
        text=html.escape(text)
        text=re.sub(r'`([^`]+)`',r'<font name="Mono" size="9">\1</font>',text)
        text=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
        text=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',text)
        for i,s in enumerate(stash):text=text.replace('ZZPLACEHOLDER%04dZZ'%i,s)
        return text

    toc=TableOfContents()
    toc.levelStyles=[ParagraphStyle('toc',fontName='Sans',fontSize=10,leading=15,spaceBefore=6,textColor=GREEN)]
    story=[];lines=args.source.read_text().splitlines();i=0;body_started=False;heading_no=0
    while i<len(lines):
        s=lines[i].strip()
        if not s or s=='---':i+=1;continue
        hm=re.match(r'^(#{1,5})\s+(.+)$',s)
        if hm:
            level=len(hm[1]);title=hm[2]
            if level==2 and re.match(r'1[. ]',title) and not body_started:
                story += [PageBreak(),Paragraph('Contents',S['h2']),Spacer(1,8),toc,Spacer(1,22),
                    Paragraph('Reading the paper',S['h3']),Paragraph('The source inventory defines the inspected scope. The findings distinguish measured image contact from historical interpretation. The later sections turn that evidence into drawing requirements, rule admission criteria and application tests.',S['body']),
                    Paragraph('Research status',S['h3']),Paragraph('No new automatic joining pair is authenticated or released with this paper. Its purpose is to establish a dependable basis for the next design cycle.',S['body']),PageBreak()]
                body_started=True
            if title.lower() in ('references','bibliography','references and source records'):
                story.append(PageBreak())
            st=S['title'] if level==1 else S['h2'] if level==2 else S['h3'] if level==3 else S['h4']
            p=Paragraph(inline(title,st.fontSize),st)
            if level==2:
                heading_no+=1;p.bookmark='section-%02d'%heading_no;p.toc=body_started
            story.append(p);i+=1;continue
        im=re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)',s)
        if im:
            cap,src=im.groups();path=args.source.parent/src
            with PILImage.open(path) as pic:iw,ih=pic.size
            width=WIDTH;height=width*ih/iw
            if height>490:height=490;width=height*iw/ih
            j=i+1
            while j<len(lines) and not lines[j].strip():j+=1
            if j<len(lines) and re.match(r'^\*Figure\s+\d+',lines[j].strip()):
                cap=lines[j].strip().strip('*');i=j
            story.append(KeepTogether([Spacer(1,9),Image(str(path),width=width,height=height),Paragraph(inline(cap,8.5),S['caption'])]));i+=1;continue
        if s.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?',x or '-') for x in row):rows.append(row)
                i+=1
            n=len(rows[0]);weights={2:[.31,.69],3:[.22,.36,.42],4:[.10,.28,.31,.31],5:[.10,.20,.24,.24,.22]}.get(n,[1/n]*n)
            data=[[Paragraph(inline(x,8.2),S['headcell'] if ri==0 else S['cell']) for x in row] for ri,row in enumerate(rows)]
            table=Table(data,colWidths=[WIDTH*x for x in weights],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),LIGHT),('LINEBELOW',(0,0),(-1,0),.7,RULE),('LINEBELOW',(0,1),(-1,-1),.3,RULE),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
            story.extend([Spacer(1,5),table,Spacer(1,11)]);continue
        if s.startswith('```'):
            code=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):code.append(lines[i]);i+=1
            story.append(Paragraph('<br/>'.join(html.escape(x).replace(' ','&#160;') for x in code),S['code']));i+=1;continue
        bullet=re.match(r'^(?:[-*]|(\d+)\.)\s+(.+)',s)
        if bullet:
            marker=(bullet[1]+'.') if bullet[1] else '•'
            story.append(Paragraph(marker+' '+inline(bullet[2]),S['bullet']));i+=1;continue
        para=[s];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(#|!\[|\||```|[-*] |\d+\. )',lines[i].strip()):para.append(lines[i].strip());i+=1
        story.append(Paragraph(inline(' '.join(para)),S['body']))
    doc=PaperDoc(args.output)
    doc.multiBuild(story)
    print(args.output)

if __name__=='__main__':main()
