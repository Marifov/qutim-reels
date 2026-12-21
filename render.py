"""QUTIM reels v2: zarbga tushadigan montaj. python3 render.py [id ...]"""
import base as Z
from base import *
import audio
PK,GD=hx('FF4FA8'),hx('FFD24A')
SC={'D':dict(bg=O,b2=hx('4A0F48'),fg=I,hot=PK,card=hx('5A1A54'),on=I,ac=V,lg='dark'),'V':dict(bg=V,b2=hx('AC38F2'),fg=I,hot=GD,card=hx('6D07AB'),on=I,ac=O,lg='violet'),'I':dict(bg=I,b2=hx('F2DDF6'),fg=O,hot=V,card=hx('EFDDF1'),on=O,ac=V,lg='light')}
NX={'D':'V','V':'D','I':'V'}
def ov(u,k=.35):   # tez kirish + kichik oshib ketish
    u=cl(u/k); return max(.01,1+2.2*(u-1)**3+1.2*(u-1)**2)
def words(c,s,t,cy,z,q,step=.5,mx=900,rows=4,col=None,hot=True,w=800):
    """so'zma-so'z zarba bilan chiqadigan matn; q = zarb hisobida o'tgan vaqt"""
    r,z=c.fit(t,w,z,mx,rows); lh=z*1.12; y=cy-(len(r)-1)*lh/2+z*.36; i=0; n=len(t.split()); c.font(w,z); sp=c.tw(' ')or z*.25
    for l in r:
        c.font(w,z); x=W/2-c.tw(l)/2
        for wd in l.split():
            c.font(w,z); d=c.tw(wd); u=q-i*step
            if u>0:
                e=eo(u/.7); k=1+.9*(1-e); on=hot and (u<step or i==n-1)
                c.save(); c.translate(x+d/2,y-z*.36); c.rotate((.16 if i%2 else -.16)*(1-e)); c.scale(k,k)
                c.col(s['hot'] if on else (col or s['fg']),cl(u/.18)); c.move_to(-d/2,z*.36); c.show_text(wd); c.restore()
            x+=d+sp; i+=1
        y+=lh
def giant(c,t,x,y,z,col,a=1,line=0):
    c.font(800,z); xb,yb,w,h,*_=c.text_extents(t); c.move_to(x-w/2-xb,y+h/2)
    if line: c.text_path(t); c.set_line_width(line); c.set_line_join(C.LINE_JOIN_ROUND); c.col(col,a); c.stroke()
    else: c.col(col,a); c.show_text(t)
def background(c,s,kind,q):
    c.col(s['bg']); c.paint(); p=math.exp(-3.5*(q%1)); c.save(); c.translate(W/2,H/2)
    if kind==0:   # quyosh nurlari
        c.rotate(q*.09); 
        for i in range(12): a=i*math.pi/6; c.move_to(0,0); c.line_to(1500*math.cos(a),1500*math.sin(a)); c.line_to(1500*math.cos(a+.26),1500*math.sin(a+.26)); c.close_path()
        c.col(s['b2']); c.fill()
    elif kind==1: # kengayuvchi halqalar
        for i in range(7):
            r=((i+q*.5)%7)*190+20; c.arc(0,0,r,0,7); c.set_line_width(62+40*p); c.col(s['b2'],cl(1.25-r/1350)); c.stroke()
    elif kind==2: # qiya chiziqlar
        c.rotate(-.5)
        for i in range(-9,10): c.rectangle(-1500,i*210+(q*52)%210-60-14*p,3000,92+28*p)
        c.col(s['b2']); c.fill()
    elif kind==3: # yuradigan yozuv
        c.rotate(-.12)
        for i in range(-5,6):
            c.font(800,250); d=c.tw('QUTIM '); x=-1500+((q*70*(1 if i%2 else -1))%d)-d
            c.col(s['b2']); c.move_to(x,i*225+90); c.show_text('QUTIM '*7)
    else:         # pulslanuvchi yulduzchalar to'ri
        for i in range(-4,5):
            for j in range(-6,7): star(c,i*170+(85 if j%2 else 0),j*165,30+34*math.exp(-3.5*((q+(i+j)*.12)%1)),s['b2'],1)
    c.restore()
# ---- shablonlar: qaytaradi (portlash zarbi, tugash zarbi, chizish(c,q,s0)->palitra, hodisalar)
def nx4(x): return int(math.ceil(x/4)*4)
def count(P,d,rng):
    n,unit,task=d; w=len(task.split()); E=8+nx4(w*.5+3)
    rl=[rng.randrange(10,99) for _ in range(40)]
    def pal(q): return P if q<4 else NX[P] if q<8 else P
    def dr(c,q,s):
        if q<4:
            v=q*q*1.1+q*3; i=int(v); f=v-i
            for j in(-1,0,1,2): giant(c,str(rl[i+j]),W/2,960+(j-f)*620,560,s['fg'],1-.45*abs(j-f) if abs(j-f)<2 else 0)
        elif q<8:
            for j in(3,2,1): giant(c,n,W/2,900+j*34*eo((q-4)/1.2),800 if len(n)<2 else 640,s['fg'],.28,5)
            k=.0+ov((q-4),.5); c.save(); c.translate(W/2,900); c.scale(2-k if k<1 else k,2-k if k<1 else k); giant(c,n,0,0,800 if len(n)<2 else 640,s['fg']); c.restore()
            words(c,s,unit,1385,150,q-5,1)
        else:
            e=eo((q-8)/.8); giant(c,n,W/2,900-420*e,640-330*e,s['fg']); words(c,s,unit,690,74,9,0,col=s['hot'],hot=False); words(c,s,task,1130,158,q-8.5,.5,rows=4,mx=880)
    return 4,E,pal,dr,[(i*.5,'tick') for i in range(8)]+[(4,'hit'),(5,'pop'),(7.9,'whoosh'),(8,'hit')]+[(8.5+i*.5,'pop') for i in range(w)]
def typ(P,d,rng):
    st=[0]
    for x in d: st.append(st[-1]+max(4,nx4(len(x.split())*.5+1.6)))
    seq=[P,NX[P],P if NX[P]!='V' else 'I',NX[P]]
    k=lambda q:max(i for i in range(len(d)) if q>=st[i]) if q>=0 else 0
    def pal(q): return seq[k(q)%4]
    def dr(c,q,s):
        i=k(q); u=q-st[i]; out=0 if i==len(d)-1 else io((u-(st[i+1]-st[i])+.4)/.4)
        c.save(); c.translate(-out*1300 if i%2 else out*1300,0); words(c,s,d[i],915,205,u+.12,.5,mx=930,rows=5,w=800); c.restore()
        for j in range(len(d)): c.rr(W/2+(j-len(d)/2)*100+10,1500,80,12,6); c.col(s['fg'],1 if j<=i else .25); c.fill()
    return st[-2],st[-1],pal,dr,[(x,'hit') for x in st[1:-1]]+[(x-.1,'whoosh') for x in st[1:-1]]+[(st[i]+j*.5,'pop') for i,x in enumerate(d) for j in range(1,len(x.split()))]
def bub(c,s,side,m,y,u,sc=1):
    z=62; r=c.wrap(m,800,z,700); c.font(800,z); w=max(map(c.tw,r))+96; h=len(r)*76+58; x=70 if side==0 else W-70-w
    typing=u<.9; e=ov(u,.35) if typing else .8+.2*ov(u-.9,.4)
    if typing: w0=190; x=70 if side==0 else W-70-w0; w=w0; h=134
    c.save(); ox=x if side==0 else x+w; c.translate(ox,y+h); c.rotate((1-cl((u-.9)/.4) if not typing else 0)*(.05 if side else -.05)); c.scale(e,e); c.translate(-ox,-y-h)
    c.rr(x,y,w,h,52); c.col(s['card'] if side==0 else s['ac']); c.fill(); f=s['on'] if side==0 else I
    if typing: [ (c.arc(x+w/2+(j-1)*42,y+h/2-14*max(0,math.sin(u*9-j)),13,0,7),c.col(f),c.fill()) for j in range(3)]
    else: [c.text(l,x+48,y+86+i*76,800,z,f,1,'l') for i,l in enumerate(r)]
    c.restore(); return h
def chat(P,d,rng):
    ms,end=d; n=len(ms); D=nx4(n*2); E=D+nx4(len(end.split())*.5+3)
    def pal(q): return P if q<D else NX[P]
    def dr(c,q,s):
        if q<D:
            hs=[]
            for sd,m in ms: hs.append(len(c.wrap(m,800,62,700))*76+58+26)
            foc=0; tot=0
            for i in range(n):
                tot+=hs[i]*cl((q-i*2)/.4)
            off=max(0,tot-820); y=430-off
            for i,(sd,m) in enumerate(ms):
                if q-i*2<0: break
                if y>330: bub(c,s,sd,m,y,q-i*2)
                y+=hs[i]
        else: words(c,s,end,930,220,q-D+.1,.5,rows=4)
    return D,E,pal,dr,[(i*2+.9,'pop') for i in range(n)]+[(i*2+x,'tick') for i in range(n) for x in(.1,.4,.7)]+[(D-.1,'whoosh'),(D,'hit')]+[(D+j*.5,'pop') for j in range(1,len(end.split()))]
def draft(P,d,rng):
    ms,qn,cta=d; n=len(ms); D=nx4(n*3); g=D/n; w=len(qn.split()); X=D+nx4(w*.5+1.5); E=X+nx4(len(cta.split())*.5+2)
    def pal(q): return P if q<D else NX[P] if q<X else P
    def dr(c,q,s):
        if q<D:
            i=min(n-1,int(q/g)); u=(q-i*g)/g; m=ms[i]; de=u>.68; k=int(len(m)*(cl(u/.5) if not de else 1-cl((u-.68)/.26))); jx=rng2.uniform(-16,16) if de and u<.95 else 0
            c.save(); c.translate(jx,jx*.6); c.text('yozilmoqda…' if not de else 'o‘chirildi',W/2,700,800,64,s['fg'] if not de else s['hot'])
            c.rr(60,780,960,300,70); c.col(s['card']); c.fill(); r,z=c.fit(m,800,96,800,2); left=k
            for j,l in enumerate(r): c.text(l[:max(0,left)],W/2-c_w(c,l,z)/2,930+z*.36+(j-(len(r)-1)/2)*z*1.1,800,z,s['on'] if not de else s['hot'],1,'l'); left-=len(l)+1
            c.restore()
            for j in range(n):
                star(c,W/2+(j-(n-1)/2)*90,1190,34 if j<=i else 18,s['fg'],1 if j<=i else .35)
        elif q<X: words(c,s,qn,930,210,q-D+.1,.5,rows=5)
        else: words(c,s,cta,930,230,q-X+.1,.5,rows=4)
    ev=[]
    for i in range(n): ev+=[(i*g+g*.5*j/8,'tick') for j in range(8)]+[(i*g+g*.68,'glitch')]
    return D,E,pal,dr,ev+[(D,'hit'),(X,'hit'),(X-.1,'whoosh')]+[(D+j*.5,'pop') for j in range(1,w)]
rng2=random.Random(5)
def c_w(c,t,z): c.font(800,z); return c.tw(t)
def steps(P,d,rng):
    ttl,it=d; n=len(it); D=4+n*2; D=nx4(D); E=D+8; sq=[P,NX[P]]
    def pal(q): return P if q<4 or q>=D else sq[(int((q-4)//2)+1)%2]
    def dr(c,q,s):
        if q<4: words(c,s,ttl,930,250,q+.1,1,rows=4)
        elif q<D:
            i=min(n-1,int((q-4)//2)); u=q-4-i*2; e=eo(u/.6); c.save(); c.translate((1-e)*(900 if i%2 else -900),0); giant(c,str(i+1),W/2,930,1150,s['b2']); giant(c,str(i+1),W/2,930,1150,s['hot'],.55,9); c.restore(); words(c,s,it[i],930,170,u-.1,.25,rows=4)
        else:
            words(c,s,ttl,500,104,9,0,rows=2,hot=False)
            for i,m in enumerate(it):
                u=q-D-i*.5
                if u<0: continue
                e=eo(u/.6); y=640+i*205; c.save(); c.translate((1-e)*(1000 if i%2 else -1000),0); c.rr(60,y,960,180,52); act=int(q-D-2)%n==i and q>D+2; c.col(s['ac'] if act else s['card']); c.fill()
                c.text(str(i+1),150,y+122,800,96,GD if act else s['hot']); r,z=c.fit(m,800,58,730,2)
                for j,l in enumerate(r): c.text(l,235,y+90+z*.36+(j-(len(r)-1)/2)*z*1.12,800,z,I if act else s['on'],1,'l')
                c.restore()
    return D,E,pal,dr,[(0,'hit')]+[(4+i*2,'hit') for i in range(n)]+[(4+i*2-.1,'whoosh') for i in range(n)]+[(D+i*.5,'pop') for i in range(n)]
def poll(P,d,rng):
    qn,op=d; w=len(qn.split()); T0=max(4,nx4(w*.5)); D=T0+4; E=D+8
    def pal(q): return P
    def dr(c,q,s):
        k=io((q-T0+.5)/.5); 
        if q<T0-.02: c.save(); c.translate(W/2,930-440*k); c.scale(1-.52*k,1-.52*k); c.translate(-W/2,-930); words(c,s,qn,930,210,q+.1,.5,rows=5); c.restore()
        else:
            words(c,s,qn,510,104,99,0,rows=2,hot=False)
        cur=int((q-D)*2)%4 if q>=D else -1
        for i,m in enumerate(op):
            u=q-T0-i
            if u<0: continue
            e=eo(u/.6); y=690+i*180; on=i==cur; c.save(); c.translate(W/2+(1-e)*(1100 if i%2 else -1100),y+78); k=1.06 if on else 1; c.scale(k,k); c.rotate((1-e)*(.3 if i%2 else -.3)); c.translate(-W/2,-y-78)
            c.rr(60,y,960,156,78); c.col(s['ac'] if on else s['card']); c.fill(); c.arc(140,y+78,56,0,7); c.col(I if on else s['hot']); c.fill(); c.text('ABCD'[i],140,y+98,800,58,O if on or s['hot']!=V else I)
            r,z=c.fit(m,800,64,740,1); c.text(r[0],226,y+78+z*.36,800,z,I if on else s['on'],1,'l'); c.restore()
        if q>=D: k=1+.09*math.exp(-3*(q%1)); c.save(); c.translate(W/2,1480); c.scale(k,k); c.text('Izohda yoz!',0,24,800,86,s['fg']); c.restore()
    return D,E,pal,dr,[(0,'hit')]+[(j*.5,'pop') for j in range(1,w)]+[(T0+i,'hit') for i in range(4)]+[(D+i*.5,'tick') for i in range(16)]
def letter(P,d,rng):
    ttl,msg,sg=d; w=len(msg.split()); D=4; E=D+nx4(1+w*.5+3)
    def pal(q): return P if q<D else NX[P]
    def dr(c,q,s):
        body=O if s['bg']!=O else hx('6A1F63'); rb=PK if s['bg']==V else V; u=q-D
        if q<D: words(c,s,ttl,520,130,q+.1,.5,rows=2)
        by=1180; sq=math.exp(-4*(q%1)); am=(.05+.05*q) if q<D else .03; sx,sy=1+am*sq,1-am*1.4*sq
        c.save(); c.translate(W/2+(math.sin(q*40)*5*q if q<D else 0),by+320); c.scale(sx,sy); c.translate(-W/2,-by-320)
        if u>=0:
            e=ov(u,1.0); h=760; y=by-h*e+30; c.save(); c.rectangle(-50,-400,W+100,by+440); c.clip(); c.rr(110,y,860,h+90,40); c.col(I if s['bg']!=I else (1,1,1)); c.fill()
            words(c,dict(fg=O,hot=V),msg,y+330,112,u-1,.5,mx=760,rows=5); 
            if u>1+w*.5: c.text(sg,910,y+h-56,800,44,V,1,'r')
            c.restore()
        c.rr(110,by,860,330,24); c.col(body); c.fill(); c.rectangle(W/2-50,by,100,330); c.col(rb); c.fill(); put(c,'word_dark',300,by+165,280)
        a=min(1,u/1.6) if u>0 else 0
        if a<1:
            c.save(); c.translate(W/2+a*700,by-10-a*1900+a*a*500); c.rotate(a*5); c.rr(-460,-50,920,110,22); c.col(tuple(min(1,x+.07) for x in body)); c.fill(); c.rectangle(-50,-50,100,110); c.col(rb); c.fill()
            for sg_ in(-1,1): c.save(); c.scale(sg_,1); c.move_to(0,-50); c.curve_to(40,-190,230,-210,210,-110); c.curve_to(195,-50,80,-45,0,-50); c.col(rb); c.fill(); c.restore()
            c.restore()
        c.restore()
    return D,E,pal,dr,[(i,'hit') for i in range(1,4)]+[(D,'hit')]+[(D+1+j*.5,'pop') for j in range(w)]
def notif(P,d,rng):
    day,it,qn=d; n=len(it); D=4; F=D+nx4(n+1); w=len(qn.split()); E=F+nx4(w*.5+2.5); ex=it+['Yana bitta sirli xat']*2
    def pal(q): return P if q<D else NX[P] if q<F else P
    def dr(c,q,s):
        if q<F:
            k=1.0+.12*math.exp(-3*(q%1)); y=930-430*eo((q-D+.2)/.6) if q>D-.2 else 930; z=300 if q<D else 220
            c.save(); c.translate(W/2,y); c.scale(k,k); giant(c,'23:59' if q<D else '00:00',0,0,z,s['fg']); c.restore()
            if q<D: giant(c,str(56+int(q)),W/2,1220,190,s['hot'])
            else:
                m=[(i,q-D-i*.8) for i in range(len(ex)) if q-D-i*.8>0]
                for i,u in m:
                    sh=sum(ov(q-D-j*.8,.4) for j,_ in m if j>i); y=690+sh*172; e=ov(u,.4)
                    if y>1440: continue
                    c.save(); c.translate(W/2,y+75); c.scale(.6+.4*e,.6+.4*e); c.translate(-W/2,-y-75); c.rr(50,y,980,152,46); c.col(s['card']); c.fill(); c.rr(80,y+26,100,100,28); c.col(V if s['bg']!=V else O); c.fill(); put(c,'icon_violet' if s['bg']!=V else 'icon_dark',130,y+76,72)
                    r,z=c.fit(ex[i],800,54,790,1); c.text(r[0],212,y+76+z*.36,800,z,s['on'],1,'l'); c.restore()
        else: words(c,s,qn,930,210,q-F+.1,.5,rows=5)
    return D,E,pal,dr,[(i,'tick') for i in range(4)]+[(i+.5,'tick') for i in range(4)]+[(D+i*.8,'bell') for i in range(len(ex))]+[(F,'hit'),(F-.1,'whoosh')]+[(F+j*.5,'pop') for j in range(1,w)]
def puzzle(P,d,rng):
    ttl,sub=d; nx,ny=3,4; S=250; X0=(W-nx*S)//2; Y0=440; im=photo(nx*S,ny*S,None); D=8; F=12; w=len(sub.split()); E=F+nx4(w*.375+2)
    hz=[[rng.choice((-1,1)) for _ in range(nx)] for _ in range(ny+1)]; vt=[[rng.choice((-1,1)) for _ in range(nx+1)] for _ in range(ny)]
    od=[(x,y) for x in range(nx) for y in range(ny)]; rng.shuffle(od); fr={o:(rng.choice((-1,1))*rng.uniform(900,1300),rng.uniform(-900,900),rng.uniform(-5,5)) for o in od}
    def edge(c,x1,y1,x2,y2,s):
        dx,dy=x2-x1,y2-y1; Pn=lambda a,b:(x1+dx*a+dy*b*s,y1+dy*a-dx*b*s)
        if s: c.line_to(*Pn(.38,0)); c.curve_to(*Pn(.46,.02),*Pn(.30,.23),*Pn(.5,.23)); c.curve_to(*Pn(.70,.23),*Pn(.54,.02),*Pn(.62,0))
        c.line_to(x2,y2)
    def pal(q): return P if q<D else NX[P] if q<F else P
    def dr(c,q,s):
        if q<2: words(c,s,ttl,930,250,q+.1,.5,rows=4); return
        if q>=F: words(c,s,sub,930,170,q-F+.1,.375,rows=6); return
        c.save()
        if q>=D: k=1+.12*math.exp(-2.2*(q-D)); c.translate(W/2,940); c.scale(k,k); c.rotate(.03*math.sin((q-D)*math.pi)); c.translate(-W/2,-940)
        c.rr(X0-26,Y0-26,nx*S+52,ny*S+52,40); c.col(s['card']); c.fill()
        for i,(x,y) in enumerate(od):
            u=q-1.9-i*.5
            if u<0: continue
            e=eo(u/.75); a,b,r=fr[(x,y)]; g=1+.5*(1-e); c.save(); c.translate(X0+x*S+S/2+a*(1-e),Y0+y*S+S/2+b*(1-e)); c.rotate(r*(1-e)); c.scale(g,g); c.translate(-x*S-S/2,-y*S-S/2); l,t=x*S,y*S; c.move_to(l,t)
            edge(c,l,t,l+S,t,hz[y][x] if y else 0); edge(c,l+S,t,l+S,t+S,vt[y][x+1] if x<nx-1 else 0); edge(c,l+S,t+S,l,t+S,-hz[y+1][x] if y<ny-1 else 0); edge(c,l,t+S,l,t,-vt[y][x] if x else 0); c.close_path()
            c.set_source_surface(im,0,0); c.fill_preserve(); c.col(I,.8 if q<D else .12); c.set_line_width(4); c.stroke(); c.restore()
        c.restore()
    return D,E,pal,dr,[(0,'hit')]+[(2.1+i*.5,'pop') for i in range(12)]+[(D,'hit'),(F,'hit'),(F-.1,'whoosh')]
TP=dict(count=count,type=typ,chat=chat,draft=draft,steps=steps,poll=poll,letter=letter,notif=notif,puzzle=puzzle)
STL={'count':['house','jersey','funk','trap'],'type':['doira','trap'],'chat':['funk','jersey'],'draft':['trap','doira'],'steps':['house','funk'],'poll':['jersey','house'],'letter':['doira','doira','trap'],'notif':['trap','house'],'puzzle':['funk','doira']}
_n={}
for i,p in enumerate(POSTS): k=p['tpl']; p['style']=STL[k][_n.get(k,0)%len(STL[k])]; _n[k]=_n.get(k,0)+1; p['i']=i
def scene(post):
    i=post['i']; rng=random.Random(i*7+1); D,E,pal,dr,ev=TP[post['tpl']](post['pal'],post['data'],rng); b=60/audio.STY[post['style']]['bpm']; TOT=E+6
    hits=sorted({q for q,k in ev if k=='hit'}|{D,E}); ek='V' if pal(E-.1)!='V' else 'D'
    R=random.Random(i+50); parts=[[(R.uniform(0,6.283),R.uniform(500,1750),R.uniform(16,46),R.choice((PK,GD,I,G,V)),R.uniform(-9,9),R.random()<.6) for _ in range(46)] for _ in range(3)]
    def frame(c,t):
        q=t/b; end=q>=E; k=ek if end else pal(q); s=SC[k]; sec=sum(q>=h for h in (D,E))
        lh=max([h for h in hits if h<=q],default=-9); uh=(q-lh)*b; big=lh in(D,E)
        background(c,s,(i+sec*2)%5,q)
        beat=math.exp(-6*(q%1))*(.028 if q>=D else .014); z=1+beat+(.13 if big else .05)*math.exp(-9*uh); sh=(26 if big else 9)*math.exp(-8*uh)
        c.save(); c.translate(W/2+sh*math.sin(uh*70),H/2+sh*math.cos(uh*83)); c.scale(z,z); c.rotate(.008*math.sin(q*math.pi/2)); c.translate(-W/2,-H/2)
        if not end: dr(c,q,s)
        else:
            u=q-E; e=eo(u/.8); g=1+2.2*(1-e); c.save(); c.translate(W/2,800); c.scale(g,g); put(c,'word_'+s['lg'],0,0,860,cl(u/.2)); c.restore()
            words(c,s,'Ichida hissiyot bor',1060,82,u-1,.5,rows=1,hot=False)
            if u>2: k=ov(u-2,.5)*(1+.06*math.exp(-4*(q%1))); c.save(); c.translate(W/2,1240); c.scale(k,k); c.rr(-330,-82,660,164,82); c.col(s['hot'] if s['hot']!=PK else I); c.fill(); c.text('qutim.uz',0,30,800,92,O); c.restore()
            if u>2.5: c.text('Telegram: @qutimuzbot',W/2,1410,800,48,s['fg'])
        c.restore()
        if lh in(D,E) or (lh>0 and post['tpl']=='type'):
            pk=parts[hits.index(lh)%3]; r=60+uh*2600
            if uh<.6: c.new_path(); c.arc(W/2,930,r,0,7); c.set_line_width(max(1,46*(1-uh/.6))); c.col(s['hot'],cl(1-uh/.6)); c.stroke()
            if big and uh<1.7:
                for a,v,sz,col,sp,isst in pk:
                    dd=v*(1-math.exp(-2.6*uh)); x=W/2+dd*math.cos(a); y=930+dd*math.sin(a)*1.15+520*uh*uh; al=cl((1.7-uh)/.5)
                    if col==s['bg']: col=I
                    if isst: star(c,x,y,sz,col,al)
                    else: c.new_path(); c.save(); c.translate(x,y); c.rotate(sp*uh); c.scale(1,abs(math.cos(sp*uh*1.7))+.15); c.rr(-sz*.6,-sz*.3,sz*1.2,sz*.6,5); c.col(col,al); c.fill(); c.restore()
        if big and uh<.14: c.col(I,.55*(1-uh/.14)); c.paint()
        if not end and not(post['tpl']=='count' and q<4): put(c,'word_'+s['lg'],W/2,262,300)
    return TOT*b,frame,(post['style'],TOT,D,E,i,ev)
def cover(post):
    b=60/audio.STY[post['style']]['bpm']; D,E,*_=TP[post['tpl']](post['pal'],post['data'],random.Random(post['i']*7+1))
    q={'count':E-.6,'type':3.4,'letter':E-.6,'poll':D+4.4,'puzzle':D+2,'steps':3.4}.get(post['tpl'],D+3.4 if post['tpl']!='notif' else D+4); return int(q*b*1000)
def still(post,t,path): s,c=surf(); scene(post)[1](c,t); s.write_to_png(path)
def make(post,out='videos'):
    os.makedirs(out,exist_ok=True); dst=f'{out}/{post["id"]}.mp4'; dur,fr,m=scene(post); wav=dst+'.wav'; audio.write(wav,audio.build(*m))
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',wav,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','12M','-bufsize','20M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',dst],stdin=subprocess.PIPE)
    s,c=surf()
    for k in range(int(dur*F)): c.save(); fr(c,k/F); c.restore(); s.flush(); q.stdin.write(s.get_data())
    q.stdin.close()
    if q.wait(): raise RuntimeError(dst)
    os.remove(wav); return dst
if __name__=='__main__':
    ids=sys.argv[1:]; L=[p for p in POSTS if not ids or p['id'] in ids]
    with Pool(os.cpu_count()) as po:
        for d in po.imap_unordered(make,L): print(d,flush=True)
