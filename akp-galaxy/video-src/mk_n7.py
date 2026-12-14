import sys,json,math;sys.path.insert(0,'/tmp/claude-0/s/498530263443/scratchpad/rx')
from lib import *
exec(open(SC+'/n7/content.py').read())
OR='#e07a00';GR='#555'
def T(x,y,t,c=K,fs=26,a='middle'): return tx(x,y,t,c,fs,a)
def box(x,y,w,h,t,c=B,fs=26,fill=True,sub=None):
    s=f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="14" fill="{c if fill else "#fff"}" stroke="{c}" stroke-width="4"/>'
    s+=f'<text x="{x}" y="{y+fs*.35 - (fs*.6 if sub else 0)}" fill="{"#fff" if fill else c}" font-size="{fs}" font-weight="800" text-anchor="middle" style="stroke:none">{t}</text>'
    if sub: s+=f'<text x="{x}" y="{y+fs*.35+fs*.55}" fill="{"#fff" if fill else c}" font-size="{fs*.72:.0f}" font-weight="700" text-anchor="middle" style="stroke:none">{sub}</text>'
    return s
def ln(x1,y1,x2,y2,c=K,w=5): return ar(f'M{x1} {y1} L{x2} {y2}',c if c in CM else B,w)
CAN={'c':{'path':SC+'/rett/img/canvas.png','src':'canvas.png','w':1000,'h':700}}
CRC='Charts and flow diagrams drawn for this explainer from the stated rules.'
# ---------- V1
def tree(hi=0):
    s=box(500,70,360,70,'Glucose LOW',R)+ln(500,108,500,160,B)+box(500,200,300,70,'KETONES?',K)
    s+=ln(420,240,250,300,G)+ln(580,240,750,300,R)
    s+=box(250,345,380,80,'HIGH',G,30,hi in(0,1),'fat burning works')+box(750,345,380,80,'LOW',R,30,hi in(0,2),'fat burning blocked')
    return s
H1=tree(1)+T(250,440,'Ketotic hypoglycaemia',G,26)+T(250,478,'(18 m – 5 y, thin, missed meal)',G,20)+T(250,530,'Cortisol / GH deficiency',G,24)+T(250,580,'GSD III, VI, IX (big liver)',G,24)+T(250,614,'GSD I: big liver, lactate ↑, ketones low',R,19)
H2=tree(2)+ln(680,390,600,450,R)+ln(820,390,900,450,R)+box(600,490,300,70,'FFA LOW',P,24,True,'= too much insulin')+box(880,490,220,70,'FFA HIGH',OR,24,True,'= MCAD')
H2+=T(600,570,'insulin ↑ + C-peptide ↓',R,21)+T(600,596,'= insulin GIVEN',R,21)+T(600,632,'both ↑ = hyperinsulinism',P,21)+T(600,656,'or sulfonylurea',P,21)
H3=(box(250,120,380,90,'Glucose 2.4',R,30,True,'low')+box(750,120,380,90,'Ketones 4.1',G,30,True,'HIGH')+f'<rect x="550" y="65" width="400" height="110" rx="18" fill="none" stroke="{Y}" stroke-width="7"/>'
    +box(250,260,380,80,'Liver normal',K,26,False)+box(750,260,380,80,'Missed supper, age 5',K,24,False)+ln(500,320,500,420,G)
    +box(500,480,560,100,'KETOTIC HYPOGLYCAEMIA',G,32)+T(500,600,'Hypo screen at the time · never delay treatment',K,22))
def spiro(curves,ann=''):
    X0,Y0,W,Hh=120,600,800,480
    s=f'<line x1="{X0}" y1="{Y0}" x2="{X0+W}" y2="{Y0}" stroke="#333" stroke-width="4"/><line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0-Hh}" stroke="#333" stroke-width="4"/>'
    s+=T(X0+W/2,Y0+50,'time (seconds)','#333',22)+f'<text x="60" y="{Y0-Hh/2}" fill="#333" font-size="22" font-weight="800" text-anchor="middle" transform="rotate(-90 60 {Y0-Hh/2})">volume breathed out</text>'
    for k in range(7): s+=T(X0+k*W/6,Y0+26,str(k),'#333',18)
    s+=f'<line x1="{X0+W/6}" y1="{Y0}" x2="{X0+W/6}" y2="{Y0-Hh}" stroke="#999" stroke-width="3" stroke-dasharray="10 8"/>'+T(X0+W/6+8,Y0-Hh-8,'1 s → FEV1','#666',20,'start')
    for fvc,k,c,lab in curves:
        pts=' '.join(f'{X0+t/6*W:.1f},{Y0-fvc*(1-math.exp(-k*t))/1.0*Hh:.1f}' for t in [i/20 for i in range(121)])
        s+=f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="7"/>'
        f1=fvc*(1-math.exp(-k));s+=f'<circle cx="{X0+W/6}" cy="{Y0-f1*Hh}" r="9" fill="{c}"/>'
        s+=T(X0+W-10,Y0-fvc*Hh+(40 if c==R else -14),lab,c,22,'end')
    return s+ann
NORM=(1.0,2.6,G,'normal · ratio about 0.85')
OBS=(0.95,0.95,R,'obstruction · ratio 0.6');RES=(0.6,2.8,P,'restriction · ratio 0.9')
S1=[spiro([NORM,OBS],T(560,250,'slow to empty: FEV1 falls more than FVC',R,22)),
    spiro([NORM,RES],T(560,420,'small lungs: both fall, ratio normal or high',P,22)),
    box(260,110,400,80,'FEV1/FVC 0.62',R,30,True,'below normal → obstruction')+f'<rect x="50" y="60" width="420" height="100" rx="18" fill="none" stroke="{Y}" stroke-width="7"/>'+box(740,110,400,80,'RV 150%',OR,30,True,'air trapping')
    +box(260,250,400,80,'TLC 108%',K,28,False,'not restricted')+box(740,250,400,80,'FVC 92%',K,28,False,'normal')+ln(500,300,500,400,G)
    +box(500,460,440,100,'ASTHMA',G,40)+T(500,580,'NICE 5–16: FeNO ≥35 ppb first, then FEV1 ↑ ≥12% after bronchodilator',K,22)]
def vent():
    X0,Y0=110,520;s=f'<line x1="{X0}" y1="{Y0}" x2="930" y2="{Y0}" stroke="#333" stroke-width="3"/><line x1="{X0}" y1="{Y0}" x2="{X0}" y2="130" stroke="#333" stroke-width="3"/>'
    s+=f'<text x="60" y="330" fill="#333" font-size="22" font-weight="800" text-anchor="middle" transform="rotate(-90 60 330)">airway pressure</text>'+T(520,565,'time','#333',22)
    yP,yE=190,440;d=f'M{X0} {yE}'
    for k in range(3):
        a=X0+30+k*260;d+=f' L{a} {yE} L{a+12} {yP} L{a+110} {yP} L{a+122} {yE} L{a+260} {yE}'
    s+=f'<path d="{d}" fill="{B}" fill-opacity=".10" stroke="{B}" stroke-width="6"/>'
    s+=T(196,yP-16,'PIP',B,26)+T(860,yE-14,'PEEP',B,26)+f'<line x1="262" y1="{yP}" x2="262" y2="{yE}" stroke="{R}" stroke-width="5"/>'+T(275,yP+90,'PIP − PEEP',R,22,'start')+T(275,yP+118,'= size of breath',R,22,'start')
    s+=T(196,yP+175,'Ti',K,22)+T(520,620,'CO₂ ← tidal volume × rate        O₂ ← FiO₂ + mean airway pressure',K,22)
    return s
V1S=[box(500,90,700,90,'Find the deciding number FIRST',K,34)+box(180,300,280,110,'Low sugar',R,30,True,'→ ketones')+box(500,300,280,110,'Lung function',B,30,True,'→ FEV1/FVC')+box(820,300,280,110,'Ventilator',P,30,True,'→ CO₂ + chest')+T(500,500,'then read the options',GR,28),
     tree(0),H1,H2,H3]+S1[:2]+[S1[2],vent(),
     box(500,80,380,80,'CO₂ HIGH',R,32)+ln(500,120,500,170,B)+box(500,215,420,80,'Is the chest moving?',K,28,False)+ln(400,255,260,320,R)+ln(600,255,740,320,G)
     +box(260,370,340,90,'NOT moving',R,28,True,'↑ PIP (bigger breath)')+box(740,370,340,90,'Moving well',G,28,True,'↑ RATE')+T(500,470,'volume targeting: ↑ target volume · check the tube first',K,22)
     +box(500,560,760,100,'Sudden drop? DOPE first',OR,28,True,'Displaced · Obstructed · Pneumothorax · Equipment'),
     box(210,100,320,90,'CO₂ 8.2',R,32,True,'HIGH')+box(500,100,240,90,'O₂ 5.8',R,32,True,'LOW')+box(800,100,320,90,'Chest',R,30,True,'poor movement')+f'<rect x="630" y="45" width="340" height="110" rx="18" fill="none" stroke="{Y}" stroke-width="7"/>'+ln(500,150,500,250,G)
     +box(500,310,460,100,'↑ PIP',G,44)+T(500,420,'bigger breaths → CO₂ down',G,24)+T(500,455,'higher mean airway pressure → O₂ up',G,24)+T(500,540,'↑ rate alone: mainly CO₂ · ↑ FiO₂ alone: CO₂ stays high',GR,22),
     ''.join(box(260,80+i*125,420,92,a,c,26,True,b) for i,(a,b,c) in enumerate([('Blood gas','pH → CO₂ → HCO₃',B),('Prolonged jaundice','conjugated (>25 = refer)',OR),('Anaemia','MCV',R),('Low calcium','phosphate + PTH',P),('Collapse','ECG',K)]))
     +box(740,250,400,230,'',R,26,False)+T(740,180,'Low CO₂ + high anion',R,26)+T(740,220,'gap acidosis (mixed)',R,26)+T(740,262,'+ fever, fast breathing',R,26)+T(740,320,'= ASPIRIN',R,36)]
st1=[dict(i='c',tag=t,o=o,t=c,n=n) for (t,c,n),o in zip(V1,V1S)]
assert len(V1S)==len(V1),(len(V1S),len(V1))
build('decide','Find the deciding number','Data interpretation · your SEPT 2025 doubts · Claude explanation, board-checked',CAN,st1,V1K[0],CRC,{f's{len(V1)+1:02d}':V1K[1]})
# ---------- V2
E='/home/user/tv-backgrounds/akp-galaxy/ecg/'
def ei(k,w,h): return {'path':E+k+'.jpg','src':k+'.jpg','w':w,'h':h}
I2={'c':{'path':SC+'/anat2/conduction.png','src':'conduction.png','w':1280,'h':958},'cv':CAN['c'],
    'wpw':ei('wpw',2048,1346),'hcm':ei('hcm',2200,1058),'bru':ei('brugada',1800,1206),'avsd':ei('rbbb_lad',2860,850),'chb':ei('chb',2200,1070)}
for k in list(I2):
    if k not in('c','cv') and I2[k]['src']!=k+'.jpg': pass
A=lambda s,x,y,c=R,fs=34:tx(x,y,s,c,fs)
def BN(t,W,c=R,f=60):
    w=min(W-40,int(len(t)*f*0.56+40));return f'<rect x="{W/2-w/2}" y="10" width="{w}" height="{f*1.5}" rx="12" fill="{c}"/><text x="{W/2}" y="{10+f*1.05}" fill="#fff" font-size="{f}" font-weight="800" text-anchor="middle" style="stroke:none">{t}</text>'
V2S=[('cv',box(500,80,600,90,'Collapse + RED FLAG → ECG',R,34)+''.join(box(500,200+i*95,760,76,t,K,24,False) for i,t in enumerate(['during exercise · swimming · sudden noise','family sudden death under 40','new murmur · baby: recurrent pale, floppy events','simple faint standing + warning = reflex syncope']))),
 ('c',ring(405,380,34,R)+ring(552,507,30,R)+ar('M410 400 C460 450 500 480 535 500',OR,10)+ar('M575 530 C600 600 640 680 700 740',OR,10)+A('SA node → P',250,330)+A('AV node → PR',820,470,OR)+A('bundles → QRS',780,820,B)+A('QT = fire + recover',640,920,K,30)),
 ('cv',''),('cv',''),('cv',''),
 ('wpw',BN('short PR + delta wave',2048,R,70)),
 ('hcm',BN('huge voltages · deep T inversion',2200,R,70)),
 ('bru',BN('coved ST ↑ in V1–V2',1800,R,70)),
 ('cv',box(500,90,560,90,'Exercise / emotion collapse',R,30)+box(500,230,560,90,'resting ECG NORMAL',G,30)+ln(500,280,500,350,B)+box(500,410,560,90,'EXERCISE TEST',B,32,True,'bidirectional VT = CPVT')+T(500,540,'beta-blocker',K,28)),
 ('avsd',BN('rSR′ V1 + LEFT axis = primum (AVSD)',2860,R,64)),
 ('chb',BN('P waves and QRS not linked · slow QRS',2200,R,64))]
# long QT drawn strip on canvas (normal vs long)
def strip(y,qt,lab,c):
    x=80;d=f'M{x} {y}';pts=[]
    for b in range(2):
        b0=x+b*420;d+=f' L{b0+40} {y} q15 -25 30 0 L{b0+110} {y} l10 15 l12 -120 l12 140 l10 -35 L{b0+170} {y} L{b0+170+qt*0.55} {y} q35 -60 70 0 L{b0+420} {y}'
    s=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="5"/>'
    s+=f'<line x1="{x+112}" y1="{y+40}" x2="{x+240+qt*0.55}" y2="{y+40}" stroke="{c}" stroke-width="4"/>'+T(x+176+qt*0.27,y+70,f'QT',c,22)+T(940,y-80,lab,c,24,'end')
    return s
GRIDBG='<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0 L0 0 0 20" fill="none" stroke="#f4b6b6" stroke-width="1"/></pattern></defs><rect x="40" y="40" width="920" height="620" fill="url(#g)"/>'
V2S[2]=('cv',GRIDBG+strip(230,60,'normal QTc',G)+strip(520,200,'LONG QTc (>460; ≥480 likely)',R)+T(500,640,'drawn strip, not to scale',GR,18))
V2S[3]=('cv',box(500,80,700,80,'Long QT: manage',R,32)+''.join(box(500,190+i*100,760,80,t,c,26,True) for i,(t,c) in enumerate([('Avoid QT drugs: macrolides, ondansetron',OR),('Correct low K · Mg · Ca',B),('Beta-blocker',G),('Torsades → IV magnesium',R),('ECG the family',P)])))
V2S[4]=('cv',box(260,110,420,100,'3 y, collapsed running',K,26,False,'QTc 520 ms')+box(740,110,420,100,'2 months, recurrent',K,26,False,'pale + floppy, bloods normal')+ln(260,170,260,260,R)+ln(740,170,740,260,R)+box(260,320,400,90,'LONG QT',R,34)+box(740,320,400,90,'12-lead ECG',R,34)+T(500,500,'recurrent = not low-risk BRUE',K,26))
st2=[dict(i=i,tag=t,o=o,t=c,n=n) for (t,c,n),(i,o) in zip(V2,V2S)]
assert len(V2S)==len(V2)
ECRED=('Conduction system: “Conduction system of the heart” by Madhero88, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, via Wikimedia Commons (unchanged; labels added). '
       'ECGs: your recall ECG pages (WPW: AKP Sept 2022 recall; HCM: DTA class recall; partial AVSD: AKP May 2023 recall; complete heart block: AKP Sept 2022 recall) and Royal Children’s Hospital Melbourne, Basic paediatric ECG interpretation (2023) for Brugada. Long QT strip drawn, not to scale.')
build('ecgcollapse','ECG + collapse','Cardiology / ECGs · your SEPT 2025 misses · Claude explanation, board-checked',{k:I2[k] for k in I2},st2,V2K[0],ECRED,{f's{len(V2)+1:02d}':V2K[1]})
# ---------- V3
U={'path':SC+'/anat2/u_Urinary_system.svg.png','src':'urinary.png','w':960,'h':1261}
exec(open(SC+'/rx/mk_scan.py').read().split('OR=')[0].split('UCRED=')[1].split('\n',1)[1])
I3={'cv':CAN['c'],'c':I2['c'],'u':U}
LAD=lambda hi:''.join(box(500,140+i*170,720,120,t,c,30,i==hi,s) for i,(t,s,c) in enumerate([('1 · Treat the threat','airway, breathing, circulation, glucose, antibiotics',R),('2 · The deciding test','the one result that changes the plan',B),('3 · Definitive treatment','once safe and diagnosed',G)]))
V3S=[('cv',LAD(-1)+ar('M900 120 L900 520',B,6)),
 ('u',HIDE+chip(480,60,'OVERLOADED, not shocked',R)+chip(480,1020,'IV furosemide + restrict fluid/salt',G,24)+chip(480,1150,'NO fluid bolus',R)),
 ('cv',box(500,80,640,90,'Focal seizure + still drowsy',R,30)+ln(500,130,500,200,B)+box(500,250,520,90,'CT HEAD',B,40)+T(500,340,'cranial ultrasound misses subdural + posterior blood',K,22)+box(500,450,640,90,'NO LP yet',R,32,True,'drowsy or focal: even if CT normal')),
 ('cv',box(500,80,700,90,'Papilloedema + MRI/MRV normal',K,28,False)+ln(500,130,500,200,G)+box(500,250,640,100,'LP + opening pressure',G,34,True,'lying on her side')+ln(500,305,500,370,G)+box(500,420,640,90,'high pressure, normal CSF = IIH',B,28)+T(500,560,'scan first, THEN LP',K,30)),
 ('cv',box(500,80,700,90,'Drowsy · bulging fontanelle · pale',R,28)+ln(500,130,500,200,B)+box(500,250,520,90,'CT within 1 hour',B,36)+box(500,380,640,90,'clotting: long PT = late VKDB',OR,28,True,'→ IV vitamin K now')+T(500,500,'abuse? skeletal survey, eyes, MRI when stable',K,24)),
 ('c',ring(552,507,30,R)+ring(405,380,34,R)+A('collapse / recurrent BRUE',640,120,R,44)+A('→ 12-lead ECG',640,900,B,50)),
 ('u',HIDE+chip(480,60,'single kidney: prevent scarring',B,24)+chip(480,1020,'NICE: trimethoprim / nitrofurantoin first',R,22)+chip(480,1150,'your Q: TMP-resistant → cefalexin',G,24)),
 ('cv',box(500,80,560,90,'Full care order',K,32,False)+ln(500,130,500,190,B)+box(500,240,620,90,'Local authority',B,34,True,'consent via social worker')+box(500,390,620,80,'Kinship carer: no PR',R,26,True,'unless a court gives it')+T(500,520,'court = last resort · no consent only in an emergency',K,22)),
 ('cv',box(260,120,420,100,'Low glucose',R,32,True,'screen at the time')+ln(260,175,260,260,G)+box(260,320,420,90,'then treat',G,32,True,'never delay')+box(740,120,420,100,'Meningococcal?',R,32,True,'sepsis')+ln(740,175,740,260,G)+box(740,320,420,90,'antibiotics FIRST',G,30,True,'LP can wait'))]
UCRED='Urinary system: “Urinary system” (Wikimedia Commons, CC BY-SA 3.0; see the file page for the author); number labels covered, words added. Conduction system: Madhero88, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, via Wikimedia Commons. Ladders and flow diagrams drawn for this explainer.'
st3=[dict(i=i,tag=t,o=o,t=c,n=n) for (t,c,n),(i,o) in zip(V3,V3S)]
assert len(V3S)==len(V3)
build('nextstep','What’s the next step?','Clinical reasoning · your SEPT 2025 misses · Claude explanation, board-checked',I3,st3,V3K[0],UCRED,{f's{len(V3)+1:02d}':V3K[1]})
print('built')
