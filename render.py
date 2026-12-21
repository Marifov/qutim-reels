"""QUTIM reels generatori: python3 render.py [id ...]   (1080x1920, 30 fps, ovozli)"""
import math,random,subprocess,sys,wave,os
import numpy as np, cairocffi as C
from multiprocessing import Pool
from scripts import POSTS
W,H,F=1080,1920,30; END=2.6
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
O,V,I,G=hx('2A0026'),hx('9713E3'),hx('FFF8F0'),hx('E9BFFF')   # olxo'ri, binafsha, krem, och binafsha
PAL={'D':dict(bg=O,fg=I,ac=V,tx=hx('CF8BFF'),card=hx('4A1145'),on=I,lg='dark'),'I':dict(bg=I,fg=O,ac=V,tx=V,card=hx('F3E4F1'),on=O,lg='light'),'V':dict(bg=V,fg=I,ac=O,tx=G,card=hx('7B0CBD'),on=I,lg='violet')}
cl=lambda x,a=0,b=1:max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**4
def back(x): x=cl(x); return max(.01,1+2.4*(x-1)**3+1.4*(x-1)**2)
def io(x): x=cl(x); return x*x*(3-2*x)
class Cx(C.Context):
    def col(s,c,a=1): s.set_source_rgba(*c,a)
    def rr(s,x,y,w,h,r):
        r=min(r,w/2,h/2); s.new_sub_path()
        for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): s.arc(cx,cy,r,math.radians(a),math.radians(a+90))
        s.close_path()
    def font(s,w,z): s.select_font_face(f'QutimF{w}'); s.set_font_size(z)
    def tw(s,t): return s.text_extents(t)[4]
    def text(s,t,x,y,w=700,z=40,c=I,a=1,al='c'):
        s.font(w,z); d=s.tw(t); s.col(c,a); s.move_to(x-(d/2 if al=='c' else d if al=='r' else 0),y); s.show_text(t)
    def wrap(s,t,w,z,mx):
        s.font(w,z); out=['']
        for q in t.split():
            n=(out[-1]+' '+q).strip()
            if s.tw(n)>mx and out[-1]: out.append(q)
            else: out[-1]=n
        return out
    def fit(s,t,w,z,mx,rows):
        while True:
            r=s.wrap(t,w,z,mx); s.font(w,z)
            if len(r)<=rows and max(map(s.tw,r))<=mx:
                m=mx   # satrlarni teng taqsimlash
                while len(r)>1:
                    m-=20; q=s.wrap(t,w,z,m); s.font(w,z)
                    if len(q)>len(r) or max(map(s.tw,q))>m: break
                    r=q
                return r,z
            z-=2
import cv2
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
@lru_cache(None)
def logo(name,w):
    im=cv2.imread(f'{HERE}/logo/{name}.png',-1).astype(np.float32); h=round(im.shape[0]*w/im.shape[1]); im[:,:,:3]*=im[:,:,3:]/255
    im=np.ascontiguousarray(np.clip(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA if w<im.shape[1] else cv2.INTER_CUBIC).round(),0,255).astype(np.uint8))
    return C.ImageSurface(C.FORMAT_ARGB32,w,h,memoryview(im).cast('B'),w*4),h
def put(c,name,cx,cy,w,a=1):
    s,h=logo(name,w); c.save(); c.set_source_surface(s,round(cx-w/2),round(cy-h/2)); c.paint_with_alpha(a); c.restore()
def star(c,x,y,r,col,a):
    c.move_to(x,y-r)
    for px,py in((x+r,y),(x,y+r),(x-r,y),(x,y-r)):
        x0,y0=c.get_current_point(); k=.32; c.curve_to(x+(x0-x)*k,y+(y0-y)*k,x+(px-x)*k,y+(py-y)*k,px,py)
    c.close_path(); c.col(col,a); c.fill()
def block(c,t,cy,z,p,u,w=800,mx=860,rows=4,col=None,cx=W/2,al='c',stag=.07):
    """satrma-satr ko'tarilib chiqadigan matn; u = boshlanganidan beri soniya"""
    r,z=c.fit(t,w,z,mx,rows); lh=z*1.22; y0=cy-(len(r)-1)*lh/2+z*.36
    for i,s in enumerate(r):
        e=eo((u-i*stag)/.5)
        if e<=0: continue
        y=y0+i*lh; c.save(); c.rectangle(0,y-z*1.02,W,z*1.36); c.clip(); c.text(s,cx,y+(1-e)*z*1.3,w,z,col or p['fg'],1,al); c.restore()
    return len(r)*lh
# ---------- shablonlar: (davomiylik, chizish, tovushlar)
def count(p,d,rng):
    n,unit,task=d
    def dr(c,t):
        k=io((t-2.5)/.7); e=back(t/.45); z=(760 if len(n)<2 else 620)*(1-.55*k)
        cy=900-400*k
        c.save(); c.translate(W/2,cy); s=1.6-.6*e if t<.45 else 1+.012*math.sin(t*2); c.scale(s,s)
        c.font(800,z); x,y,w,h,*_=c.text_extents(n); c.move_to(-w/2-x,h/2); c.col(p['fg'],cl(t/.12)); c.show_text(n); c.restore()
        block(c,unit,1290-580*k-(0 if k<.01 else 0),84-20*k,p,t-.45,700,col=p['tx'])
        if t>3: block(c,task,1050,92,p,t-3.1)
        L=520; q=cl((t-.6)/7)
        c.rr(W/2-L/2,1400,L,8,4);c.col(p['fg'],.16);c.fill()
        if q>0:c.rr(W/2-L/2,1400,max(8,L*q),8,4);c.col(p['ac']);c.fill()
    return 7.4,dr,[(0,'hit'),(.5,'pop'),(2.5,'whoosh'),(3.1,'pop')]
def typ(p,d,rng):
    seg=2.15
    def dr(c,t):
        i=min(len(d)-1,int(t/seg)); u=t-i*seg; last=i==len(d)-1
        out=0 if last else io((u-seg+.22)/.22)
        c.save(); c.translate(0,-out*90); c.push_group(); block(c,d[i],850,128,p,u,800,rows=5); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-out); c.restore()
        for j in range(len(d)):
            x=W/2+(j-(len(d)-1)/2)*92-36; c.rr(x,1400,72,8,4);c.col(p['fg'],.18);c.fill()
            q=cl(t/seg-j)
            if q>0:c.rr(x,1400,max(8,72*q),8,4);c.col(p['ac']);c.fill()
    return len(d)*seg+.6,dr,[(i*seg,'pop' if i<len(d)-1 else 'hit') for i in range(len(d))]
def bubble(c,p,s,txt,y,e,typing=None):
    z=42; r=c.wrap(txt,600,z,560); c.font(600,z); w=max(max(map(c.tw,r))+76,150); h=len(r)*56+50
    x=110 if s==0 else W-110-w
    c.save(); ox=x if s==0 else x+w; c.translate(ox,y+h); c.scale(e,e); c.translate(-ox,-y-h)
    bg,fg=((p['card'],p['on']) if s==0 else (p['ac'],I)); c.rr(x,y,w,h,40); c.col(bg); c.fill()
    if typing is not None:
        for j in range(3): c.arc(x+w/2+(j-1)*30,y+h/2-7*max(0,math.sin(typing*9-j*.9)),9,0,7); c.col(fg,.8); c.fill()
    else:
        for i,q in enumerate(r): c.text(q,x+38,y+66+i*56,600,z,fg,1,'l')
    c.restore(); return h
def chat(p,d,rng):
    ms,end=d; g=1.3; T=len(ms)*g+.5
    def dr(c,t):
        y=440; k=io((t-T)/.5)
        c.save()
        for i,(s,m) in enumerate(ms):
            u=t-i*g
            if u<0: break
            if u<.5: h=bubble(c,p,s,'aaaa',y,back(u/.25),u)
            else: h=bubble(c,p,s,m,y,.9+.1*back((u-.5)/.25))
            y+=h+(24 if i+1<len(ms) and ms[i+1][0]!=s else 14)
        c.restore()
        if t>T: block(c,end,1330,84,p,t-T,rows=2)
    return T+2.7,dr,[(i*g+.5,'pop' if s==0 else 'pop2') for i,(s,_) in enumerate(ms)]+[(T,'hit')]
def draft(p,d,rng):
    ms,q,cta=d; g=1.75; T=len(ms)*g
    def dr(c,t):
        if t<T:
            i=int(t/g); u=t-i*g; m=ms[i]; n=len(m)
            k=int(n*cl(u/.75)) if u<1.15 else int(n*(1-cl((u-1.15)/.4)))
            s=m[:k]
            c.text('Xabar yozilmoqda' if u<1.15 else 'O‘chirilmoqda',W/2,740,600,36,p['fg'],.55)
            c.rr(100,800,880,190,56);c.col(p['card']);c.fill()
            z=50; c.font(600,z)
            while c.tw(m)>640: z-=2; c.font(600,z)
            c.text(s,160,912,600,z,p['on'],1,'l'); c.font(600,z); x=160+c.tw(s)+8
            if int(t*3)%2==0 or 0<k<n: c.rr(x,862,5,66,2);c.col(p['ac']);c.fill()
            c.arc(895,895,48,0,7);c.col(p['ac'],1 if k else .35);c.fill()
            c.move_to(895,872);c.line_to(895,920);c.move_to(875,892);c.line_to(895,872);c.line_to(915,892);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.col(I);c.stroke()
            for j in range(len(ms)):
                c.arc(W/2+(j-(len(ms)-1)/2)*40,1080,7,0,7);c.col(p['fg'],.8 if j<=i else .2);c.fill()
        else:
            block(c,q,760,108,p,t-T); block(c,cta,1190,72,p,t-T-1.2,700,col=p['tx'],rows=2)
    ev=[]
    for i,m in enumerate(ms):
        ev+=[(i*g+.75*j/9,'tick') for j in range(9)]+[(i*g+1.15,'whoosh2')]
    return T+3.9,dr,ev+[(T,'hit'),(T+1.2,'pop')]
def steps(p,d,rng):
    ttl,it=d; g=1.35
    def dr(c,t):
        block(c,ttl,500,96,p,t,rows=2)
        for i,s in enumerate(it):
            u=t-1.1-i*g
            if u<0: break
            e=eo(u/.5); y=680+i*178; act=u<g or i==len(it)-1
            c.save();c.translate((1-e)*500*(1 if i%2 else -1),0)
            c.rr(100,y,880,152,40);c.col(p['ac'] if act else p['card'],e);c.fill()
            f=I if act else p['on']; c.text(str(i+1),176,y+97,800,58,G if act else f,e)
            r,z=c.fit(s,600,44,660,2)
            for j,l in enumerate(r): c.text(l,240,y+76+z*.36+(j-(len(r)-1)/2)*z*1.2,600,z,f,e,'l')
            c.restore()
    return 1.1+len(it)*g+1.4,dr,[(0,'hit')]+[(1.1+i*g,'pop') for i in range(len(it))]
def poll(p,d,rng):
    q,op=d; T=1.2; g=.55; S=T+4*g+.5
    def dr(c,t):
        block(c,q,525,82,p,t,rows=3)
        cur=int((t-S)/.42)%4 if t>S else -1
        for i,s in enumerate(op):
            u=t-T-i*g
            if u<0: break
            e=back(u/.35); y=740+i*160; on=i==cur
            c.save();c.translate(W/2,y+67);c.scale(e*(1.03 if on else 1),e*(1.03 if on else 1));c.translate(-W/2,-y-67)
            c.rr(100,y,880,134,67);c.col(p['ac'] if on else p['card']);c.fill()
            c.arc(167,y+67,45,0,7);c.col(I if on else p['ac']);c.fill()
            c.text('ABCD'[i],167,y+82,800,42,O if on else I)
            r,z=c.fit(s,600,46,680,1); c.text(r[0],240,y+67+z*.36,600,z,I if on else p['on'],1,'l'); c.restore()
        if t>S: block(c,'Javobingni izohda yoz',1440,44,p,t-S,600)
    n=int((4.0)/.42)
    return S+4.0,dr,[(0,'hit')]+[(T+i*g,'pop') for i in range(4)]+[(S+.42*i,'tick') for i in range(n)]
def letter(p,d,rng):
    ttl,msg,sg=d; body=O if p['bg']!=O else hx('5A1A54')
    def dr(c,t):
        u=t-1.3; e=eo(u/.9); lift=back((t-1)/.6) if t>1 else 0
        sh=math.sin(t*38)*7*cl((t-.4)/.3)*(t<1); 
        block(c,ttl,430,76,p,t,rows=2)
        by=1130; c.save(); c.translate(sh,0)
        # xat
        if u>0:
            ch=560; y=by-ch*e+40; c.save(); c.rectangle(0,0,W,by+30); c.clip()
            c.rr(180,y,720,ch+80,28); c.col(I if p['bg']!=I else (1,1,1)); c.fill()
            r,z=c.fit(msg,600,56,600,6); 
            n=int(len(msg)*cl((t-2.1)/2.4)); k=0
            for i,l in enumerate(r):
                s=l[:max(0,n-k)]; k+=len(l)+1
                c.text(s,240,y+110+i*z*1.4,600,z,O,1,'l')
            if t>4.7: c.text(sg,840,y+ch-110,400,34,V,cl((t-4.7)/.4),'r')
            c.restore()
        # quti
        c.rr(150,by,780,300,18);c.col(body);c.fill()
        c.rectangle(500,by,80,300);c.col(V if p['bg']!=V else I);c.fill()
        c.rectangle(150,by,780,6);c.col((1,1,1),.08);c.fill()
        put(c,'word_dark',325,by+150,250)
        # qopqoq
        c.save(); a=cl(1-(t-1.15)/.5) if t>1.15 else 1; c.translate(W/2,by-40-lift*200); c.rotate(-.22*lift)
        if a>0:
            c.rr(-410,-35,820,90,16);c.col(tuple(min(1,x+.05) for x in body),a);c.fill();c.rectangle(-40,-35,80,90);c.col(V if p['bg']!=V else I,a);c.fill()
        c.restore(); c.restore()
    return 7.6,dr,[(0,'pop'),(1.0,'hit'),(1.3,'whoosh')]+[(2.1+.17*i,'tick') for i in range(14)]+[(4.7,'pop')]
def notif(p,d,rng):
    day,it,q=d; g=.95; T=1.2+len(it)*g+.7
    def dr(c,t):
        c.text('00:00',W/2,560,700,190,p['fg'],cl(t/.3)); c.text(day,W/2,640,600,44,p['fg'],.65*cl(t/.3))
        k=io((t-T)/.5)
        for i,s in enumerate(it):
            u=t-1.2-i*g
            if u<0: break
            e=back(u/.4); y=720+i*142
            c.save();c.translate(W/2,y+62);c.scale(.8+.2*e,.8+.2*e);c.translate(-W/2,-y-62)
            a=cl(u/.15); c.rr(100,y,880,124,38);c.col(p['card'],a);c.fill()
            c.rr(124,y+22,80,80,22);c.col(O if p['bg']==V else V,a);c.fill(); put(c,'icon_dark' if p['bg']==V else 'icon_violet',164,y+62,56,a)
            c.text('QUTIM',232,y+50,700,26,p['on'],.6*a,'l'); r,z=c.fit(s,600,38,700,1); c.text(r[0],232,y+92,600,z,p['on'],a,'l'); c.restore()
        if t>T: block(c,q,1400,64,p,t-T,700,rows=2)
    return T+2.8,dr,[(1.2+i*g,'bell') for i in range(len(it))]+[(T,'hit')]
def photo(w,h,p):
    s=C.ImageSurface(C.FORMAT_RGB24,w,h); c=Cx(s); g=C.LinearGradient(0,0,0,h)
    g.add_color_stop_rgb(0,*hx('4A1145')); g.add_color_stop_rgb(.65,*V); g.add_color_stop_rgb(1,*G); c.set_source(g); c.paint()
    c.arc(w*.68,h*.27,w*.15,0,7);c.col(G);c.fill()
    for x,k,col in((.34,1,O),(.67,.9,hx('5E0A8C'))):
        R=w*.125*k; y=h*.55+(1-k)*h*.4; c.arc(w*x,y,R,0,7);c.col(col);c.fill()
        c.rr(w*x-R*2,y+R*1.25,R*4,h,R*1.6);c.col(col);c.fill()
    c.col(I,.95);c.set_line_width(w*.012);c.set_line_cap(C.LINE_CAP_ROUND);c.arc(w*.34,h*.55+w*.02,w*.05,.4,2.74);c.stroke();c.arc(w*.67,h*.59+w*.018,w*.045,.4,2.74);c.stroke()
    return s
def puzzle(p,d,rng):
    ttl,sub=d; nx,ny=3,4; S=190; X0=(W-nx*S)//2; Y0=560; im=photo(nx*S,ny*S,p)
    hz=[[rng.choice((-1,1)) for _ in range(nx)] for _ in range(ny+1)]; vt=[[rng.choice((-1,1)) for _ in range(nx+1)] for _ in range(ny)]
    od=[(x,y) for x in range(nx) for y in range(ny)]; rng.shuffle(od); fr={o:(rng.uniform(-700,700),rng.choice((-1,1))*rng.uniform(1100,1500),rng.uniform(-3,3)) for o in od}
    def edge(c,x1,y1,x2,y2,s):
        dx,dy=x2-x1,y2-y1; nxx,nyy=dy,-dx
        P=lambda a,b:(x1+dx*a+nxx*b*s,y1+dy*a+nyy*b*s)
        if not s: c.line_to(x2,y2); return
        c.line_to(*P(.38,0)); c.curve_to(*P(.46,.02),*P(.30,.23),*P(.5,.23)); c.curve_to(*P(.70,.23),*P(.54,.02),*P(.62,0)); c.line_to(x2,y2)
    def dr(c,t):
        block(c,ttl,430,88,p,t,rows=1)
        c.rr(X0-22,Y0-22,nx*S+44,ny*S+44,34);c.col(p['card']);c.fill()
        for i,(x,y) in enumerate(od):
            u=t-.8-i*.36
            if u<0: continue
            e=eo(u/.7); a,b,r=fr[(x,y)]
            c.save(); c.translate(X0+x*S+S/2+a*(1-e),Y0+y*S+S/2+b*(1-e)); c.rotate(r*(1-e)); c.translate(-x*S-S/2,-y*S-S/2)
            l,tp=x*S,y*S; c.move_to(l,tp)
            edge(c,l,tp,l+S,tp,hz[y][x] if y else 0); edge(c,l+S,tp,l+S,tp+S,vt[y][x+1] if x<nx-1 else 0)
            edge(c,l+S,tp+S,l,tp+S,-hz[y+1][x] if y<ny-1 else 0); edge(c,l,tp+S,l,tp,-vt[y][x] if x else 0); c.close_path()
            c.set_source_surface(im,0,0); c.fill_preserve(); c.col(I,.55*(1-io((t-5.9)/.5))+.1); c.set_line_width(3); c.stroke(); c.restore()
        if t>5.6: block(c,sub,1420,42,p,t-5.6,600,mx=800,rows=2)
    return 9.0,dr,[(0,'pop')]+[(.8+i*.36+.3,'pop' if i%2 else 'pop2') for i in range(12)]+[(5.6,'hit')]
T=dict(count=count,type=typ,chat=chat,draft=draft,steps=steps,poll=poll,letter=letter,notif=notif,puzzle=puzzle)
# ---------- ovoz (o'zimiz sintez qilamiz: litsenziya muammosi yo'q)
SR=44100
def sound(dur,ev,seed,path):
    n=int(dur*SR); a=np.zeros((n+SR*4,2),np.float32); r=np.random.default_rng(seed)
    def add(t,s,g=1,pan=0):
        i=int(t*SR); s=s[:len(a)-i]; a[i:i+len(s),0]+=s*g*(1-max(0,pan)); a[i:i+len(s),1]+=s*g*(1+min(0,pan))
    tt=lambda d:np.arange(int(d*SR),dtype=np.float32)/SR
    bpm=[84,92,100,76][seed%4]; b=60/bpm; root=[45,48,43,50,46][seed%5]; f=lambda m:440*2**((m-69)/12)
    prog=[[(0,3,7,10),(8,12,15,19),(3,7,10,14),(10,14,17,21)],[(0,4,7,11),(9,12,16,19),(5,9,12,16),(7,11,14,17)],[(0,3,7,14),(5,8,12,15),(8,12,15,19),(7,10,14,17)]][seed%3]
    bar=0; pat=[[0,2,1,3,2,1,3,2],[0,1,2,3,3,2,1,2],[3,1,2,0,2,3,1,2]][seed//3%3]
    while bar*4*b<dur:
        ch=prog[bar%4]; t0=bar*4*b; d=4*b+.8; x=tt(d); env=np.minimum(1,x/.6)*np.minimum(1,(d-x)/.8)
        for j,m in enumerate(ch):
            h=f(root+12+m); add(t0,(np.sin(6.2832*h*x)+.35*np.sin(6.2832*h*1.004*x)+.15*np.sin(12.566*h*x))*env,.028,(-.5,.5,-.2,.2)[j])
        for q in range(8):
            m=ch[pat[q]]+(12 if r.random()<.2 else 0); h=f(root+24+m); x=tt(1.4); add(t0+q*b/2,np.sin(6.2832*h*x+1.2*np.exp(-6*x)*np.sin(12.566*h*x))*np.exp(-4.2*x)*np.minimum(1,x*300),.085*(1 if q%2==0 else .7),(-.35,.35)[q%2])
        x=tt(1.8); add(t0,np.sin(6.2832*f(root-12+ch[0]+(12 if root<46 else 0))*x)*np.exp(-1.5*x)*np.minimum(1,x*80),.17)
        for q in (0,2.5) if seed%2 else (0,2):
            x=tt(.35); add(t0+q*b,np.sin(6.2832*(46*x+ 9*(1-np.exp(-22*x))))*np.exp(-9*x),.30)
        for q in range(8):
            x=tt(.05); add(t0+q*b/2+b/4*0,np.diff(r.normal(size=len(x)+1)).astype(np.float32)*np.exp(-90*x),.012,.3)
        bar+=1
    for t,k in ev:
        if k in('pop','pop2'): x=tt(.16);h=520 if k=='pop' else 390; add(t,np.sin(6.2832*(h*x+260*x*x*4))*np.exp(-24*x),.26)
        if k=='tick': x=tt(.03); add(t,r.normal(size=len(x)).astype(np.float32)*np.exp(-170*x),.10,r.uniform(-.2,.2))
        if k=='hit': x=tt(.9); add(t,np.sin(6.2832*(42*x+7*(1-np.exp(-16*x))))*np.exp(-5*x),.5); x=tt(.25); add(t,r.normal(size=len(x)).astype(np.float32)*np.exp(-28*x),.05)
        if k=='bell':
            x=tt(1.1)
            for h,g in((1318.5,.11),(1975.5,.07)): add(t,np.sin(6.2832*h*x)*np.exp(-5*x),g)
        if k[:6]=='whoosh':
            x=tt(.5); s=r.normal(size=len(x)).astype(np.float32); s=np.convolve(s,np.ones(14)/14,'same'); add(max(0,t-.1),s*np.sin(np.pi*x/.5)**2,.35 if k=='whoosh' else .16)
    a=a[:n]; a*=np.minimum(1,(n-np.arange(n))/(SR*.9))[:,None]; a=np.tanh(a*1.5); a*=.82/np.abs(a).max()
    with wave.open(path,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype('<i2').tobytes())
def scene(post):
    i=POSTS.index(post); p=PAL[post['pal']]; rng=random.Random(i); D,dr,ev=T[post['tpl']](p,post['data'],rng); ep=PAL['V' if post['pal']!='V' else 'D']
    base=C.ImageSurface(C.FORMAT_RGB24,W,H); b=Cx(base); b.col(p['bg']); b.paint()
    x,y=[(860,1560),(140,1600),(900,160),(120,140)][i%4]; put(b,'icon_'+p['lg'],x,y,1000,.05); put(b,'word_'+p['lg'],W/2,262,300)
    r2=random.Random(i+99); sp=[(r2.choice((r2.uniform(20,90),r2.uniform(990,1060))) if q<9 else r2.uniform(100,980),r2.uniform(60,1860) if q<9 else r2.uniform(1560,1860),r2.uniform(9,30),r2.uniform(0,6),r2.uniform(1.2,2.6)) for q in range(16)]
    def frame(c,t):
        c.set_source_surface(base,0,0); c.paint()
        for x,y,r,ph,f in sp:
            v=.5+.5*math.sin(ph+f*t); star(c,x,y,r*(.55+.45*v),p['tx'],.15+.6*v)
        dr(c,min(t,D))
        if t>D-.35:   # quti lentasidek chiziq kengayib ekranni yopadi
            e=io((t-D+.35)/.5); h=W*e; c.save(); c.rectangle(W/2-h/2,0,h,H); c.col(ep['bg']); c.fill(); c.restore()
            u=t-D-.15
            if u>0:
                e=eo(u/.5); put(c,'word_'+ep['lg'],W/2,760+50*(1-e),700,cl(u/.2)); block(c,'Ichida hissiyot bor',985,48,ep,u-.2,600,col=I); [star(c,x,y,r*(.55+.45*math.sin(ph+f*t)),ep['tx'],.7*cl(u/.4)) for x,y,r,ph,f in sp]
                e=back((u-.45)/.4) if u>.45 else 0
                if e>0:
                    c.save();c.translate(W/2,1190);c.scale(e,e);c.rr(-250,-62,500,124,62);c.col(I);c.fill();c.text('qutim.uz',0,18,800,54,O);c.restore()
                if u>.8: block(c,'Telegram: @qutimuzbot',1320,36,ep,u-.8,600,col=I)
    S0=.25   # birinchi kadr bo'sh bo'lmasin
    return D+END-S0,lambda c,t:frame(c,t+S0),[(max(0,a-S0),k) for a,k in ev+[(D-.3,'whoosh'),(D+.15,'hit'),(D+.6,'pop')]]
def cover(post): return int(1000*({'count':4.6,'type':1.4,'draft':scene(post)[0]-3.6}.get(post['tpl'],scene(post)[0]-END-.7)))
def surf(): s=C.ImageSurface(C.FORMAT_RGB24,W,H); return s,Cx(s)
def still(post,t,path):
    s,c=surf(); scene(post)[1](c,t); s.write_to_png(path)
def make(post,out='videos'):
    os.makedirs(out,exist_ok=True); dst=f'{out}/{post["id"]}.mp4'; dur,fr,ev=scene(post); wav=dst+'.wav'; sound(dur,ev,POSTS.index(post),wav)
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',wav,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart',dst],stdin=subprocess.PIPE)
    s,c=surf()
    for k in range(int(dur*F)): c.save(); fr(c,k/F); c.restore(); s.flush(); q.stdin.write(s.get_data())
    q.stdin.close(); 
    if q.wait(): raise RuntimeError(dst)
    os.remove(wav); return dst
if __name__=='__main__':
    ids=sys.argv[1:]; L=[p for p in POSTS if not ids or p['id'] in ids]
    with Pool(os.cpu_count()) as po:
        for d in po.imap_unordered(make,L): print(d,flush=True)
