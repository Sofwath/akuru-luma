"""Reproduce the bounded evidence register from authored audit records.

This checks existing repository crops and preserves the recorded 29 December
2026 review. Two downloaded comparison images are optional: if present their
hashes are checked; otherwise their recorded provenance is retained. This does
not retrieve sources, infer script identity, transcribe or create permissions.
"""
from pathlib import Path
import hashlib
import json
from PIL import Image

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

records=[
 {
  'id':'V01','title':"User's manuscript-style reference photograph",'prior_ids':['P01'],
  'kind':'user_selected_visual_reference','writing_date':None,'writer':None,
  'prior_record':'research/reference-source-mapping.json',
  'original_dimensions_px':[1254,1254],
  'original_sha256_reported':'5035a6e30637c9d78625052d3ae2d265f1bb5a725ba4df90fc4a9f063372effc',
  'inspection_this_pass':'Existing enlarged passage crop visually rechecked; original-pixel experiment not rerun.',
  'mapped_text':'ދިވެހިރާއްޖެގެ އެންމެ',
  'transcription_status':'Prior project reading, not independently confirmed here by a named native reviewer.',
  'evidence_state':'visual_observation',
  'allowed_claim':'Eight sampled within-word adjacencies were separate in the prior threshold audit; compact slant and spacing are visible.',
  'limits':['Writing date, writer and reproduction method unknown','Not proof of absence of joins elsewhere','Four additional Meemu neighbours were not transcribed'],
  'assets':['reference-passage-v06']
 },
 {
  'id':'V02','title':'Hassan Hameed school-time handwriting','prior_ids':['H01','N02'],
  'kind':'author_attributed_handwriting_image','writer':'Hassan Hameed, according to the linked author page','writing_date':None,
  'date_note':'School-time attribution; 2024 in the image URL is not the writing date.',
  'source_urls':['https://hassanhameed.com/thaana-fonts/','https://hassanhameed.com/wp-content/uploads/2024/08/hh_handwriting.jpg'],
  'prior_record':'research/0.6/work/research_v06/ductus/ductus-independent-contact-review.json',
  'original_dimensions_px':[1304,1600],
  'original_sha256_reported':'4d33e0b2b1cace4b4a87117c7c70618c1359f82afd05e6b763824d5e17d093a5',
  'inspection_this_pass':'Existing contact crop visually rechecked; original-JPEG experiment not rerun by this auditor.',
  'candidate_bodies_xyxy_original_pixels':[742,635,806,657],
  'confirmed_unicode_pair':None,
  'transcription_status':'Left base and full word unresolved; tentative right-base and mark labels are not encoded input.',
  'evidence_state':'visual_observation','allowed_claim':'Strong static candidate for lower-body contact under separate marks.',
  'limits':['Pen timing unknown','No named historical pair rule','Does not authenticate Meemu upper-shoulder bridges'],
  'assets':['hameed-contact']
 },
 {
  'id':'V03','title':'Raadhavalhi C, page 2','prior_ids':['H03'],
  'kind':'historical_manuscript_facsimile','writer':None,
  'writing_date':{'value':'late eighteenth century','precision':'period','basis':'Prior caption and scholarly identification; not independently redated here'},
  'collection_reported':'NCLHR Collection',
  'source_urls':['https://www.qaumiyyath.gov.mv/docs/whitepapers/history/Scripts%20of%20Maldives.pdf','https://twothousandisles.com/wp-content/uploads/2017/09/scripts-of-maldives.pdf','https://www.degruyterbrill.com/document/doi/10.1515/9783111380544-002/pdf'],
  'prior_record':'research/0.6/work/research_v06/history/history-evidence.json',
  'inspection_this_pass':'Prior records audited; no new full-facsimile inspection by this auditor.',
  'deduplication':'NCLHR 2004 Figure 5 and Gippert 2024 Figure 15 reproduce the same specimen, not two independent hands.',
  'transcription_status':'No exact contact pair accepted in the prior review','evidence_state':'visual_observation',
  'limits':['Arabic stretches excluded','Underpassing tails are not automatically bridges','No new pair rule authenticated']
 },
 {
  'id':'V04','title':'Maldivian Letter plate associated with Christopher/Wilson','prior_ids':['H04'],
  'kind':'historical_printed_handwriting_facsimile','writer':None,'writing_date':None,
  'edition_date':'1841-01','web_publication_date':'2011-03-14',
  'date_basis':'Cambridge publisher record independently checked this pass',
  'source_urls':['https://www.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/abs/art-iiivocabulary-of-the-maldivian-language/AE588028148640246427FCAD6CFB85CC','https://www.hassanhameed.com/wp-content/uploads/2025/11/Wilson-VocabularyMaldivianLanguage-1841.pdf'],
  'doi':'10.1017/S0035869X00142613','prior_record':'research/0.6/work/research_v06/history/history-evidence.json',
  'prior_locator':'PDF page 2; unnumbered plate between printed 44 and 45',
  'inspection_this_pass':'Publisher metadata rechecked; image findings remain prior review findings.',
  'transcription_status':'No exact contact pair accepted','evidence_state':'visual_observation',
  'limits':['Edition date is not original writing date','Printed reproduction fidelity unknown','Not original-ink photography']
 },
 {
  'id':'V05','title':"Thaana Liumuge Qawa'id as studied by Garrett Field",'prior_ids':['S15'],
  'kind':'historical_text_reproduced_in_scholarly_analysis','composition_date':'1890','edition_date':'1930','analysis_publication_date':'2022',
  'source_urls':['https://www.cambridge.org/core/journals/modern-asian-studies/article/poetry-for-linguistic-description-the-maldives-inside-and-outside-the-arabic-cosmopolis-in-1890/B794204AAD26BF17E191DE3646F28569'],
  'doi':'10.1017/S0026749X21000603','inspection_this_pass':'Introduction and Figure 3 discussion checked.',
  'evidence_state':'visual_observation',
  'limits':['Composition and edition dates differ','Continuous script in this passage means absent word spaces','No ink-joining rule inferred']
 },
 {
  'id':'V06','title':'Stencil handwriting reproduced in the MV Funa account','prior_ids':['D01','D02','N01'],
  'kind':'author_supplied_stencil_reproduction','writer':None,'writing_date':None,
  'associated_issue_date':'1968-09-19','date_note':'The pictured page is described as another sample; it cannot securely inherit the named source issue date.',
  'source_urls':['https://hassanhameed.com/thaana-fonts/mv-funa-a-much-demanded-font-in-four-weights/','https://hassanhameed.com/wp-content/uploads/2026/01/Sample-funa-text-from-Viyafaari-Miadhu.jpg'],
  'prior_record':'research/0.6/work/research_v06/ductus/ductus-evidence-v06.json','original_dimensions_px':[1200,742],
  'inspection_this_pass':'Existing detail crop visually rechecked.','transcription_status':'No complete contact-word reading accepted',
  'evidence_state':'visual_observation','limits':['Same-hand attribution does not identify the writer','Mixed-script connected stretches excluded','No verified pair permission'],
  'assets':['stencil-detail']
 },
 {
  'id':'V07','title':'Academy Avas competition handwriting','prior_ids':['S05','N03'],
  'kind':'modern_handwriting_competition_reproductions','competition_year':'2024',
  'gallery_publication_year_reported':'2025','writing_dates':'Individual precise dates not established here',
  'source_urls':['https://dba.gov.mv/22249'],
  'prior_record':'research/0.6/work/research_v06/ductus/ductus-independent-contact-review.json',
  'inspection_this_pass':'Ukashath crop visually rechecked; Zuhudha crop hash and dimensions inventoried.',
  'previous_review_scope':'Seven overviews and selected enlargements, not exhaustive transcription',
  'evidence_state':'visual_observation','transcription_status':'No stronger exact-pair contact accepted in the prior inspected regions',
  'limits':['Posters have limited writing pixels','No inference that these writers never join','Modern practice is not automatically historical convention'],
  'assets':['avas-ukashath','avas-zuhudha']
 },
 {
  'id':'V08','title':'Dhivehi Digest 48 register reproduction','prior_ids':['S16','P05','H1'],
  'kind':'published_historical_register_reproduction','writing_date':None,'publication_date_reported':'2016-02-01',
  'source_urls':['https://books.novelty.com.mv/v2/downloads/dhivehidigest48.pdf'],
  'prior_record':'research/historical-spot-check.json','locator':'Printed 23 / PDF index 22, lower image','image_dimensions_reported':[1050,719],
  'inspection_this_pass':'Prior record audited; image not newly inspected.',
  'evidence_state':'visual_observation','transcription_status':'No exact base-plus-fili pair accepted',
  'limits':['Magazine date is not register writing date','Ruling and Arabic stretches require exclusion']
 },
 {
  'id':'V09','title':"Hameed's Gabulhi Thaana conference paper",'prior_ids':['H02'],
  'kind':'technical_and_instructional_discussion_with_specimens','conference_date_reported':'2000-07-19/2000-07-20',
  'source_urls':['https://hassanhameed.com/thaana-fonts/','https://hassanhameed.com/wp-content/uploads/2015/08/14-11-15...pdf'],
  'prior_record':'research/0.6/work/research_v06/history/history-findings.md',
  'inspection_this_pass':'Prior review audited and PDF page 11 / printed 66 illustration compared with Roanu Figure 1; no new full translation.','evidence_state':'lead',
  'limits':['Conference date is not date of every illustrated hand','2015 upload is separate','Uncertain prose is not a verified pair inventory','Reused illustrations are not independent hands']
 },
 {
  'id':'V10','title':'Academy handbook, assessment rubrics and supplied guidance','prior_ids':['S01','S02','S03','S04','S07','D06'],
  'kind':'instruction_or_assessment',
  'source_urls':['https://dba.gov.mv/wp-content/uploads/2026/09/Reethikoh-liyan-dhaskohdhey-kulaahuge-aimathee-foi-Thaana-aai-Naskhuliyun-1.pdf','https://hassanhameed.com/wp-content/uploads/2024/07/Thaana-liyumuge-baeh-hamathah.pdf'],
  'prior_record':'research/source-evidence-index.json','inspection_this_pass':'Prior scope and uncertainty records audited.','evidence_state':'lead',
  'limits':['Connection-quality criteria are not pair permissions','Supplier attribution is not authorship','Larger rendering cannot validate unreadable source prose']
 },
 {
  'id':'V11','title':'Modern typefaces and software previews','prior_ids':['S06','S08','S09','S10','S11','S12','S13','D05'],
  'kind':'contemporary_design_or_software','evidence_state':'designed_font_interpretation','excluded_from_historical_hand_count':True,
  'limits':['Useful design precedents, not independent old handwriting','Live output proves software behavior only','Generated worksheets do not authenticate traditional stroke order']
 },
 {
  'id':'V12','title':'Individual-letter teaching demonstrations','prior_ids':['S14','D03','D04'],
  'kind':'teaching_or_video_lead','source_urls':['https://www.ulapps.com/thaana-letters-writing/','https://handhuvareevelaa.com/traceable-letters/'],
  'prior_record':'research/ulapps-ductus-metadata.json','evidence_state':'lead',
  'limits':['A taught letter does not establish contextual pair motion','Unviewed videos remain leads','Teaching variants and authority must be recorded']
 },
 {
  'id':'V13','title':'Previously inaccessible document or catalogue leads','prior_ids':['X01','H2'],
  'kind':'access_lead','source_urls':['https://digital.archives.gov.mv/','https://archive.majlis.gov.mv/bitstream/123456789/352/1/rb_10_%20nasir_27-02-1975.pdf.pdf','https://royalasiaticarchives.org/index.php/collection-of-papers-donated-by-sir-alexander-johnston;isad?sf_culture=en'],
  'evidence_state':'lead','inspection_this_pass':'No newly inspected images in this audit; old access errors do not establish current access.',
  'limits':['Filename date is not verified writing date','An old text may be shown in a later copy or another script','Catalogue entries alone do not establish ink contacts']
 }
]

assets=[]
for id,name,box,scale,inspected in [
 ('reference-passage-v06','reference-passage.png',[893,42,1092,91],7,True),
 ('hameed-contact','hameed-contact-candidate.png',[728,615,821,663],8,True),
 ('stencil-detail','stencil-hand-detail.png',[600,12,911,87],4,True),
 ('avas-ukashath','avas-ukashath-detail.png',[382,259,706,286],4,True),
 ('avas-zuhudha','avas-zuhudha-detail.png',[385,258,705,292],4,False),
]:
 p=ROOT/'research/0.6/work/research_v06/report/figures'/name
 dims=Image.open(p).size
 assert dims==((box[2]-box[0])*scale,(box[3]-box[1])*scale),(name,dims)
 assets.append({'id':id,'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'dimensions_px':list(dims),'source_crop_xyxy':box,'scale':scale,'visually_rechecked':inspected})

comparison_files=[]
for filename,sha,dims in [
 ('roanu-historical-magazine-figure.png','c1d5aa6145288fc8be7370e102df193ea8f9deaf214e0d9f4e4e1b72a7f213ba',[1024,656]),
 ('hameed-2000-conference-p11.png','7bf5cf40544d30c04504d27c356c42db3946e14a4693f9c93a3adb055972a8f9',[1190,1684])
]:
 p=ROOT/'research/0.8/work'/filename
 if p.exists():
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha,filename
  assert list(Image.open(p).size)==dims,filename
 comparison_files.append({'filename':filename,'sha256':sha,'dimensions_px':dims,'distribution':'Inspection file only; not bundled by this audit'})

report={
 'schema':'akuru-luma-historical-evidence-audit-v1','review_date':'2026-12-29',
 'scope':'Audit of prior evidence: four existing details visually rechecked, five crops verified against provenance, one reused illustration compared across two additional images, and two publisher sources checked. Not a historical manuscript census.',
 'new_authenticated_pair_rules':[],'font_files_changed':False,
 'date_fields_must_remain_separate':['writing_date','copy_date','edition_date','digitization_date','web_publication_date'],
 'evidence_states':['lead','visual_observation','identified_occurrence','repeated_hand_pattern','corroborated_style_pattern','designed_font_interpretation'],
 'sources':records,'existing_assets_rechecked':assets,
 'duplicate_illustration_review':{
   'result':'Same five-step lettering chart appears at upper left of Roanu Figure 1 and at right of Hameed conference PDF page 11 / printed 66 / Figure 7.',
   'source_urls':['https://kreatifbeats.com/2024/01/18/crafting-roanu-a-maldivian-script-typeface/','https://hassanhameed.com/wp-content/uploads/2015/08/14-11-15...pdf'],
   'files':comparison_files,'visually_compared_this_pass':True,
   'limits':['Not two independent hands','Original chart artist and creation date not established by this comparison']
 },
 'concurrent_source_inspection_note':{'source':'V04','finding':'Downloaded PDF starts at printed 44; printed 42–43 absent. Publisher full article range is not local scan coverage.','basis':'Source-research agent inspected the newly downloaded PDF; this auditor independently checked only publisher metadata.'},
 'limits':['Original source hashes are prior recorded values unless expressly rehashed','Statements about historical full-page inspections refer to earlier recorded work','No tentative letter identity is promoted to an encoded pair','Static pixels do not establish pen direction or lifts']
}
(OUT/'evidence-register.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sources':len(records),'assets':len(assets),'new_authenticated_pair_rules':0,'output':str((OUT/'evidence-register.json').relative_to(ROOT))}))
