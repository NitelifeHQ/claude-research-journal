"""Tally the glossed examples of the auditory ending (ev) in Caballero 2022,
A grammar of Choguita Raramuri (CC BY 4.0). Usage: python3 tally.py grammar.txt
grammar.txt = pdftotext -layout of https://zenodo.org/record/7189161
Repeats of one example are merged by (verb gloss with segmentation, speaker's page if given)."""
import re,sys
L=open(sys.argv[1]).read().split('\n'); seen={}
for i,l in enumerate(L):
    if i<1500 or not re.search(r'-ev(?![a-z])(-|\b)',l) or '/' in l: continue
    blk=' '.join(x.strip() for x in L[i+1:i+8])
    blk=re.split(r' [a-z]\. {2,}| \(\d+\) ',blk)[0]
    verb=[w for w in l.split() if re.search(r'-ev(?![a-z])',w)]
    key=verb[0].replace('.sound','')
    if key in('make.sound-ev',) or key.startswith('make.sound'): key='make.sound-ev'
    src=re.search(r'[<{][^>}]*[>}]',blk); src=src.group(0) if src else ''
    q=re.split(r'’ ‘|” “|’ “|” ‘',blk); sp=q[1] if len(q)>1 else ''
    if key in seen and (seen[key][1]==src or not src or not seen[key][1] or 'rec300' in src): continue
    k=key if key not in seen else key+' #2'
    seen[k]=(i+1,src,q[0][:75],sp[:75])
nat={k for k,v in seen.items() if v[1].startswith('{')}
rows=[(k,*v) for k,v in seen.items()]
want=lambda k:'desid' in k or 'fut' in k
como=lambda s:bool(re.search(r'\b[Cc]omo\b|parece',s))
# Two pairs merged by hand: 'take' (same page, quoted twice) and 'in-laws' (glossed play/joke).
# One added by hand: 'it used to sound like they were sowing stuff for her', given only in a footnote.
drop={'take-desid-ev-ep #2','play.with.in.laws-ev'}
nat-=drop
rows=[r for r in rows if r[0] not in drop]
rows.append(('sow-appl-ev-imp (footnote)',15310,'< SFH 07 1:9/el >','It used to sound like they were sowing stuff for her','Se oía como que le cosían'))
for r in rows: print(('REC ' if r[0] in nat else 'ASK '),('W' if want(r[0]) else '-'),('como' if como(r[4]) else '    '),r)
print('distinct',len(rows),'recorded',len(nat))
for w in(0,1):
    s=[r for r in rows if want(r[0])==bool(w)]
    print(['happening','wanted/future'][w],len(s),'Spanish hedged:',sum(como(r[4]) for r in s))
eng=[r for r in rows if re.search(r'(sounds?|sounded|seems|is)( like| they| to sound like|/it seems)',r[3]) or 'used to sound like' in r[3] or r[0].startswith(('go.around','dance-ev'))]
print('English has sounds/seems/is like:',len(eng),'of',len(rows)); print('without:',[r[0] for r in rows if r not in eng])
