import json,re,os,shutil
SC='/tmp/claude-0/s/498530263443/scratchpad'
TPL=open(SC+'/tga/index.pre-flowfix.html').read()
B,R,P,Y,G,K='#2b4fd8','#d42a2a','#8a3fd1','#c98a00','#1a9e5a','#222'
def badge(lab,x,y,c=B,w=None,fs=19):
    w=w or max(70,len(lab)*11+18)
    return f'<g><rect x="{x-w/2:.0f}" y="{y-18}" width="{w}" height="34" rx="8" fill="{c}" stroke="#fff" stroke-width="3"/><text x="{x}" y="{y+6}" fill="#fff" font-size="{fs}" font-weight="800" text-anchor="middle" style="stroke:none">{lab}</text></g>'
def tx(x,y,t,c=K,fs=19,a='middle'): return f'<text x="{x}" y="{y}" fill="{c}" font-size="{fs}" font-weight="800" text-anchor="{a}">{t}</text>'
MK=''.join(f'<marker id="m{n}" markerWidth="5" markerHeight="5" refX="2.5" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5z" fill="{c}"/></marker>' for n,c in (('b',B),('r',R),('y',Y),('g',G),('p',P),('o','#e07a00')))
CM={B:'b',R:'r',Y:'y',G:'g',P:'p','#e07a00':'o'}
def ar(d,c=B,w=7,dash=None,cls=''):
    da=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{da} marker-end="url(#m{CM[c]})" opacity=".92" class="{cls}"/>'
def ring(x,y,r=16,c=Y,lab=None,lx=0,ly=-26):
    s=f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="6"/>'
    return s+(tx(x+lx,y+ly,lab,c,18) if lab else '')
def hl(d,c=Y): return f'<path d="{d}" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width="5"/>'
def build(name,title,meta,img,steps,key,credit,narr_extra=None):
    d=SC+'/rx/'+name;os.makedirs(d,exist_ok=True)
    for k,v in img.items(): shutil.copy(v['path'],d+'/'+v['src'])
    S=[{'i':s['i'],'tag':s['tag'],'t':s['t'],'o':'<defs>'+MK+'</defs>'+s['o']} for s in steps]
    h=TPL
    m=re.search(r'const S=(\[.*?\]);\n',h,re.S);h=h[:m.start(1)]+json.dumps(S)+h[m.end(1):]
    h=re.sub(r'const IMG=\{.*?\};','const IMG='+json.dumps({k:{'src':v['src'],'w':v['w'],'h':v['h']} for k,v in img.items()})+';',h)
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h)
    h=re.sub(r'<h1>.*?</h1>',f'<h1>{title}</h1>',h)
    h=re.sub(r'<div class="meta">.*?</div>',f'<div class="meta">{meta}</div>',h)
    h=re.sub(r'<div class="key">.*?</div>\n',f'<div class="key">{key}</div>\n',h,flags=re.S)
    h=re.sub(r'<div class="credit">.*?</div>',f'<div class="credit">{credit}</div>',h,flags=re.S)
    h=h.replace(".replace(/→/g,' leads to ')",".replace(/→/g,', ')")
    open(d+'/index.html','w').write(h)
    json.dump({f's{k+1:02d}':s['n'] for k,s in enumerate(steps)}|(narr_extra or {}),open(d+'/narr_override.json','w'),indent=1)
    return d
HEART={'h':{'path':SC+'/tga/heart.svg','src':'heart.svg','w':663,'h':651}}
HCRED='Image: “Diagram of the human heart (cropped)” by Wapcaplet and Yaddah, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons. Normal heart; labels, numbers and arrows are added on top, the image itself is unchanged.'
