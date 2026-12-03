import json,os,re
M='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:[x for x in w if x!='I'and x[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=os.listdir(I)[0]
n,o,h,s=json.load(open(I+'/'+f)).values()
m={x.lower()for x in W(s)if len(x)>2}
r=[]
for l in h:
 if l[0]=='u':
  t=W(l[6:])
  if any(x.lower()in m for x in t):r+=N(t)
p=', '.join([M[M.index(o)+1],n,'dear']+r)+'.'
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':N(W(s))}))
