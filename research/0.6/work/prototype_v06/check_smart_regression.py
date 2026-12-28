#!/usr/bin/env python3
"""Run the preserved smart-rule gate against this research font, without
writing to or modifying the canonical 0.5 tree.
"""
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
original=ROOT/'handwriting_v05/validation/release_checks.py'
source=original.read_text()
old_path="PATH=ROOT.parent/'FiliManuscript-Regular.ttf'"
old_report="(ROOT/'release-validation.json').write_text"
assert source.count(old_path)==1 and source.count(old_report)==1
source=source.replace(old_path,'PATH=Path('+repr(str(HERE/'FiliManuscriptResearch06-Regular.ttf'))+')')
source=source.replace(old_report,'(Path('+repr(str(HERE/'smart-validation.json'))+')).write_text')
exec(compile(source,str(original),'exec'),{'__file__':str(original),'__name__':'__main__'})
