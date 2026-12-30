# One representative mark context per entry. Include only combinations found in the specimen.
data="""އެވެ 322 އްވެ
ގުޅޭ 365 ގުޅު
ފިލި 407
މަކީ 312
އަމާ 285 އްމީ
އަދި 452
މަށް 412
އިގެ 320
ރަކު 292
ށެއް 325
ކެވެ 335
އަލި 440
ދިގު 310
ތެވެ 302
މަތީ 380
މާލު 433
ރުމަ 280
އްކަ 327
ކަތް 395
ވެއެ 335
ކިހާ 310
ންގެ 323
ހަކީ 310
ރިތަ 372
"""
entries=[row.split() for row in data.splitlines()]
plan=[(s[::2],s[1],s[3],int(dx)) for s,dx,*extra in entries]
contexts=[[s]+extra for s,dx,*extra in entries]
assert len(plan)==24
