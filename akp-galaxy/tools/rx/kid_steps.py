from lib import *
NEPH={'n':{'path':SC+'/anat2/nephron.png','src':'nephron.png','w':500,'h':797}}
NCRED='Image: “Kidney Nephron” artwork by Holly Fischer, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, via Wikimedia Commons. Labels and arrows are added on top; the image itself is unchanged.'
O='#e07a00'
def el(cx,cy,rx,ry,c=O,lab=None,lx=0,ly=0,fs=18,a='middle'):
    s=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="5"/>'
    return s+(tx(cx+lx,cy+ly,lab,c,fs,a) if lab else '')
PCT=lambda lab=None,**k: el(118,238,52,58,O,lab,**k)
DCT=lambda lab=None,**k: el(186,268,24,52,B,lab,**k)
CD=lambda lab=None,**k: el(240,520,30,230,B,lab,**k)
LOOP=lambda lab=None,**k: el(160,560,32,150,'#777',lab,**k)
def note(x,y,t,c=K,fs=17): return badge(t,x,y,c,fs=fs)
URINE=ar('M240 735 L240 790',Y,7)
def chip(x,y,t,c): return badge(t,x,y,c,w=min(240,len(t)*9+20),fs=15)
