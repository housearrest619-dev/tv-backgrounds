import sys;sys.path.insert(0,"/tmp/claude-0/s/498530263443/scratchpad/rx")
from endo_common import *
IMG=CAN|PIT
X=lambda a:90+a*38
def Y(a,c): return 575-(100+a*22+c*34-0.2*a*a)
def curve(c,col='#9aa3b5',w=3,a0=0,a1=16):
    pts=' '.join(f'{X(a/4):.0f},{Y(a/4,c):.0f}' for a in range(int(a0*4),int(a1*4)+1));return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def path(fn,col,a0=0,a1=16):
    pts=' '.join(f'{X(a/4):.0f},{Y(a/4,fn(a/4)):.0f}' for a in range(int(a0*4),int(a1*4)+1));return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
CH=(''.join(curve(c) for c in (-2.67,-2,0,2,2.67))+tx(X(16)+8,Y(16,2.67),'99.6th','#777',15,'start')+tx(X(16)+8,Y(16,0),'50th','#777',15,'start')+tx(X(16)+8,Y(16,-2.67)+6,'0.4th','#777',15,'start')
    +f'<line x1="90" y1="590" x2="{X(16)}" y2="590" stroke="#555" stroke-width="3"/>'+''.join(tx(X(a),612,str(a),'#555',16) for a in (0,2,4,6,8,10,12,14,16))+tx(X(8),600-560,'','#555'))
def lab(t,c): return tx(380,45,t,c,30)
def bub(x,y,lines,c,fs=22):
    w=max(len(l) for l in lines)*fs*0.55+30;h=len(lines)*(fs+8)+18
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="12" fill="#fff" stroke="{c}" stroke-width="4"/>'+''.join(tx(x+w/2,y+fs+8+k*(fs+8),l,c if k==0 else K,fs) for k,l in enumerate(lines))
FAM=path(lambda a:-2.3,B)
CON=path(lambda a:-0.3-1.8*min(a,3)/3+(1.6*max(0,a-13)/3 if a>13 else 0),P)
GHD=path(lambda a:-0.7 if a<2 else -0.7-1.97*min(a-2,4.5)/4.5,R,0,9)
ST=[
 ('p','What drives growth',ring(330,232,34,B,'anterior pituitary: growth hormone',-20,80),
  '<b>Growth drivers:</b> <b>nutrition</b> in infancy, <b>growth hormone</b> in childhood, GH + <b>sex hormones</b> in puberty. Normal childhood velocity about <b>5–7 cm a year</b>. The key question: <b>is the growth rate normal?</b>',
  "What drives growth: nutrition in infancy, growth hormone from the anterior pituitary in childhood, and growth hormone with sex hormones in puberty. A normal child grows about 5 to 7 centimetres a year in mid-childhood. For any short child, the key question is: is the growth rate normal, or has it slowed?"),
 ('c','Familial short stature',lab('Familial short stature',B)+CH+FAM+bub(330,390,['Short parents','follows a low centile','normal speed · bone age normal'],B),
  '<b>Familial short stature:</b> short parents; grows <b>along</b> a low centile at a <b>normal speed</b>; bone age <b>normal</b>; fits the mid-parental range. Normal.',
  "Familial short stature. The parents are short, and the child grows along a low centile at a normal speed. Bone age matches the real age, and the height fits the mid-parental range. This is normal."),
 ('c','Constitutional delay',lab('Constitutional delay',P)+CH+CON+bub(300,400,['Drifts down, then runs parallel','late puberty, late catch-up','bone age DELAYED · family history'],P),
  '<b>Constitutional delay:</b> drifts down early, then grows <b>parallel</b> at a normal speed; <b>bone age delayed</b>; <b>late puberty</b> with late catch-up; often a parent was a late developer. Normal adult height.',
  "Constitutional delay of growth and puberty. The child drifts down in early childhood, then grows parallel to the centiles at a normal speed. Bone age is delayed, puberty comes late, and the growth catches up late. Often a parent was a late developer. Adult height is normal."),
 ('c','Crossing down = abnormal',lab('Crossing centiles DOWN',R)+CH+GHD+bub(360,260,['Growth has SLOWED','abnormal after infancy'],R,26)+bub(360,400,['weight kept (chubby) → endocrine','weight falls first → gut, illness'],K,20),
  '<b>After infancy, crossing down centiles = abnormal until proven otherwise.</b> Growth has <b>slowed</b>. Weight <b>kept</b> (chubby) → <b>endocrine</b> (GH deficiency, hypothyroidism, Cushing). Weight <b>falls first</b> → nutrition or chronic illness (coeliac, Crohn, kidney).',
  "After infancy, crossing down the centiles is abnormal until proven otherwise: growth has slowed. Then look at the weight. If weight is kept and the child is chubby, think endocrine: growth hormone deficiency, hypothyroidism or Cushing syndrome. If weight falls first, think nutrition or chronic illness: coeliac disease, Crohn disease or kidney disease."),
 ('c','GH deficiency clues',lab('Growth hormone deficiency',R)+card(20,90,720,R,['Slow growth · chubby · bone age delayed'],26,False)+card(20,180,720,P,['Midface hypoplasia ("doll face")','newborn: low glucose, micropenis'],26)+card(20,320,720,B,['Craniopharyngioma: headache,','visual fields, diabetes insipidus'],26)+card(20,460,720,G,['IGF-1 · 2 GH stimulation tests · MRI'],26,False),
  '<b>GH deficiency:</b> slow growth, <b>chubby</b>, delayed bone age, <b>midface hypoplasia</b>. Newborn: <b>hypoglycaemia</b>, micropenis. Look for <b>craniopharyngioma</b> (headache, visual field loss, DI). Test: <b>IGF-1</b>, <b>two GH stimulation tests</b>, pituitary <b>MRI</b> and other pituitary hormones. Treat: daily <b>somatropin</b> (NICE TA188).',
  "Growth hormone deficiency: slow growth, a chubby build, delayed bone age and midface hypoplasia. In a newborn: hypoglycaemia and a micropenis. Always think of a craniopharyngioma: headache, visual field loss and diabetes insipidus. The tests are IGF-1, two growth hormone stimulation tests, an MRI of the pituitary, and the other pituitary hormones. Treatment is daily growth hormone, somatropin, under NICE guidance."),
 ('c','Other causes',lab('Other causes not to miss',K)+card(20,90,720,B,['Hypothyroidism → check TFTs'],28,False)+card(20,180,720,P,['ANY short girl → karyotype (Turner)'],28,False)+card(20,270,720,R,['Short AND obese → Cushing','(simple obesity makes you TALL)'],28)+card(20,420,720,G,['Short limbs → skeletal dysplasia'],28,False),
  '<b>Don\'t miss:</b> <b>hypothyroidism</b> (check TFTs). <b>Any short girl → karyotype</b> for Turner. <b>Short and obese → Cushing</b> (simple obesity makes children tall). Short limbs → skeletal dysplasia.',
  "Other causes not to miss. Hypothyroidism: check thyroid function. Any unexplained short girl needs a karyotype for Turner syndrome. A child who is short and obese: think Cushing syndrome, because simple obesity usually makes children tall. Short limbs: a skeletal dysplasia such as achondroplasia."),
 ('c','Your MAY\'25 question',lab('MAY\'25 P2 Q13',R)+CH+GHD+bub(320,250,['25th → 0.4th','same clothes · sister taller','chubby · midface hypoplasia'],R,22)+bub(380,440,['= GH deficiency'],R,30),
  '<b>Your MAY\'25 question:</b> crossed from the 25th to the 0.4th centile in 2 years, same clothes, younger sister taller, <b>chubby</b>, bone age delayed, <b>midface hypoplasia</b>, normal thyroid = <b>GH deficiency</b>. Not constitutional delay: that grows at a normal speed.',
  "Your May 2025 question. A 5-year-old crossed from the 25th to the 0.4th centile over 2 years, wore the same clothes, and his younger sister overtook him. He was chubby, with delayed bone age and midface hypoplasia: growth hormone deficiency. It was not constitutional delay, because in constitutional delay the child grows at a normal speed."),
]
CR=('Images: Gray’s Anatomy fig. 1180 (pituitary), public domain, via Wikimedia Commons; labels added on top. Growth curves are simplified teaching drawings, not real chart data; use the UK-WHO and UK 2–18 charts in practice.')
mk('gr','Short stature: is the growth SPEED normal?','Endocrinology · Book 2, 1.23 and 1.14 · Claude explanation, board-checked',IMG,ST,
 '<b>Normal speed, low centile</b> = familial (bone age normal) or constitutional delay (bone age delayed, late puberty).<br><b>Crossing DOWN after infancy</b> = abnormal until proven otherwise. Chubby = endocrine (GH deficiency, hypothyroid, Cushing); thin = gut or chronic illness.<br>Any unexplained short girl → karyotype. Short + obese → Cushing.',
 CR,"Remember. A short child growing at a normal speed along a low centile: familial short stature, or constitutional delay if bone age is delayed. After infancy, crossing down the centiles is abnormal until proven otherwise. Chubby points to an endocrine cause; thin points to nutrition or illness. Any unexplained short girl needs a karyotype.")
print('ok')
