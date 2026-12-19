import sys;sys.path.insert(0,"/tmp/claude-0/s/498530263443/scratchpad/rx")
from endo_common import *
V=SC+'/vrsr/'
IMG=CAN|{'r':{'path':V+'rch.png','src':'rch.png','w':760,'h':583},'m':{'path':V+'may23.png','src':'may23.png','w':760,'h':620}}
def ln(d,c=K,w=6): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
RS=ln('M40 300 L150 300 L170 260 L190 300 L215 420 L240 300 L340 300')
M =ln('M420 300 L520 300 L540 250 L560 300 L580 360 L600 300 L625 170 L650 300 L740 300')
def thumb(x,y,up,c):  # arrow up or down
    return ar(f'M{x} {y+40} L{x} {y-40}' if up else f'M{x} {y-40} L{x} {y+40}',c,9)
ST=[
 ('c','Step 1: look at V1 only',title('Step 1: find V1. Is there an M?')+RS+M+tx(190,530,'ordinary: rS',K,28)+tx(580,530,'M = rSR′',G,28)
   +tx(170,245,'r',B,30)+tx(215,455,'S',R,30)+tx(540,235,'r',B,28)+tx(580,395,'S',R,28)+tx(625,155,'R′',G,32),
  '<b>rSR′ is just a shape</b> in V1: small bump up (<b>r</b>), dip down (<b>S</b>), second bigger bump up (<b>R′</b>) = an <b>M</b>. The M means the <b>right ventricle fires late</b>.',
  "Step one. Look at lead V one only. r S R prime is not a diagnosis. It is a shape: a small bump up, a dip down, then a second, bigger bump up. Together they make an M. An M in V one means the right ventricle is firing late."),
 ('r','A real one',ring(152,140,70,G,'M in V1',0,-80)+badge('V1 = M',600,120,G,w=130,fs=22)+badge('V6: wide S',600,420,B,w=160,fs=22),
  'Real tracing. <b>V1: the M.</b> V6: a broad S wave. That pair = <b>right bundle branch block</b>.',
  "Here is a real tracing. V one shows the M. V six shows a broad S wave at the end. That pair is right bundle branch block."),
 ('c','Step 2: narrow or wide?',title('Step 2: narrow or wide?')+ln('M60 300 L170 300 L185 260 L200 300 L215 350 L230 300 L250 190 L270 300 L340 300',G)+ln('M420 300 L500 300 L530 250 L560 300 L590 360 L620 300 L660 170 L700 300 L740 300',P)
   +card(60,400,290,G,['NARROW M','incomplete RBBB'],26)+card(420,400,300,P,['WIDE M','complete RBBB'],26),
  '<b>Narrow M = incomplete RBBB.</b> <b>Wide M = complete RBBB.</b> In both, look at the child and the axis next.',
  "Step two. Is the M narrow or wide? A narrow M is called incomplete right bundle branch block. A wide M is complete right bundle branch block. In both, look at the child and the axis next."),
 ('c','Step 3: who is the child?',title('Step 3: who is the child?')+card(40,110,320,G,['Well child','no murmur','→ normal variant'],28)+card(400,110,320,R,['Murmur +','fixed split S2','→ think ASD'],28),
  'An incomplete RBBB in a <b>well child with a normal heart exam</b> is usually a <b>normal variant</b>. With an <b>ejection murmur at the upper left sternal edge and fixed split S2</b>, think <b>atrial septal defect</b>.',
  "Step three. Look at the child, not just the paper. A narrow M in a well child with a normal heart examination is usually a normal variant. If there is a soft ejection murmur at the upper left sternal edge and a fixed split second sound, think atrial septal defect. Then you need step four to say which kind."),
 ('c','Step 4: two thumbs',title('Step 4: axis = lead I + lead II',K,30)
   +tx(130,150,'lead I',K,24)+tx(230,150,'lead II',K,24)+thumb(130,230,1,G)+thumb(230,230,1,G)+tx(180,320,'both UP = normal',G,24)
   +tx(470,150,'lead I',K,24)+tx(570,150,'lead II',K,24)+thumb(470,230,1,R)+thumb(570,230,0,R)+tx(520,320,'II DOWN = left (superior)',R,24)+tx(520,350,'"pointing away"',R,20)
   +tx(300,420,'lead I',K,24)+tx(400,420,'lead II',K,24)+thumb(300,500,0,B)+thumb(400,500,1,B)+tx(350,590,'I DOWN, II up = right',B,24),
  '<b>Use only lead I and lead II.</b> Each: QRS mostly up or mostly down? <b>Both up = normal.</b> <b>Lead I up, lead II down = left axis</b> (superior; "pointing away"). <b>Lead I down, lead II up = right axis</b> ("pointing towards"). Both down = extreme (northwest) axis, treat as superior.',
  "Step four. The axis, using Doctor Fatima's class method, always with the same two leads: lead one and lead two. For each, ask: is the Q R S mostly up or mostly down? Both up is normal. Lead one up and lead two down is left axis deviation, a superior axis: the two leads point away from each other. Lead one down and lead two up is right axis deviation: they point towards each other. If both are down, that is an extreme axis, and in practice treat it as superior. If lead one is about level, let lead two decide. Ignore every other axis trick."),
 ('c','Put it together',title('Step 5: M + axis')+card(40,110,330,G,['M + lead II UP','normal or right axis','= SECUNDUM ASD'],28)+card(390,110,330,R,['M + lead II DOWN','left (superior) axis','= PRIMUM'],28)
   +card(390,330,330,R,['(partial AVSD)','Down syndrome +','left axis = AVSD'],24)+tx(205,380,'"Secundum: II',G,26)+tx(205,415,'Stays Up"',G,26)+tx(205,470,'"Primum: II Plunges"',R,26),
  '<b>M + lead II up</b> (normal or right axis) = <b>secundum ASD</b>. <b>M + lead II down</b> (left, superior axis) = <b>primum ASD (partial AVSD)</b>. Down syndrome + left (superior) axis = <b>AVSD</b>.',
  "Step five. Put the M and the axis together. An M with lead two up, so a normal or right axis, is a secundum atrial septal defect. An M with lead two down, a left or superior axis, is a primum defect, a partial atrioventricular septal defect. In a child with Down syndrome, a left, superior axis means atrioventricular septal defect until proven otherwise."),
 ('m','Real recall: May 2023',badge('I: about level',95,100,K,w=170,fs=19)+badge('II: DOWN',95,300,R,w=150,fs=21)+thumb(95,380,0,R)+badge('V1: M',95,520,G,w=110,fs=22)+ring(318,516,60,G),
  '<b>AKP May 2023, recall scenario: 6-year-old with a murmur.</b> V1 = <b>M</b> (wide). Lead I about level, so <b>lead II decides: mostly down</b> = left (superior) axis. M + left axis = <b>partial AVSD (primum)</b>.',
  "Now a real recall, May twenty twenty-three. The recall scenario is a six-year-old with a murmur. V one shows the M, and it is wide. Lead one is about level, so lead two decides, and lead two is mostly down. That is a left, superior axis. M plus left axis gives partial atrioventricular septal defect, the primum type."),
 ('c','Two traps',title('Two traps')+card(40,100,330,B,['Tall single R in V1','no M','= RVH'],28)+card(390,100,330,B,['But in a newborn','tall R in V1 and right axis','are NORMAL'],24)
   +card(200,330,360,P,['W in V1 (mostly down, wide)','= LBBB, rare in children'],24),
  '<b>A single tall R in V1 with no M = right ventricular hypertrophy.</b> But in a <b>newborn</b>, a dominant R in V1 and a right axis are <b>normal</b>. A wide QRS pointing <b>down</b> in V1 = <b>LBBB</b> (rare in children, or after heart surgery).',
  "Two traps. First: a single tall R wave in V one, with no M, is right ventricular hypertrophy, not bundle branch block. But in a newborn, a dominant R in V one and a right axis are normal, because the right ventricle is still dominant. Second: a wide Q R S that points mostly down in V one is left bundle branch block, which is rare in children, or seen after heart surgery."),
]
CR=("ECGs: Royal Children's Hospital Melbourne, Basic paediatric ECG interpretation (2023); AKP May 2023 recall ECG (an adult recording reused in the recall), leads I, II and V1 cropped and stacked. "
    "Drawings are simple shapes, not real tracings. Axis method: Dr Fatima's class, always using lead II. Content: RCPCH AKP curriculum (cardiology).")
mk('rsr','rSR′, bundle branch block and axis: secundum or primum?','Cardiology · ECG · repeated misses · Claude explanation, board-checked',IMG,ST,
 '<b>1. V1: is there an M?</b> (rSR′ = right ventricle late)<br><b>2. Narrow</b> = incomplete RBBB · <b>wide</b> = RBBB<br><b>3. Well child</b> = normal variant · <b>murmur + fixed split S2</b> = ASD<br><b>4. Lead I + lead II</b> (Fatima’s method)<br><b>5. M + II up = secundum · M + II down = primum (partial AVSD)</b>',
 CR,"Remember. One: find the M in V one. Two: narrow or wide. Three: well child, or murmur and fixed split second sound. Four: lead one and lead two. Five: M with lead two up is secundum. M with lead two down is primum.")
print('ok')
