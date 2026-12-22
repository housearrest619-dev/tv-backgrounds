import json,base64,gzip,time,random,string,os,sys
# usage: dbw.py state.json main.json  -> writes .dbw files, prints paths
st=json.load(open(sys.argv[1]));old=json.load(open(sys.argv[2]))
ms=int(time.time()*1000);st['sv']=ms
z=base64.b64encode(gzip.compress(json.dumps(st,separators=(',',':'),ensure_ascii=False).encode())).decode()
def b36(n):
  s='';a='0123456789abcdefghijklmnopqrstuvwxyz'
  while n:n,r=divmod(n,36);s=a[r]+s
  return s
nid=b36(ms)+'-'+''.join(random.choice(string.ascii_lowercase+string.digits) for _ in range(6))
parts=[z[i:i+180000] for i in range(0,len(z),180000)]
main={k:v for k,v in old.items()}
main.update({'z':parts[0],'id':nid,'more':len(parts)-1,'anc':(old.get('anc',[])+[old['id']])[-30:]})
D='/home/user/tv-backgrounds/.dbw';os.makedirs(D,exist_ok=True)
json.dump(main,open(D+'/main.json','w'))
for k,p in enumerate(parts[1:],1): json.dump({'z':p,'id':nid},open(D+f'/c{k}.json','w'))
print(nid,len(parts)-1,len(z))
