import json,re,sys,html
D=json.load(open(sys.argv[1]));seed=json.load(open(sys.argv[2]));SQ={q['id']:q for q in seed['questions']}
def opts_of(q):
  L=list(re.finditer(r'(?:^|\s)([A-E])\)\s+',q))
  if len(L)<2:return q,{}
  stem=q[:L[0].start()].strip();o={}
  for i,m in enumerate(L):o[m.group(1)]=q[m.end():(L[i+1].start() if i+1<len(L) else len(q))].strip()
  return stem,o
G=[]
for g in D:
  items=[]
  for t in g['real_twins']:
    tid=t if isinstance(t,str) else t['id'];q=SQ.get(tid)
    if not q:continue
    stem,o=opts_of(q['q']);m=re.match(r'\s*([A-E])\)',q['a'])
    if not o or not m:print('skip twin',tid);continue
    w=q.get('w') if isinstance(q.get('w'),dict) else {}
    items.append({'id':tid,'kind':'real','lab':'Real exam recall · '+q.get('paper',''),'q':stem,'o':o,'k':m.group(1),'a':q['a'],'w':w,'src':q.get('source','')})
  for t in g['twists']:
    items.append({'id':t['id'],'kind':'twist','lab':'Claude twist (board-checked) — not a real exam question','q':t['q'],'o':t['opts'],'k':t['key'],'a':t['a'],'w':t.get('w',{}),'src':t.get('src','')})
  G.append({'miss':g['miss_q_short'],'rule':g['rule'],'items':items})
data=json.dumps(G,ensure_ascii=False).replace('<','\\u003c')
page=open(sys.argv[4]).read().replace('__DATA__',data)
open(sys.argv[3],'w').write(page)
print('groups',len(G),'items',sum(len(g['items']) for g in G),'real',sum(1 for g in G for i in g['items'] if i['kind']=='real'))
