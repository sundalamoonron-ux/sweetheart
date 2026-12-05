import json,os,re
F=re.compile(r'[^\W_]+').findall
N=lambda w:w!='I' and w[0].isupper()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
f=[x for x in os.listdir('/input')if x.endswith('.in')][0]
n,m,h,g=json.load(open('/input/'+f)).values()
s={w.lower()for w in F(g)if len(w)>2}
U=[t[6:]for t in h if t[:6]=='user: ']
B=[t for t in U if any(len(w)>2 and w.lower()in s for w in F(t))]
R=[]
[R.append(w)for t in B for w in F(t)if N(w)and w not in R]
q=M[m]
r=f"Oh {n}, {q}. I remember {' and '.join(R)if R else 'you'}."
L=[x[11:]for x in h if x[:11]=='companion: ']
if L and[w.lower()for w in F(r)]==[w.lower()for w in F(L[-1])]:r+=' again'
E=[w for w in F(g)if N(w)]
e=[' '.join(E)]if E else[]
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
