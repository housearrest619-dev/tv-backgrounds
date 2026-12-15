import sys;sys.path.insert(0,'/tmp/claude-0/s/498530263443/scratchpad/rx')
from lib import *
from kid_steps import NEPH,NCRED,CD,PCT,DCT,URINE
E=SC+'/vend/'
CAN={'c':{'path':E+'canvas.png','src':'canvas.png','w':760,'h':620}}
PIT={'p':{'path':SC+'/vdi/gray1180.png','src':'gray1180.png','w':672,'h':375}}
def card(x,y,w,c,lines,fs=30,head=True):
    h=24+len(lines)*(fs+10)
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke="{c}" stroke-width="5"/>'
    return s+''.join(tx(x+w/2,y+fs+12+k*(fs+10),t,c if (k==0 and head) else K,fs) for k,t in enumerate(lines))
def title(t,c=K,fs=34): return tx(380,50,t,c,fs)
def mk(name,title_,meta,img,ST,key,cred,final):
    S=[dict(i=i,tag=t,o=o,t=c,n=n) for i,t,o,c,n in ST]
    build(name,title_,meta,img,S,key,cred,{f's{len(S)+1:02d}':final})
