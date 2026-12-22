from lib import *
POS={'SVC':(200,150),'IVC':(195,590),'RA':(200,305),'RV':(330,440),'PA':(430,160),'LA':(400,268),'LV':(482,515),'Ao':(335,112)}
BLUE=['SVC','IVC','RA','RV','PA']
def nums(v,hi=(),press={}):
    o=''
    for k,val in v.items():
        x,y=POS[k];c=B if k in BLUE else R
        if isinstance(val,tuple): val,c=val
        lab=f'{k} {val}%' if val!='' else k
        o+=badge(lab,x,y,c)
        if k in hi: o+=f'<rect x="{x-52}" y="{y-24}" width="104" height="46" rx="11" fill="none" stroke="{Y}" stroke-width="5"/>'
        if k in press: o+=tx(x,y+36,press[k],'#333',16)
    return o
BF=ar('M175 120 L180 255')+ar('M192 620 L198 365')+ar('M215 345 C235 420 270 450 300 462')+ar('M318 430 L308 260 C312 200 360 180 470 163')
RF=ar('M560 242 C520 250 470 255 440 262',R)+ar('M420 300 C440 360 455 400 462 430',R)+ar('M455 430 C425 395 398 368 378 352 C330 320 282 282 272 212 C268 165 288 135 310 122',R)
SEP='<path d="M362 395 C380 450 410 520 440 555" fill="none" stroke="#c98a00" stroke-width="7" stroke-dasharray="10 7"/>'+tx(470,580,'septum',Y,18)
HOLES=ring(300,290,16,Y,'ASD',-48,6)+ring(398,470,16,Y,'VSD',0,40)+ring(305,172,15,Y,'PDA',-50,6)
CATH='<path d="M190 640 L196 362 C210 420 260 455 305 465 C318 430 312 300 308 260 C312 200 360 180 450 163" fill="none" stroke="#1a9e5a" stroke-width="6" stroke-dasharray="4 9" stroke-linecap="round"/>'
N={'SVC':70,'IVC':70,'RA':70,'RV':70,'PA':70,'LA':98,'LV':98,'Ao':98}
def V(**kw):
    d=dict(N);
    for k,v in kw.items(): d[k]=v
    return d
VSD=V(RV=(85,P),PA=(85,P))
ST={
'map':dict(tag='The map',o=nums({k:'' for k in POS})+SEP,t='<b>The heart map.</b> A real heart seen from the front: its <b>right side is on your left</b> (blue), its <b>left side on your right</b> (red). The wall between the ventricles is the <b>septum</b>.'),
'blue':dict(tag='Blue blood',o=BF+nums({k:'' for k in BLUE}),t='<b>Blue (used) blood.</b> SVC + IVC → right atrium → tricuspid valve → right ventricle → pulmonary valve → <b>pulmonary artery → lungs</b>.'),
'red':dict(tag='Red blood',o=RF+nums({k:'' for k in ('LA','LV','Ao')}),t='<b>Red (fresh) blood.</b> Lungs → pulmonary veins → left atrium → mitral valve → left ventricle → aortic valve → <b>aorta → body</b>.'),
'holes':dict(tag='Three holes',o=HOLES+SEP,t='<b>Three holes to know.</b> <b>ASD</b>: between the atria. <b>VSD</b>: in the ventricular septum. <b>PDA</b>: open duct between pulmonary artery and aorta.'),
'normal':dict(tag='Normal numbers',o=nums(N,press={'PA':'mean 15'}),t='<b>Normal oxygen numbers.</b> Blue side about <b>70%</b> everywhere. Red side about <b>98%</b> everywhere.'),
'cath':dict(tag='The catheter',o=CATH+nums({'IVC':70,'RA':70,'RV':70,'PA':70}),t='<b>How the catheter works.</b> A tube goes up the IVC → right atrium → right ventricle → pulmonary artery, measuring oxygen at each stop.'),
'stepup':dict(tag='The step-up',o=nums(V(RV=(85,P)),hi=('RV',))+tx(330,500,'jump!',Y,22),t='<b>The step-up.</b> If the blue side suddenly <b>jumps</b> higher, red blood is leaking in <b>right there</b>.'),
'vsd':dict(tag='Jump at ventricle = VSD',o=ring(398,470,16,Y)+ar('M440 494 L372 466',Y,7)+nums(VSD,hi=('RV',),press={'RV':'70/6'}),t='<b>Jump at the ventricle = VSD.</b> Right atrium 70% → right ventricle 85%. Red blood crosses the VSD from left to right.'),
'aorta':dict(tag='Aorta still 98%',o=ring(398,470,16,Y)+ar('M440 494 L372 466',Y,7)+nums(VSD,hi=('Ao',),press={'Ao':'100/60'}),t='<b>Aorta still 98%.</b> The body still gets fully red blood: the leak is only <b>left → right</b>.'),
'pah':dict(tag='PA mean 45',o=ring(398,470,16,Y)+ar('M440 494 L372 466',Y,7)+nums(VSD,hi=('PA',),press={'PA':'70/35 · mean 45'}),t='<b>Pulmonary artery mean 45.</b> Normal is under 20. Too much blood pushed into the lungs → <b>pulmonary hypertension</b>.'),
'asd':dict(tag='Compare: ASD',o=ring(300,290,16,Y)+ar('M370 280 L262 300',Y,7)+nums(V(RA=(85,P),RV=(85,P),PA=(85,P)),hi=('RA',)),t='<b>Compare: ASD.</b> The jump is at the <b>atrium</b>: SVC and IVC 70% → right atrium 85%. Red blood crosses left atrium → right atrium.'),
'pda':dict(tag='Compare: PDA',o=ring(305,172,15,Y)+ar('M292 128 L318 196',Y,7)+nums(V(PA=(85,P)),hi=('PA',)),t='<b>Compare: PDA.</b> The jump is in the <b>pulmonary artery</b>: right ventricle 70% → pulmonary artery 85%. Blood flows back from aorta through the duct.'),
'eis':dict(tag='Eisenmenger',o=ring(398,470,16,Y)+ar('M366 458 L432 492',B,7)+nums(V(SVC=65,IVC=65,RA=65,RV=68,PA=68,LV=(85,P),Ao=(85,P)),hi=('Ao',),press={'PA':'100/60'}),t='<b>Eisenmenger.</b> Lung pressure so high the shunt <b>reverses</b>: blue blood goes right → left. Aorta drops to <b>85%</b>: blue child.'),
'ps':dict(tag='Pulmonary stenosis',o=ring(306,366,17,R,'narrow valve',-80,8)+nums({k:70 for k in ('RA','RV','PA')}|{'LA':98,'LV':98,'Ao':98},hi=('RV','PA'),press={'RV':'80/6','PA':'15/8'}),t='<b>Pulmonary stenosis.</b> No hole, so <b>no oxygen jump</b>. Right ventricle pressure high (80), pulmonary artery low (15): narrow valve.'),
'rules':dict(tag='Three rules',o=ring(300,290,16,Y)+ring(398,470,16,Y)+ring(305,172,15,Y)+tx(272,296,'atrium → ASD',Y,18,'end')+tx(398,515,'ventricle → VSD',Y,18)+tx(278,178,'PA → PDA',Y,18,'end'),t='<b>Three rules.</b> 1) Where oxygen jumps = where the hole is. 2) Aorta low = right → left (Eisenmenger). 3) PA mean over 20 = pulmonary hypertension.'),
}
def steps(keys,narr):
    return [dict(i='h',tag=ST[k]['tag'],t=ST[k]['t'],o=ST[k]['o'],n=n) for k,n in zip(keys,narr)]
