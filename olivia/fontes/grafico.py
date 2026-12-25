"""Primitivas vetoriais compartilhadas pelo SVG e pelo PDF."""
import math
from html import escape as esc
from pathlib import Path
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

for nome,arq in [('V','Vera.ttf'),('B','VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(nome,str(Path(reportlab.__file__).parent/'fonts'/arq)))
W,H = 1160,540
INK='#112C37'
DARK='#102D37'
TEXT='#294450'
GRAY='#47616A'
MUTED='#56717A'
LINE='#C8D8D8'
BG='#F5F8F7'
WHITE='#FFFFFF'
TINT='#EBF2F1'
JADE='#006C5A'
MINT='#B0F5CC'
BLUE='#2651A2'
RUST='#974307'
PLUM='#664598'
RED='#A03139'
COL={'jade':(JADE,'#E0F6EB'),'blue':(BLUE,'#E7EEFF'),'ink':(INK,'#E6EDEE'),
     'amber':(RUST,'#FFF0D9'),'red':(RED,'#FFE9E6'),'plum':(PLUM,'#F0EAFD')}

def measure(t,s,b=0):
    return pdfmetrics.stringWidth(str(t),'B' if b else 'V',s)

def fitted(t,w,s,b=0):
    return min(s,s*w/max(1,measure(t,s,b)))

def wrap(t,w,s,b=0):
    lines=[]
    for p in str(t).splitlines():
        line=''
        for word in p.split():
            cand=(line+' '+word).strip()
            if line and measure(cand,s,b)>w:
                lines.append(line)
                line=word
            else:
                line=cand
        if line: lines.append(line)
    return lines

def f(x):
    return format(float(x),'.2f').rstrip('0').rstrip('.')

class Art:
    def __init__(self,pdf=None,w=W,h=H,ox=0,oy=0):
        self.p=pdf
        self.h=h
        self.w=w
        self.ox=ox
        self.oy=oy
        self.svg=[]
    def group(self,attr):
        self.svg.append('<g '+attr+'>')
    def end(self):
        self.svg.append('</g>')
    def render(self,title,descr,static=False):
        typ='img' if static else 'group'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'role="{typ}" aria-label="{esc(title,quote=True)}" font-family="Verdana,Arial,sans-serif">'
                f'<title>{esc(title)}</title><desc>{esc(descr)}</desc>'+''.join(self.svg)+'</svg>')
    def pen(self,fill,stroke,lw=1,dash=False):
        if self.p:
            if fill: self.p.setFillColor(HexColor(fill))
            if stroke: self.p.setStrokeColor(HexColor(stroke))
            self.p.setLineWidth(lw)
            self.p.setDash([6,5] if dash else [])
            self.p.setLineCap(1)
            self.p.setLineJoin(1)
        return (f'fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{f(lw)}"'
                +(' stroke-dasharray="6 5"' if dash else ''))
    def rect(self,x,y,w,h,fill=WHITE,stroke=None,r=0,lw=1,dash=False):
        attr=self.pen(fill,stroke,lw,dash)
        self.svg.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" {attr}/>')
        if self.p:self.p.roundRect(x+self.ox,self.h-y-h+self.oy,w,h,r,stroke=int(bool(stroke)),fill=int(bool(fill)))
    def circle(self,x,y,r,fill=WHITE,stroke=None,lw=1):
        attr=self.pen(fill,stroke,lw)
        self.svg.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {attr}/>')
        if self.p:self.p.circle(x+self.ox,self.h-y+self.oy,r,stroke=int(bool(stroke)),fill=int(bool(fill)))
    def poly(self,pts,stroke=GRAY,lw=2,fill=None,close=False,dash=False):
        attr=self.pen(fill,stroke,lw,dash)
        d=' '.join(f'{f(x)},{f(y)}' for x,y in pts)
        kind='polygon' if close else 'polyline'
        self.svg.append(f'<{kind} points="{d}" {attr} stroke-linecap="round" stroke-linejoin="round"/>')
        if self.p:
            p=self.p.beginPath()
            p.moveTo(self.ox+pts[0][0],self.h-pts[0][1]+self.oy)
            for x,y in pts[1:]:p.lineTo(x+self.ox,self.h-y+self.oy)
            if close:p.close()
            self.p.drawPath(p,stroke=int(bool(stroke)),fill=int(bool(fill)))
    def line(self,x,y,xx,yy,c=LINE,lw=1,dash=False):
        self.poly([(x,y),(xx,yy)],c,lw,dash=dash)
    def text(self,x,y,t,s=15,c=INK,b=0,align='start',w=None):
        t=str(t)
        if w:s=fitted(t,w,s,b)
        self.svg.append(f'<text x="{f(x)}" y="{f(y)}" font-size="{f(s)}" fill="{c}" font-weight="{700 if b else 400}" text-anchor="{align}">{esc(t)}</text>')
        if self.p:
            self.p.setFont('B' if b else 'V',s)
            self.p.setFillColor(HexColor(c))
            fn={'middle':self.p.drawCentredString,'start':self.p.drawString,'end':self.p.drawRightString}[align]
            fn(x+self.ox,self.h-y+self.oy,t)
    def lines(self,x,y,t,w,s=15,c=TEXT,b=0,lead=None,limit=0):
        a=wrap(t,w,s,b)
        if limit and len(a)>limit: raise ValueError(str((t,len(a),limit)))
        for l in a:
            self.text(x,y,l,s,c,b,w=w)
            y+=lead or s*1.38
        return y
    def badge(self,x,y,t,key='jade',s=12,wide=0):
        c,bg=COL[key]
        w=wide or measure(t,s,1)+24
        self.rect(x,y,w,26,bg,None,13)
        self.text(x+w/2,y+17,t,s,c,1,'middle',w-12)
        return w
    def logo(self,x,y,k=1):
        self.rect(x,y,40*k,40*k,JADE,None,12*k)
        self.circle(x+20*k,y+22*k,10*k,None,MINT,4*k)
        self.poly([(x+20*k,y+13*k),(x+25*k,y+6*k),(x+33*k,y+6*k),(x+28*k,y+13*k)],None,0,WHITE,True)
    def icon(self,x,y,n,c):
        def l(*pt):
            self.poly([(x+i,y+j) for i,j in pt],c,1.85)
        n=n%9
        if n==0:
            self.rect(x-9,y-7,18,13,None,c,3,1.7)
            l((-6,6),(-6,10),(0,6));l((-5,-2),(5,-2));l((-5,2),(1,2))
        elif n==1:
            l((-8,-6),(0,-9),(8,-6),(7,3),(0,10),(-7,3),(-8,-6));l((-3,0),(-1,3),(4,-3))
        elif n==2:
            self.circle(x-2,y-2,6.4,None,c,1.85)
            l((3,3),(9,9))
        elif n==3:
            l((-9,-4),(0,-9),(9,-4),(0,1),(-9,-4),(-9,5),(0,10),(9,5),(9,-4));l((0,1),(0,10))
        elif n==4:
            self.circle(x,y,9,None,c,1.8);l((0,-5),(0,0),(4,3))
        elif n==5:
            self.rect(x-7,y-9,14,18,None,c,2,1.7);l((-3,-4),(3,-4));l((-3,0),(3,0));l((-3,4),(0,4))
        elif n==6:
            l((-7,7),(-7,0),(6,0),(6,-7));l((2,-3),(6,-7),(10,-3));l((-7,0),(-7,-7));self.circle(x-7,y-7,2,c)
        elif n==7:
            l((-8,4),(-1,4),(-1,-5),(7,-5));self.circle(x-8,y+4,2.8,c);self.circle(x+7,y-5,2.8,c)
        else:
            self.circle(x,y,9,None,c,1.85);l((-5,0),(-1,4),(5,-4))

def mk(title,question,caption):
    return dict(title=title,q=question,caption=caption,nodes=[],edges=[],bands=[],notes=[],deco=[])

def node(v,x,y,code,title,sub,owner,proof,fail,key='ink',w=220,h=98,icon=None):
    assert not any(n['id']==code for n in v['nodes'])
    assert 0<=x-w/2 and x+w/2<=W and 0<=y-h/2 and y+h/2<=H,(code,x,y)
    v['nodes'].append(dict(id=code,x=x,y=y,w=w,h=h,t=title,sub=sub,owner=owner,proof=proof,fail=fail,key=key,
                           icon=icon if icon!=None else len(v['nodes'])%9))

def band(v,x,y,w,h,name,key='ink'):
    v['bands'].append([x,y,w,h,name,key])

def note(v,x,y,t,key='ink',w=250):
    v['notes'].append([x,y,t,key,w])

def edge(v,a,b,label,send,omit,auth,via=(),key='jade',at=None,dash=False):
    dd={s['id']:s for s in v['nodes']}
    src,dst=dd[a],dd[b]
    v['edges'].append(dict(a=a,b=b,label=label,send=send,omit=omit,auth=auth,proof=dst['proof'],
                        fail=dst['fail'],via=via,key=key,at=at,dash=dash))
    assert src is not dst

def anchor(n,pt,margin):
    x,y=pt[0]-n['x'],pt[1]-n['y']
    d=max(abs(x)/(n['w']/2+margin),abs(y)/(n['h']/2+margin))
    return n['x']+x/d,n['y']+y/d

def route(v,e):
    dd={s['id']:s for s in v['nodes']}
    a,b=dd[e['a']],dd[e['b']]
    via=list(e['via'])
    return [anchor(a,via[0] if via else (b['x'],b['y']),3),*via,anchor(b,via[-1] if via else (a['x'],a['y']),5)]

def accessibility(typ,i,act,txt,static):
    if static:return ''
    return (f'role="button" tabindex="0" data-{typ}="{i}" class="{typ}" '
            f'aria-label="{esc(act+" "+txt,quote=True)}"')

def paint(a,v,static=False):
    a.rect(0,0,W,H,BG,LINE,17)
    if a.p:
        for x in range(20,W-12,32):
            for y in range(18,H-12,32):
                a.circle(x,y,0.85,'#D4E0DF')
    else:
        import hashlib
        ident='grade'+hashlib.sha256(v['title'].encode()).hexdigest()[:10]
        a.svg.append(f'<defs><pattern id="{ident}" x="0" y="0" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="20" cy="18" r=".85" fill="#D4E0DF"/></pattern></defs><rect width="{W}" height="{H}" fill="url(#{ident})" rx="17"/>')
    for x,y,w,h,t,k in v['bands']:
        c,bg=COL[k]
        a.rect(x,y,w,h,bg,None,13)
        a.text(x+18,y+25,t,12.7,c,1,w=w-35)
    for d in v['deco']:
        if d[0]=='circle':a.circle(*d[1:])
        elif d[0]=='line':a.line(*d[1:])
    for i,e in enumerate(v['edges']):
        pts=route(v,e)
        c=COL[e['key']][0]
        a.group(accessibility('edge',i,'Ligação',e['a']+' a '+e['b']+'. '+e['label'],static))
        if not static and not a.p:
            st=' '.join(f'{f(x)},{f(y)}' for x,y in pts)
            a.svg.append(f'<polyline points="{st}" fill="none" stroke="transparent" stroke-width="24"/>')
        a.poly(pts,c,2.5,dash=e['dash'])
        x,y=pts[-1]
        t=math.atan2(y-pts[-2][1],x-pts[-2][0])
        a.poly([(x,y)]+[(x-11*math.cos(t+b),y-11*math.sin(t+b)) for b in (.48,-.48)],c,1,c,True)
        a.end()
    for i,e in enumerate(v['edges']):
        if not e['at']:continue
        x,y=e['at']
        w=measure(e['label'],12.1,1)+18
        pts=route(v,e)
        if len(pts)==2 and abs(pts[0][1]-pts[1][1])<1 and abs(pts[0][0]-pts[1][0])<w+32:
            y-=22
            w=min(w,abs(pts[0][0]-pts[1][0])+2)
        a.group('' if static else f'data-edge="{i}" class="tag" aria-hidden="true"')
        a.rect(x-w/2,y-11,w,22,WHITE,LINE,9)
        a.text(x,y+4.2,e['label'],12.1,COL[e['key']][0],1,'middle',w-6)
        a.end()
    for i,n in enumerate(v['nodes']):
        a.group(accessibility('node',n['id'],'Etapa',n['t']+'. '+n['sub'],static))
        w,h=n['w'],n['h']
        x,y=n['x']-w/2,n['y']-h/2
        c,bg=COL[n['key']]
        a.rect(x,y+3,w,h,'#DDE7E5',None,12)
        a.rect(x,y,w,h,WHITE,c,12,1.45)
        a.rect(x+13,y+10,28,26,bg,None,8)
        a.icon(x+27,y+23,n['icon'],c)
        a.text(x+49,y+27,n['id'],12.7,c,1,w=w-64)
        a.text(x+15,y+h-34,n['t'],18.5,INK,1,w=w-28)
        a.text(x+15,y+h-13,n['sub'],13.8,GRAY,w=w-28)
        a.end()
    for x,y,t,k,w in v['notes']:
        a.text(x,y,t,14,COL[k][0],1,'middle',w)
    return a
