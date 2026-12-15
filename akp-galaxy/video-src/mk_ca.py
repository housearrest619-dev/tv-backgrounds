import sys;sys.path.insert(0,"/tmp/claude-0/s/498530263443/scratchpad/rx")
from endo_common import *
O='#e07a00'
IMG=CAN|NEPH|{'rc':{'path':E+'rk_clin.png','src':'rk_clin.png','w':358,'h':512},'rx':{'path':E+'rk_xr.png','src':'rk_xr.png','w':512,'h':307},
 'ah':{'path':E+'aho.png','src':'aho.png','w':512,'h':479},'ax':{'path':E+'aho_xr.png','src':'aho_xr.png','w':453,'h':512}}
ST=[
 ('c','Two hormones',title('Two hormones raise calcium')+card(40,100,320,R,['PTH','calcium UP','phosphate DOWN'])+card(400,100,320,B,['Vitamin D','calcium UP','phosphate UP'])+card(90,330,580,G,['Look at PHOSPHATE','to tell them apart'],32),
  '<b>Two hormones raise calcium.</b> <b>PTH</b>: calcium up, phosphate <b>down</b>. <b>Vitamin D</b>: calcium up, phosphate <b>up</b>. So <b>phosphate</b> tells you which one is failing.',
  "Two hormones raise calcium. Parathyroid hormone raises calcium and lowers phosphate. Vitamin D raises calcium and raises phosphate. So when calcium is low, look at the phosphate: it tells you which hormone is failing."),
 ('n','PTH on the kidney',PCT('phosphate OUT',ly=-75,fs=26)+DCT()+tx(330,330,'calcium BACK',B,26)+ar('M300 320 L215 285',B,6)+tx(330,140,'activates vitamin D',G,24),
  '<b>PTH works on the kidney:</b> keeps <b>calcium</b>, throws out <b>phosphate</b>, and switches on <b>vitamin D</b> (1-alpha-hydroxylation). Vitamin D works on the gut: absorbs calcium <b>and</b> phosphate.',
  "Parathyroid hormone works on the kidney. It keeps calcium, throws phosphate out into the urine, and switches on vitamin D. Vitamin D then works on the gut, absorbing calcium and phosphate."),
 ('c','The deciding number',title('Low calcium: read the phosphate')+card(20,90,720,G,['Phosphate LOW/normal + PTH + ALP HIGH','= vitamin D deficiency'],28)+card(20,240,720,R,['Phosphate HIGH + PTH LOW','= hypoparathyroidism'],28)+card(20,390,720,P,['Phosphate HIGH + PTH HIGH = pseudo','(first exclude renal failure)'],28),
  '<b>Low calcium? Read the phosphate.</b> Phosphate <b>low or normal</b>, PTH high, ALP high = <b>vitamin D deficiency</b>. Phosphate <b>high</b>, PTH low = <b>hypoparathyroidism</b>. Phosphate high, PTH <b>high</b> = <b>pseudohypoparathyroidism</b>, once <b>renal failure</b> is excluded (check creatinine).',
  "When calcium is low, read the phosphate. Phosphate low or normal, with high parathyroid hormone and high alkaline phosphatase: vitamin D deficiency. The parathyroid is working hard, dumping phosphate. Phosphate high with low parathyroid hormone: hypoparathyroidism. Phosphate high with high parathyroid hormone: first exclude kidney failure by checking creatinine, the commonest cause of this pattern. Then think pseudohypoparathyroidism, where the hormone is there but the body ignores it."),
 ('rc','Nutritional rickets','',
  '<b>Vitamin D deficiency.</b> Risk: <b>darker skin</b>, <b>exclusive breastfeeding</b> without drops, covered skin. Infants: <b>hypocalcaemic seizures</b>, tetany. Toddlers: <b>bowed legs</b>, wide wrists, rachitic rosary, late walking. UK: breastfed babies take <b>8.5–10 micrograms</b> vitamin D daily from birth to 1 year; age 1–4: 10 micrograms.',
  "Vitamin D deficiency. The risk factors are darker skin, exclusive breastfeeding without vitamin D drops, and covered skin. Young infants present with low calcium: seizures and tetany. Toddlers present with rickets: bowed legs, wide wrists, a rachitic rosary on the chest and late walking, as in this child. In the UK, breastfed babies should take 8.5 to 10 micrograms of vitamin D every day from birth to one year, and children aged one to four, 10 micrograms a day."),
 ('rx','Rickets on X-ray','',
  '<b>Rickets X-ray (A):</b> wrist growth plate <b>widened</b>, the metaphysis <b>cupped and frayed</b>. <b>(B)</b> after treatment: healing. Treat with <b>cholecalciferol</b>, plus adequate <b>calcium</b> for all (IV calcium for seizures).',
  "On the X-ray, in picture A, the growth plate at the wrist is widened and the end of the bone is cupped and frayed. Picture B shows healing after treatment. Treat nutritional rickets with cholecalciferol, and make sure every child gets enough calcium; intravenous calcium for seizures."),
 ('c','Hypoparathyroidism',title('No PTH: hypoparathyroidism')+card(20,90,720,R,['Calcium LOW · phosphate HIGH · PTH LOW'],28,False)+card(20,190,720,P,['DiGeorge (22q11): newborn seizures','+ heart defect + small thymus'],28)+card(20,350,720,B,['After thyroid surgery · autoimmune','LOW MAGNESIUM stops PTH working'],28),
  '<b>Hypoparathyroidism:</b> calcium low, phosphate <b>high</b>, PTH <b>low</b>. Causes: <b>DiGeorge (22q11)</b>, after thyroid surgery, autoimmune. <b>Low magnesium</b> stops PTH: always check it.',
  "Hypoparathyroidism: calcium low, phosphate high, and parathyroid hormone low. Causes: DiGeorge syndrome, 22q11 deletion, with newborn seizures, a heart defect and a small thymus; after thyroid surgery; and autoimmune disease. Low magnesium stops parathyroid hormone being released and working, so always check magnesium."),
 ('ah','Pseudo: the hormone is ignored','',
  '<b>Pseudohypoparathyroidism:</b> PTH is <b>high</b> but the body <b>ignores</b> it, so calcium low, phosphate high. The <b>Albright look</b>: short, <b>round face</b>, obesity, <b>short 4th and 5th fingers</b>, learning difficulty.',
  "Pseudohypoparathyroidism. Pseudo means the hormone is present, often high, but the body ignores it. So the bloods look like hypoparathyroidism, low calcium and high phosphate, but parathyroid hormone is high. The child has the Albright look: short, with a round face, obesity, short fourth and fifth fingers, and learning difficulty, as in this patient."),
 ('ax','Albright on imaging','',
  '<b>Hand X-ray:</b> short <b>4th and 5th metacarpals</b> (arrows). <b>CT:</b> calcified <b>basal ganglia</b>. <b>Pseudo-pseudo</b>hypoparathyroidism: the <b>same look</b> with <b>normal bloods</b>.',
  "On the hand X-rays, the fourth and fifth metacarpals are short, shown by the arrows. The CT shows calcification of the basal ganglia. Pseudo-pseudohypoparathyroidism has the same appearance, but the blood tests are normal."),
]
CR=('Images: “Kidney Nephron” by Holly Fischer, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, Wikimedia Commons (labels added on top). '
    'Thacher TD et al., Public Health Reviews 2016 (PMC5810111); Dursun F et al., J Clin Res Pediatr Endocrinol 2019 (PMC6398191); Noor S et al., Clinical Case Reports 2023 (PMC9842773); '
    'Tang Y et al., Medicine 2020 (PMC7249942); all <a href="https://creativecommons.org/licenses/by/4.0/">CC BY</a>, shown unchanged.')
mk('ca','Low calcium: vitamin D or parathyroid? Read the phosphate','Endocrinology · Book 2, 1.27 and 1.10 · Claude explanation, board-checked',IMG,ST,
 '<b>Low calcium + LOW phosphate</b> (PTH high, ALP high) = <b>vitamin D deficiency</b>.<br><b>Low calcium + HIGH phosphate + PTH low</b> = hypoparathyroidism (DiGeorge, check magnesium).<br><b>Low calcium + HIGH phosphate + PTH high</b> = pseudohypoparathyroidism (Albright look).<br>Rule: <b>phosphate low = vitamin D; phosphate high = PTH problem (exclude renal failure).</b>',
 CR,"Remember. Low calcium with low phosphate: vitamin D deficiency. Low calcium with high phosphate: a parathyroid problem. If parathyroid hormone is low, hypoparathyroidism. If it is high, pseudohypoparathyroidism, with the Albright look. Phosphate low means vitamin D; phosphate high means parathyroid, once kidney failure is excluded.")
print('ok')
