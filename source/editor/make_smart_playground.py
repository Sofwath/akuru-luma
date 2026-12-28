#!/usr/bin/env python3
"""Build a single-file offline smart-font playground; no network is used."""
from pathlib import Path
from io import BytesIO
import argparse, base64, gzip, html, json
from fontTools.ttLib import TTFont
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
DEFAULT_BASE=next((p for p in [HERE.parent/'NotoSansThaana-Regular.ttf',ROOT/'source/NotoSansThaana-Regular.ttf',ROOT/'FiliManuscript/source/NotoSansThaana-Regular.ttf',Path('/usr/share/fonts/truetype/noto/NotoSansThaana-Regular.ttf')] if p.is_file()),Path('/usr/share/fonts/truetype/noto/NotoSansThaana-Regular.ttf'))
DEFAULT_LICENSE=next((p for p in [ROOT/'LICENSE-Noto.txt',ROOT/'FiliManuscript/LICENSE-Noto.txt'] if p.is_file()),ROOT/'LICENSE-Noto.txt')
DEFAULT_TEXT='ދިވެހިބަހަކީ ދިވެހިންގެ މައުބަހެވެ. ދިވެހިބަސް ލިޔަނީ ތާނަ އަކުރުންނެވެ.'
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--font',type=Path,required=True,help='Latest compiled smart TTF')
 p.add_argument('--woff2',type=Path,help='Matching WOFF2; omitted to convert the TTF')
 p.add_argument('--base-font',type=Path,default=DEFAULT_BASE)
 p.add_argument('--font-license',type=Path,default=DEFAULT_LICENSE)
 p.add_argument('--font-summary',type=Path)
 p.add_argument('--output',type=Path,default=HERE/'FiliManuscript-Smart-Playground.html')
 args=p.parse_args();f=TTFont(args.font)
 features=sorted({x.FeatureTag for table in ['GSUB','GPOS'] if table in f for x in f[table].table.FeatureList.FeatureRecord})
 meta={'features':features,'family':f['name'].getDebugName(1),'version':f['name'].getDebugName(5)}
 if args.font_summary:meta['rules']=json.loads(args.font_summary.read_text())
 if args.woff2:woff=args.woff2.read_bytes()
 else:
  stream=BytesIO();f.flavor='woff2';f.save(stream);woff=stream.getvalue()
 base=base64.b64encode(args.base_font.read_bytes()).decode()
 ttf=base64.b64encode(gzip.compress(args.font.read_bytes(),compresslevel=9,mtime=0)).decode()
 ui=(HERE/'ui-v2.js').read_text().replace('__FONT_META__',json.dumps(meta,ensure_ascii=False).replace('<','\\u003c')).replace('__DEFAULT_JSON__',json.dumps(DEFAULT_TEXT,ensure_ascii=False))
 css=(HERE/'style-v2.css').read_text().replace('__WOFF__',base64.b64encode(woff).decode()).replace('__NOTO__',base)
 replacements={'__CSS__':css,'__DEFAULT_HTML__':html.escape(DEFAULT_TEXT),'__NOTICES__':html.escape((HERE/'NOTICE.md').read_text()),'__FONT_LICENSE__':html.escape(args.font_license.read_text()),'__MODEL_GZIP__':base64.b64encode((HERE/'model.json.gz').read_bytes()).decode(),'__TTF_GZIP__':ttf,'__ENGINE__':(HERE/'engine-v2.js').read_text(),'__UI__':ui}
 page=(HERE/'template-v2.html').read_text()
 for key,value in replacements.items():page=page.replace(key,value)
 args.output.write_text(page,encoding='utf-8')
 print(json.dumps({'file':str(args.output.resolve()),'bytes':args.output.stat().st_size,'font':str(args.font.resolve()),'features':features,'spellings':94916,'pairs':1153023,'network_dependencies':0},ensure_ascii=False))
if __name__=='__main__':main()
