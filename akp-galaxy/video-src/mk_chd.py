import sys;sys.path.insert(0,'/tmp/claude-0/s/498530263443/scratchpad/rx')
from lib import *
V=SC+'/vchd/img/'
IMG=HEART|{'tc':{'path':V+'tof_cxr.png','src':'tof_cxr.png','w':512,'h':408},
 'ee':{'path':V+'eb_echo.png','src':'eb_echo.png','w':512,'h':350},
 'ec':{'path':V+'eb_combo.png','src':'eb_combo.png','w':1100,'h':600},
 'tx':{'path':V+'ta_cxr.png','src':'ta_cxr.png','w':512,'h':275}}
def T(x,y,t,c=K,fs=24): return tx(x,y,t,c,fs)
TOF=(ring(398,470,18,Y)+T(470,520,'VSD',Y)+ring(306,366,20,R)+T(150,370,'narrow outflow',R)
     +ar('M350 480 C372 400 352 260 338 160',B,8)+T(470,95,'aorta over the hole',B)+T(330,600,'thick right ventricle',P))
EBS=(f'<path d="M205 445 L285 430" stroke="#777" stroke-width="6" stroke-dasharray="10 6"/>'+T(150,392,'normal level','#555',20)
     +f'<path d="M265 560 L355 540" stroke="{R}" stroke-width="8"/>'+T(310,600,'valve pushed DOWN',R)
     +hl('M210 450 L290 432 L350 535 L262 556 Z',Y)+T(150,520,'"atrialised" RV',Y,22)
     +T(170,250,'HUGE right atrium',B,24)+ring(300,290,16,Y)+ar('M262 300 L372 280',B,7)+T(440,330,'blue blood → left',B,20))
TRU=(hl('M300 70 C300 130 300 190 330 230 C360 190 380 130 380 70 Z',P)+T(470,60,'ONE trunk',P,26)
     +ar('M350 110 C420 60 500 100 560 150',P,7)+T(560,195,'→ lungs (flooded)',P,20)+ar('M330 100 C320 40 300 20 280 15',P,7)+T(160,40,'→ body',P,22)
     +ring(398,470,18,Y)+T(470,520,'big VSD',Y))
ST=[
 ('h','Three cyanotic hearts','',
  '<b>Fallot, Ebstein, truncus.</b> Ask 2 X-ray questions: <b>how big is the heart?</b> <b>Lungs dark (too little blood) or white (too much)?</b> Then add the murmur.',
  "Three cyanotic hearts the exam loves: tetralogy of Fallot, Ebstein anomaly, and truncus arteriosus. Tell them apart with two questions on the chest X-ray. How big is the heart? And are the lungs dark, with too little blood, or white, with too much? Then add the murmur."),
 ('h','Fallot: 4 parts',TOF,
  '<b>Tetralogy of Fallot.</b> 1) <b>Narrow pulmonary outflow</b> 2) <b>VSD</b> 3) <b>aorta over the hole</b> 4) <b>thick right ventricle</b>. Blue blood crosses into the aorta; little blood reaches the lungs.',
  "Tetralogy of Fallot has four parts: a narrow pulmonary outflow, a ventricular septal defect, an aorta that sits over the hole, and a thick right ventricle. Blue blood from the right ventricle crosses the hole into the aorta, so saturations fall, and little blood reaches the lungs."),
 ('tc','Fallot X-ray: the boot','',
  '<b>Fallot X-ray:</b> <b>normal-sized</b> heart, <b>boot-shaped</b> (apex lifted by the thick RV, empty pulmonary bay), <b>dark lungs</b>. Murmur: <b>ejection systolic, upper left sternal edge</b>, single S2. Sats in low 90s look pink: <b>trust the oximeter</b>. Watch for <b>tet spells</b>.',
  "On the X-ray: a normal-sized heart with a boot shape. The thick right ventricle lifts the apex, and the pulmonary artery bay is empty. The lungs are dark, because little blood reaches them. The murmur is ejection systolic at the upper left sternal edge, from the narrow outflow, with a single second sound. Saturations in the low 90s are easy to miss by eye, because visible cyanosis usually appears only below about 85 percent. The pulse oximeter, under 95 percent, finds it. If the outflow narrowing is mild, saturations can be near normal: the pink tet. Watch for hypercyanotic spells."),
 ('h','Ebstein: valve pushed down',EBS,
  '<b>Ebstein anomaly.</b> Tricuspid valve <b>pushed down</b> into the RV. Top of the RV becomes atrium: <b>huge right atrium</b>. Valve <b>leaks</b> (TR): <b>pansystolic, lower left sternal edge</b>. Blue blood crosses the atrial hole → cyanosis. Association: <b>maternal lithium</b>.',
  "Ebstein anomaly. The tricuspid valve is pushed down into the right ventricle. The top part of the ventricle becomes part of the atrium, so the right atrium is huge. The valve leaks, giving tricuspid regurgitation: a pansystolic murmur at the lower left sternal edge. Blue blood crosses a hole between the atria, from right to left, so the baby is cyanosed. Maternal lithium in pregnancy is a known association."),
 ('ee','Ebstein echo','',
  '<b>Echo, four-chamber view:</b> the <b>septal leaflet (STL)</b> of the tricuspid valve sits far <b>lower</b> than the mitral leaflet (AML). Here: <b>2.3 cm</b> displaced, with a <b>massive right atrium (RA)</b>.',
  "On echo, in the four-chamber view, the septal leaflet of the tricuspid valve sits much lower, towards the apex, than the mitral valve. Here it is displaced 2.3 centimetres, with a massive right atrium."),
 ('ec','Ebstein X-ray and ECG','',
  '<b>X-ray:</b> big heart from the right atrium; in a severe newborn, <b>massive "wall-to-wall", box-shaped heart</b> with <b>dark lungs</b>. <b>ECG:</b> <b>tall "Himalayan" P waves</b>, RBBB; look for <b>WPW</b>.',
  "On the X-ray the heart is enlarged, mainly from the right atrium. In a severely affected newborn it is massive: a wall-to-wall, box-shaped heart, with dark lungs. On the E C G, look for tall Himalayan P waves from the big right atrium, right bundle branch block, and sometimes Wolff-Parkinson-White."),
 ('h','Truncus: one artery',TRU,
  '<b>Truncus arteriosus.</b> <b>One</b> great artery over a <b>big VSD</b> feeds body, lungs and coronaries. Lungs <b>flooded</b> → <b>heart failure</b> in the first weeks, mild cyanosis, <b>bounding pulses</b>, single S2. Association: <b>22q11 deletion (DiGeorge)</b>.',
  "Truncus arteriosus. Only one great artery leaves the heart, sitting over a big ventricular septal defect. It feeds the body, the lungs and the coronary arteries. The lungs are flooded with blood, so the baby develops heart failure in the first weeks, with mild cyanosis, bounding pulses and a single second sound. It is strongly associated with 22q11 deletion, DiGeorge syndrome."),
 ('tx','Truncus X-ray','',
  '<b>Truncus X-ray:</b> <b>big heart</b> and <b>white (plethoric) lungs</b>: too much lung blood flow. Compare <b>Fallot</b>: normal size, <b>dark</b> lungs.',
  "On the X-ray: a big heart and white, plethoric lungs, from too much blood flow to the lungs. Compare Fallot: a normal-sized heart with dark lungs."),
 ('h','Your MAY\'25 questions',ring(398,470,18,Y)+ring(306,366,20,R)+T(150,370,'P2 Q21: Fallot',R)+f'<path d="M265 560 L355 540" stroke="{R}" stroke-width="8"/>'+T(310,600,'P1 Q44: Ebstein',R),
  '<b>P1 Q44:</b> cyanosed newborn + <b>wall-to-wall heart</b> + pansystolic LLSE + big liver = <b>Ebstein</b>. <b>P2 Q21:</b> sats <b>91%</b> + ESM upper left + <b>normal-sized boot</b> + dark lungs = <b>Fallot</b>.',
  "Your May 2025 questions. Paper 1, question 44: a cyanosed newborn, a wall-to-wall heart, a pansystolic murmur at the lower left sternal edge and a big liver: Ebstein. Paper 2, question 21: saturations of 91 percent, an ejection murmur at the upper left sternal edge, and a normal-sized boot-shaped heart with dark lungs: Fallot."),
]
S=[dict(i=i,tag=t,o=o,t=c,n=n) for i,t,o,c,n in ST]
CR=(HCRED.replace('Normal heart; labels','Normal heart; defects are drawn as labels')+' X-rays, echo and ECG: Nakamura K, MedPix (MPX1882), <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND</a>; '
    'Kumar P et al., Cardiology Research 2017 (PMC5295571), CC BY; Khajali Z et al., Clinical Case Reports 2022 (PMC8905134), CC BY; McClenaghan L et al., Eur Heart J Case Rep 2023 (PMC10660375), CC BY; '
    'Amaewhule OU et al., Medicine 2025 (PMC11789882), CC BY. Clinical images are shown unchanged.')
build('chd','Ebstein, Fallot or truncus? Heart size and lung colour','Cardiology · MAY\'25 P1 Q44, P2 Q21 · Claude explanation, board-checked',IMG,S,
 '<b>Fallot:</b> normal-sized <b>boot</b>, <b>dark</b> lungs, ESM upper left, single S2, sats often under 95%.<br><b>Ebstein:</b> <b>huge box</b> heart, <b>dark</b> lungs, pansystolic LLSE (TR), Himalayan P, WPW, lithium.<br><b>Truncus:</b> <b>big</b> heart, <b>white</b> lungs, heart failure, bounding pulses, single S2, 22q11.',
 CR,{'s10':"Remember. Fallot: a normal-sized boot with dark lungs. Ebstein: a huge box-shaped heart with dark lungs and a leaking tricuspid valve. Truncus: a big heart with white lungs and heart failure. Heart size and lung colour decide it."})
print('ok')
