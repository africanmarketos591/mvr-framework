import re,datetime,unicodedata,json,glob,pathlib,fitz,collections
from collections import Counter
def tight(s):
 return ' '.join((s or '').replace('\xad','').split())
def norm(s):
 s=tight(unicodedata.normalize('NFKC',s or '')).casefold().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-').replace('‑','-')
 return re.sub(r'\s*-\s*','-',s).strip().rstrip('.')
def date(s):
 s=re.sub(r'(\d)(st|nd|rd|th)\b',r'\1',s,flags=re.I)
 m=re.search(r'(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s+(\d{1,2})\s*,?\s*(20\d\d)',s,re.I)
 if not m:return s[:70]
 return datetime.datetime.strptime(f'{m[1][:3]} {m[2]} {m[3]}','%b %d %Y').date().isoformat()
def dcp(f):
 t=pathlib.Path(f+'.txt').read_text();a=list(re.finditer(r'^\s*(\d+)\s*\.\s*([^\r\n]+)',t,re.M));r={}
 for i,m in enumerate(a):
  b=t[m.end():a[i+1].start() if i+1<len(a) else len(t)];n=m[2].strip()
  # Check between title and first labelled contact line for wrapped names.
  c=re.split(r'(?:postal|physical)\s+address|tele(?:phone|phone number)|e-?mail|P\.?\s*O\.?\s*Box',b,flags=re.I)[0].strip()
  if c and len(c)<200:n+=' '+tight(c)
  mat=re.split(r'\s*\(?\s*trading\s+(?:as|under)\s+',n,flags=re.I)
  ds=re.search(r'(?:date\s*(?:first\s*)?)?\blicen[sc]ed\s*:?[ \t]*([^\r\n]+)',b,re.I)
  r['',int(m[1])]={'name':mat[0],'alias':[x.strip('() .') for x in mat[1:]],'date':date(ds[1]) if ds else 'MISSING'}
 return r
def psp(f):
 d=fitz.open(f+'.pdf');r={}
 for p in d:
  for table in p.find_tables().tables:
   for row in table.extract():
    if len(row)!=3:continue
    num,info,svc=row
    if not num or not re.fullmatch(r'\d+\.?',num.strip()):continue
    num=int(num.strip('. '));name=re.split(r'(?:Postal\s+Ad+d?ress|P\.?\s*O\.?\s*Box|Telephone|Physical Address)',info,flags=re.I)[0].strip()
    v=re.search(r'Date\s+First\s+Licen[cs]ed\s*:?[ \t]*(.+)',info,re.I)
    services=[x.strip(' .') for x in re.split(r'(?=\bTo (?:issue|process|provide|receive|own)\b)',tight(svc),flags=re.I) if x.strip(' .')]
    r['',num]={'name':tight(name),'date':date(v[1]) if v else 'MISSING','services':services}
 return r
def sacco(f):
 d=fitz.open(f+'.pdf');r={};year=2024 if '2024' in f else (2026 if '2026' in f else 2025);sched=0
 for pi,p in enumerate(d):
  ws=p.get_text('words')
  for half in (0,1):
   left=383*half;wsh=[w for w in ws if left<=w[0]<left+383];ids=sorted([w for w in wsh if w[0]<left+20 and re.fullmatch(r'\d{1,3}\.?',w[4]) and (pi!=0 or w[4].isdigit())],key=lambda w:w[1])
   for i,w in enumerate(ids):
    no=int(w[4].strip('.'));x,y=w[:2];end=ids[i+1][1] if i+1<len(ids) else 935
    headings=[q[1] for q in wsh if q[4].upper()=='SCHEDULE' and y+2<q[1]<end];end=min([end]+headings)
    if no==1:sched+=1
    sch=['','I','II','III','IV','V'][sched]
    last_name_col=(106 if sched==1 else 140 if sched==2 else 122) if year==2024 else 108
    def col(x1,x2,oned=False):
     words=[q for q in wsh if x+x1<=q[0]<x+x2 and y-1.6<=q[1]<min(end-1.6,y+(2.5 if oned else 27))]
     rows=[]
     for q in sorted(words,key=lambda v:(v[1],v[0])):
      if not rows or abs(rows[-1][0][1]-q[1])>1.5:rows.append([])
      rows[-1].append(q)
     return ' '.join(' '.join(w[4] for w in sorted(row,key=lambda v:v[0])) for row in rows)
    name=col(14,last_name_col);county=col(321 if year==2024 and sched==3 else 326,370) if (sched<=2 or year==2024 or (year==2026 and sched==3)) else None
    if (year==2025 and sched==3) or (year==2026 and sched>=4):
     name=re.split(r'\bP[. ]*O[. ]*(?:Box)?',name,flags=re.I)[0].strip()
    standing=['','licensed_deposit_taking','authorised_non_deposit_taking','restricted_credit_only' if year==2026 else 'revoked','revoked','revoked'][sched]
    assert (sch,no) not in r,(sch,no)
    r[sch,no]={'name':name,'county':county,'standing':standing}
 return r
fields=['name','alias','date','services','schedule','standing','county','reason']
ds,jj=json.load(open('records.json')); expect={f:{(ds[idx][4] or '',no):dict(zip(fields,ds[idx])) for no,idx in seq} for f,seq in jj}
def canon(v):return sorted(norm(s) for s in v) if isinstance(v,list) else norm(v)
def compare(f,src,exp):
 ds=[]
 for key in sorted(set(src)|set(exp)):
  if key not in src or key not in exp:ds.append([key,'row',src.get(key),exp.get(key)]);continue
  for field,raw in src[key].items():
   ex=exp[key][field]
   if canon(raw)!=canon(ex):ds.append([key,field,raw,ex])
 return ds
if __name__=='__main__':
 allr={};allwrong={}
 for f,ex in expect.items():
  src=(dcp if f.startswith('dcp') else psp if f.startswith('psp') else sacco)(f)
  if f=='sacco2025-01-27':
   src={(s,(n+1 if s=='I' and n>=46 else n)):v for (s,n),v in src.items()}
   src['I',46]={'name':'Good Hope Sacco','county':'Narok','standing':'licensed_deposit_taking'}
  dif=compare(f,src,ex);print(f,'rows',len(src),len(ex),'unique',len(set((x[0][0],x[0][1]) for x in dif)),Counter(x[1] for x in dif),flush=True)
  print(str(dif[:4])[:1000],flush=True)
  allwrong[f]=dif;allr[f]=[[k,v] for k,v in src.items()]
 json.dump(allwrong,open('diff.json','w'));json.dump(allr,open('independent.json','w'))
