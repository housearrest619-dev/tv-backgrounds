import sys;sys.path.insert(0,"/tmp/claude-0/s/498530263443/scratchpad/rx")
from endo_common import *
IMG=CAN|{'g':{'path':SC+'/vmur/chest.png','src':'chest.png','w':740,'h':560}}
def dot(x,y,c,r=16): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#fff" stroke-width="4"/>'
SIDE=badge("patient's RIGHT",120,30,K,w=200,fs=20)+badge("patient's LEFT",620,30,K,w=200,fs=20)+f'<line x1="336" y1="60" x2="336" y2="540" stroke="#555" stroke-width="3" stroke-dasharray="10 8"/>'+badge('breastbone',336,548,'#555',w=140,fs=18)
AO,PU,LL=(304,218),(376,218),(362,418)
ST=[
 ('g','Right and left',SIDE+tx(180,300,'you see their RIGHT',R,24)+tx(180,330,'on YOUR left',R,24)+ar('M180 345 L180 420',R,6),
  '<b>Right and left always mean the patient’s own sides.</b> Facing the child, their <b>right is on your left</b>. Easiest: use <b>your own chest</b>. It is laid out exactly like theirs.',
  "Right and left always mean the patient's own sides. When you face the child, their right side is on your left. The easy way: put your hand on your own chest. It is laid out exactly like theirs, so nothing is mirrored."),
 ('g','Spot 1: aortic',SIDE+dot(*AO,R)+badge('AORTIC',220,190,R,w=120,fs=20)+ar('M300 196 C292 150 300 110 318 70',R,7)+badge('→ NECK',230,95,R,w=120,fs=20),
  '<b>Spot 1. Patient’s RIGHT, top of the breastbone = aortic.</b> Aortic stenosis: ejection systolic, goes <b>up to the neck</b>. Click; thrill in the notch above the breastbone.',
  "Spot one. The patient's right side, at the top of the breastbone. This is the aortic area. Aortic stenosis gives an ejection systolic murmur that travels up to the neck. There may be a click, and a thrill in the notch above the breastbone."),
 ('g','Spot 2: pulmonary',SIDE+dot(*AO,R,10)+dot(*PU,B)+badge('PULMONARY',470,190,B,w=160,fs=20)+badge('→ BACK',470,260,B,w=120,fs=20),
  '<b>Spot 2. Patient’s LEFT, top of the breastbone = pulmonary.</b> Pulmonary stenosis: ejection systolic, goes <b>to the back</b>. Memory: <b>A is Right, P is Left.</b>',
  "Spot two. The patient's left side, at the top of the breastbone. This is the pulmonary area. Pulmonary stenosis gives an ejection systolic murmur that travels to the back. Remember: A is right, P is left."),
 ('g','Spot 3: lower left',SIDE+dot(*AO,R,10)+dot(*PU,B,10)+dot(*LL,P)+badge('HARSH = VSD',540,400,P,w=180,fs=20)+badge("MUSICAL = Still's",540,450,G,w=210,fs=20),
  '<b>Spot 3. Patient’s LEFT, bottom of the breastbone.</b> <b>Harsh</b>, all through systole (pansystolic) = <b>VSD</b>. <b>Soft, musical</b>, short = <b>Still’s</b> (innocent, age about 2 to 7).',
  "Spot three. The patient's left side, at the bottom of the breastbone. A harsh murmur all through systole is a ventricular septal defect. A soft, short, musical murmur is Still's murmur, which is innocent, typically at age two to seven."),
 ('g','The flip: lie down',SIDE+dot(*LL,G)+badge("Still's: LOUDER",540,450,G,w=200,fs=20)+dot(180,200,'#e07a00')+badge('venous hum: GONE',180,150,'#e07a00',w=210,fs=20),
  '<b>Lie the child down.</b> <b>Still’s gets LOUDER.</b> The <b>venous hum</b> (soft continuous hum under the clavicle, usually the right) <b>goes</b>. A continuous murmur that does NOT change = <b>PDA</b>.',
  "Now the flip. Lie the child down. Still's murmur gets louder. The venous hum, a soft continuous hum under the collarbone, usually on the right, disappears. Turning the head or pressing on the neck vein also stops it. A continuous murmur that does not change with position is a patent ductus arteriosus."),
]
CR=('Image: Gray’s Anatomy (1918) fig. 1219, public domain, via Wikimedia Commons; cropped to the chest. Spots, labels and arrows are added on top. '
    'Content: RCPCH AKP curriculum (cardiology).')
mk('mur3','Murmurs in 3 spots: right and left made easy','Cardiology · murmur sites and innocent murmurs · card misses 17 Dec · Claude explanation, board-checked',IMG,ST,
 '<b>Right and left = the patient’s own</b> (use your own chest).<br><b>Right top</b> of breastbone = <b>aortic</b> → neck.<br><b>Left top</b> = <b>pulmonary</b> → back. <b>A is Right, P is Left.</b><br><b>Left bottom</b>: harsh = <b>VSD</b>; musical = <b>Still’s</b>.<br>Lie down: <b>Still’s louder, hum gone</b>. Continuous and no change = <b>PDA</b>.',
 CR,"Remember. Use your own chest. Right top: aortic, to the neck. Left top: pulmonary, to the back. Left bottom: harsh is V S D, musical is Still's. Lie down: Still's louder, hum gone.")
print('ok')
