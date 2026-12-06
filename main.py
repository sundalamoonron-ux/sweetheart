import json,os,re
F=re.compile(r'[^\W_]+').findall
N=lambda w:w!='I' and w[0].isupper()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
f=os.listdir('/input')[0]
n,m,h,g=json.load(open('/input/'+f)).values()
s={w.lower()for w in F(g)if len(w)>2}
R=[]
[R.append(w)for t in h if t[0]=='u'and any(len(x)>2 and x.lower()in s for x in F(t[6:]))for w in F(t[6:])if N(w)and w not in R]
r=f"{n}, {M[m]}: {' '.join(R)if R else 'you'}"
L=[x[11:]for x in h if x[0]=='c']
if L and F(r.lower())==F(L[-1].lower()):r+=' again'
E=[w for w in F(g)if N(w)]
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[' '.join(E)]if E else[]}))
