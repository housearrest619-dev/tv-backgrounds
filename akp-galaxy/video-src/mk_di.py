import sys;sys.path.insert(0,'/tmp/claude-0/s/498530263443/scratchpad/rx')
from lib import *
from kid_steps import NEPH,NCRED,CD,URINE
O='#e07a00'
IMG={'p':{'path':SC+'/vdi/gray1180.png','src':'gray1180.png','w':672,'h':375},
     'm':{'path':SC+'/vchd/img/pit_mri.png','src':'pit_mri.png','w':512,'h':249}}|NEPH
def card(x,y,w,h,c,lines,fs=30):
    h=24+len(lines)*(fs+10)
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" fill-opacity=".93" stroke="{c}" stroke-width="4"/>'
    return s+''.join(tx(x+w/2,y+fs+12+k*(fs+10),t,c if k==0 else K,fs) for k,t in enumerate(lines))
ST=[
 ('p','ADH: where it comes from',
  ring(385,228,34,R,'posterior pituitary',0,75)+ar('M392 120 L388 190',R,6)+tx(470,100,'made in hypothalamus',R,26),
  '<b>Antidiuretic hormone (ADH, vasopressin).</b> Made in the <b>hypothalamus</b>, released from the <b>posterior pituitary</b>. One job: tell the kidney to <b>put water back</b>.',
  "Antidiuretic hormone, also called vasopressin, is made in the hypothalamus and released from the posterior pituitary, here. It has one job: telling the kidney to put water back into the blood."),
 ('n','Where it works',
  CD('collecting duct',lx=0,ly=-245,fs=26)+ar('M265 430 L330 430',B,6)+tx(410,410,'water',B,28)+tx(410,442,'back',B,28)+URINE,
  '<b>It works on the collecting duct.</b> With ADH: water goes back to the blood, urine is <b>concentrated</b>. Without it: <b>large volumes of dilute urine</b>.',
  "It works on the collecting duct. With the hormone, water goes back into the blood and the urine becomes concentrated. Without it, water pours out as large volumes of dilute urine."),
 ('n','Three causes of dilute polyuria',
  card(10,30,480,0,R,['1. Cranial DI','too little ADH'])+card(10,200,480,0,B,['2. Nephrogenic DI','kidney ignores ADH'])+card(10,370,480,0,G,['3. Polydipsia','drinks too much'])+URINE,
  '<b>Big volumes of dilute urine: 3 causes.</b> <b>Cranial DI</b>: too little ADH. <b>Nephrogenic DI</b>: kidney ignores ADH. <b>Primary polydipsia</b>: the child drinks too much. New names: AVP deficiency, AVP resistance.',
  "Large volumes of dilute urine have three causes. Cranial diabetes insipidus: the hypothalamus and pituitary do not make or release enough of the hormone. Nephrogenic diabetes insipidus: the hormone is there, but the kidney ignores it. Primary polydipsia: the child drinks too much, and the kidney is rightly getting rid of the extra water. You may also see the new names: arginine vasopressin deficiency, and arginine vasopressin resistance."),
 ('n','The deciding number: the BLOOD',
  card(10,30,480,0,R,['DI: water LOST','blood CONCENTRATED','osm over 295'])+card(10,240,480,0,G,['Polydipsia','blood DILUTED','osm low-normal'])+card(10,450,480,0,'#a06a00',['MAY\'25: 275','= low-normal']),
  '<b>The deciding number is in the blood.</b> DI: blood <b>concentrated</b> (osmolality high or high-normal; over 295 with dilute urine is diagnostic). Polydipsia: blood <b>diluted</b> (low-normal). Your MAY\'25 question: <b>275 = low-normal = polydipsia</b>.',
  "Both have dilute urine, so the deciding number is in the blood. In diabetes insipidus the child is losing water, so the blood is concentrated: serum osmolality high, above 295, and sodium may be above 145. In primary polydipsia the child is drinking too much, so the blood is diluted: osmolality low-normal. In your May 2025 question it was 275, with a range of 275 to 295. Low-normal: primary polydipsia."),
 ('n','Water deprivation test',
  card(10,20,480,0,K,['Stop water','stop at 3–5% wt loss'])+card(10,170,480,0,G,['Concentrates','= polydipsia'])+card(10,320,480,0,R,['Stays dilute','= DI'])+card(10,470,480,0,B,['+ desmopressin','works = CRANIAL','fails = NEPHROGENIC'],28),
  '<b>Water deprivation test.</b> Urine <b>concentrates</b> = polydipsia. Stays <b>dilute</b> = DI. Then <b>desmopressin</b>: concentrates = <b>cranial</b>; still dilute = <b>nephrogenic</b>.',
  "If the picture is unclear, do a water deprivation test, under close supervision, stopping if the child loses 3 to 5 percent of body weight, if sodium rises above 145 or osmolality above 300, or if the child becomes unwell. If the urine concentrates, it is primary polydipsia. If the urine stays dilute, it is diabetes insipidus. Then give desmopressin. If the urine now concentrates, it is cranial. If it still stays dilute, the kidney is not responding: nephrogenic."),
 ('m','Causes',
  '',
  '<b>Cranial causes:</b> craniopharyngioma, germinoma, head injury, surgery, meningitis, <b>Langerhans cell histiocytosis</b> (MRI: lost posterior pituitary bright spot, thick stalk). <b>Nephrogenic:</b> inherited, <b>lithium</b>, high calcium, low potassium.',
  "Cranial causes: craniopharyngioma, germinoma, head injury, pituitary surgery, meningitis, and Langerhans cell histiocytosis. On MRI, the normal bright spot of the posterior pituitary may be lost, and the stalk thickened, as in this patient with Langerhans cell histiocytosis. Nephrogenic causes: inherited forms, lithium, high calcium and low potassium."),
 ('n','The opposite: SIADH',
  CD('too much ADH',lx=0,ly=-245,fs=26)+ar('M265 430 L330 430',B,9)+tx(410,410,'too much',B,26)+tx(410,442,'water kept',B,26)+card(10,560,480,0,P,['concentrated urine','dilute blood, low Na'],28),
  '<b>The opposite: SIADH.</b> Too much ADH, too much water kept. <b>Concentrated urine, dilute blood, low sodium</b>, urine sodium stays high, child not dry. Causes: meningitis, encephalitis, pneumonia, head injury, carbamazepine, vincristine. Exclude hypothyroidism and adrenal insufficiency. Treat: <b>fluid restriction</b>.',
  "Now the opposite: the syndrome of inappropriate antidiuretic hormone secretion. Too much hormone, so too much water is kept. The urine is concentrated, the blood is diluted and the sodium is low, while urine sodium stays high and the child is neither dry nor oedematous. Causes: meningitis, encephalitis, pneumonia, head injury, ventilation, and drugs such as carbamazepine and vincristine. First exclude low thyroid and adrenal function. Treat with fluid restriction, and hypertonic saline if there are seizures or other severe symptoms, raising the sodium slowly."),
 ('n','Three patterns',
  card(10,20,480,0,R,['dilute urine','+ CONC. blood','= DI'],28)+card(10,270,480,0,G,['dilute urine','+ dilute blood','= polydipsia'],28)+card(10,520,480,0,P,['CONC. urine','+ dilute blood','= SIADH'],28),
  '<b>Three patterns.</b> Dilute urine + concentrated blood = <b>DI</b>. Dilute urine + diluted blood = <b>polydipsia</b>. Concentrated urine + diluted blood = <b>SIADH</b>.',
  "Three patterns to remember. Dilute urine with concentrated blood: diabetes insipidus. Dilute urine with diluted blood: drinking too much. Concentrated urine with diluted blood: S I A D H."),
]
S=[dict(i=i,tag=t,o=o,t=c,n=n) for i,t,o,c,n in ST]
CR=('Images: “Hypophysis cerebri” (Gray’s Anatomy, fig. 1180), public domain, via Wikimedia Commons. “Kidney Nephron” by Holly Fischer, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, via Wikimedia Commons. '
    'MRI: Gordon MS et al., Case Reports in Endocrinology 2016 (PMC5021458), <a href="https://creativecommons.org/licenses/by/4.0/">CC BY</a>. Labels and arrows are added on top; the images themselves are unchanged.')
build('di','Polyuria: DI, drinking too much, or SIADH?','Endocrinology · Book 2, 1.9 and 1.25 · Claude explanation, board-checked',IMG,S,
 '<b>Dilute urine + concentrated blood</b> (osmolality over 295) = diabetes insipidus.<br><b>Dilute urine + diluted blood</b> (low-normal) = primary polydipsia.<br><b>Concentrated urine + diluted blood</b> (low sodium) = SIADH.<br>Water deprivation, then desmopressin: concentrates = cranial; stays dilute = nephrogenic.',
 CR,{'s09':"Remember. Dilute urine with concentrated blood: diabetes insipidus. Dilute urine with diluted blood: primary polydipsia. Concentrated urine with diluted blood and low sodium: S I A D H. And in the water deprivation test, desmopressin works in cranial, not in nephrogenic."})
print('ok')
