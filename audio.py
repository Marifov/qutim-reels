"""QUTIM musiqasi: 5 uslub (house, doira, trap, funk, jersey). Hammasi shu kodda sintez qilinadi, litsenziya kerak emas."""
import numpy as np, wave
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100
STY={'house':dict(bpm=126,k=[0,4,8,12],c=[4,12],o=[2,6,10,14]),'doira':dict(bpm=116,k=[0,6,8],c=[4,12],o=[]),'trap':dict(bpm=144,k=[0,7,10],c=[8],o=[6]),
     'funk':dict(bpm=120,k=[0,3,8,10],c=[4,12],o=[14]),'jersey':dict(bpm=138,k=[0,4,8,11,14],c=[4,12],o=[2,10])}
T=lambda d:np.arange(int(d*SR))/SR
f0=lambda m:440*2**((m-69)/12)
def flt(x,kind,fc,o=2): return sosfilt(butter(o,fc,kind,fs=SR,output='sos'),x)
def saw(h,d,det=(0,.007,-.007,.013)):
    t=T(d); return sum(2*((t*h*(1+q)+i*.31)%1)-1 for i,q in enumerate(det))/len(det)
def ks(h,d,g=.996,r=None):   # Karplus-Strong: dutor/dombra torі
    n=int(d*SR); N=max(2,int(SR/h-.5)); x=np.zeros(n); x[:N]=r.uniform(-1,1,N); a=np.zeros(N+2); a[0]=1; a[N]=-g*.5; a[N+1]=-g*.5
    return lfilter([1],a,x)*np.minimum(1,(n-np.arange(n))/2000)
def build(style,beats,drop,end,seed,ev):
    S=STY[style]; b=60/S['bpm']; st=b/4; n=int(beats*b*SR); L=n+SR*3; r=np.random.default_rng(seed)
    dr,mu,ld,fx=(np.zeros((L,2)) for _ in range(4))
    def put(bus,t,s,g=1,pan=0):
        i=int(t*SR)
        if i<0 or i>=L: return
        s=s[:L-i]; bus[i:i+len(s),0]+=s*g*min(1,1-pan); bus[i:i+len(s),1]+=s*g*min(1,1+pan)
    x=T(.42); kick=np.sin(6.2832*(47*x+4.6*(1-np.exp(-38*x))))*np.exp(-7.5*x); kick[:200]+=r.normal(size=200)*.35*np.linspace(1,0,200)
    x=T(.28); ns=r.normal(size=len(x)); clap=flt(ns,'band',[900,5200])*(np.exp(-22*x)+.8*np.exp(-160*abs(x-.012))+.7*np.exp(-160*abs(x-.024))); snare=clap*.8+np.sin(6.2832*190*x)*np.exp(-26*x)*.55
    x=T(.05); hat=flt(r.normal(size=len(x)),'high',7500)*np.exp(-75*x); x=T(.24); oh=flt(r.normal(size=len(x)),'high',6500)*np.exp(-13*x)
    x=T(.5); bum=(np.sin(6.2832*(88*x+1.1*(1-np.exp(-30*x))))*np.exp(-9*x)+.25*flt(r.normal(size=len(x)),'band',[200,900])*np.exp(-40*x)); x=T(.18); bak=flt(r.normal(size=len(x)),'band',[1500,7000])*np.exp(-38*x)+.5*np.sin(6.2832*410*x)*np.exp(-42*x); jing=flt(r.normal(size=len(x)),'high',8000)*np.exp(-20*x)
    root={'house':45,'doira':50,'trap':42,'funk':43,'jersey':46}[style]+int(r.integers(-1,3)); hij=style=='doira'
    prog=[[(0,4,7),(1,5,8),(0,4,7),(-2,1,5)],[(0,4,7),(5,8,12),(1,5,8),(0,4,7)]][seed%2] if hij else [[(0,3,7),(-4,0,3),(3,7,10),(-2,2,5)],[(0,3,7),(5,8,12),(-4,0,3),(-2,2,5)],[(0,3,7),(3,7,10),(5,8,12),(-4,0,3)]][seed%3]
    sc=[0,1,4,5,7,8,10,12,13,16] if hij else [0,3,5,7,10,12,15,17,19]
    # takrorlanadigan riff: 2 taktli savol-javob
    rh=[[0,3,6,8,11,14],[0,2,3,6,8,10,12],[0,3,4,7,10,12,14],[0,2,4,6,7,10,12,14]][seed%4]
    walk=[int(v) for v in np.clip(np.cumsum(r.choice([-2,-1,1,1,2],len(rh)))+3,0,len(sc)-1)]; ans=walk[:-2]+[max(0,walk[-2]-1),0 if hij else 2]
    env=np.ones(L); nb=int(np.ceil(beats/4))+1
    for bar in range(nb):
        for s in range(16):
            q=bar*4+s/4; t=q*b
            if q>=beats: break
            main=q>=drop; tail=q>=end+1; ghost=r.random()
            if main and not tail:
                if s in S['k']:
                    put(dr,t,kick,.66); i=int(t*SR); w=int(.24*SR); e=1-.78*np.exp(-np.arange(w)/(.075*SR)); env[i:i+w]=np.minimum(env[i:i+w],e[:len(env[i:i+w])])
                if s in S['c']: put(dr,t,snare if style in('trap','funk') else clap,.70)
                if s in S['o']: put(dr,t,oh,.17,.25)
                put(dr,t+(.012 if s%2 else 0),hat,(.17 if s%2==0 else .09),-.25)
                if style=='trap' and s in(14,15,6): [put(dr,t+j*st/3,hat,.12,.3) for j in range(3)]
            if hij and not tail:
                g=1 if main else .75
                if s in(0,6,10): put(dr,t,bum,.46*g)
                if s in(3,4,8,12,14): put(dr,t,bak,.46*g,.2); put(dr,t,jing,.12*g,-.3)
                elif ghost<.55: put(dr,t,bak,.10*g,-.2)
            if not main and not hij and s in(4,12): put(dr,t,clap,.22)
            if not main and s%2==0: put(dr,t,hat,.09,-.25)
            # tezlashuvchi baraban: portlashdan oldin
            if drop>=4 and drop-2<=q<drop: put(dr,t,snare,.12+.30*(q-drop+2)/2); (q>=drop-1) and put(dr,t+st/2,snare,.12+.3*(q-drop+2)/2)
        ch=prog[bar%4]; t0=bar*4*b
        if bar*4>=beats: break
        if bar*4<end+1 or 1:
            for s in {'house':[2,6,10,14],'doira':[0,8],'trap':[0],'funk':[0,3,6,11],'jersey':[0,3,6,10,12]}[style]:
                q=bar*4+s/4
                if q>=end+2: continue
                d={'trap':4*b,'doira':1.9*b}.get(style,.24); x=T(d); e=np.minimum(1,x*250)*(np.exp(-2.2*x) if d>1 else np.exp(-7*x))
                for j,m in enumerate(ch): put(mu,q*b,flt(saw(f0(root+12+m+(12 if j==0 and style!='trap' else 0)),d),'low',3800)*e,.25 if d<1 else .15,(-.5,.45,0)[j])
        for s in {'house':[2,3,6,7,10,11,14,15],'doira':[0,6,8,11],'trap':S['k'],'funk':[0,2,3,7,8,10,13,14],'jersey':S['k']}[style]:
            q=bar*4+s/4
            if q<drop or q>=end+1: continue
            m=root-12+ch[0]+(12 if (style=='funk' and s in(3,10,14)) else 0)
            if m<33: m+=12
            d=.55 if style in('trap','jersey') else .2 if style!='doira' else .4; x=T(d); h=f0(m)
            v=np.tanh(2.6*np.sin(6.2832*h*x+(.9*np.exp(-30*x) if style=='trap' else 0)))*np.exp(-(3 if d>.3 else 7)*x)+(.35*flt(saw(h,d),'low',1100)*np.exp(-9*x) if d<.5 else 0)
            put(mu,q*b,v*np.minimum(1,x*400)*np.minimum(1,(d-x)*60),.24)
        mel=walk if bar%2==0 else ans
        for s,w in zip(rh,mel):
            q=bar*4+s/4
            if q>=end+1: continue
            m=root+24+sc[w]; h=f0(m); pan=.3 if s%4 else -.3; p=q*b
            if style=='doira':
                for j in range(2): put(ld,p+j*st/2,ks(h/ (1 if m<78 else 2),.7,.995,r),.55 if j==0 else .33,pan)
            elif style=='trap':
                x=T(.38); put(ld,p,flt(np.sign(np.sin(6.2832*h*x))+np.sign(np.sin(6.2832*h*1.48*x)),'band',[500,5200])*np.exp(-11*x),.13,pan)
            elif style=='jersey':
                x=T(.22); v=saw(h/2,.22); put(ld,p,(flt(v,'band',[650,1150])*1.6+flt(v,'band',[1900,2900]))*np.minimum(1,x*120)*np.exp(-6*x),.30,pan)
            elif style=='funk':
                x=T(.2); put(ld,p,flt(np.sign(np.sin(6.2832*h*x+.25*np.sin(6.2832*6*x))),'low',4200)*np.exp(-9*x)*np.minimum(1,x*300),.15,pan)
            else:
                x=T(.5); put(ld,p,np.sin(6.2832*h*x+2.2*np.exp(-9*x)*np.sin(6.2832*2*h*x))*np.exp(-7*x)*np.minimum(1,x*400),.26,pan)
    # riser + zarba
    rl=min(drop,4)*b
    if rl>1:
        x=T(rl); z=r.normal(size=len(x)); u=x/rl; put(fx,drop*b-rl,(flt(z,'band',[400,2500])*(1-u)+flt(z,'high',3000)*u)*u**2.2,.26); put(fx,drop*b-rl,np.sin(6.2832*(180*x+520*x*x/rl/1.6))*u**2,.07)
    def boom(t,g):
        x=T(1.4); put(fx,t,np.sin(6.2832*(36*x+9*(1-np.exp(-10*x))))*np.exp(-3.2*x),.8*g); x=T(1.6); put(fx,t,flt(r.normal(size=len(x)),'high',3500)*np.exp(-3*x),.16*g)
    boom(drop*b,1); boom(end*b,1)
    for m in (0,)+tuple(prog[0][1:])+(12,): put(ld,end*b,ks(f0(root+12+m),2.2,.998,r) if hij else saw(f0(root+12+m),2.0)*np.exp(-2.4*T(2.0))*.5,.28)
    for q,k in ev:
        t=q*b
        if k=='pop': x=T(.11); put(fx,t,np.sin(6.2832*(480*x+2600*x*x))*np.exp(-30*x),.24,r.uniform(-.3,.3))
        if k=='tick': x=T(.03); put(fx,t,flt(r.normal(size=len(x)),'band',[2500,6000])*np.exp(-190*x),.20,r.uniform(-.2,.2))
        if k=='bell':
            x=T(.8); [put(fx,t,np.sin(6.2832*h*x)*np.exp(-6*x),g) for h,g in((1318.5,.16),(1975.5,.11))]
        if k=='hit' and abs(q-drop)>.1 and abs(q-end)>.1: x=T(.5); put(fx,t,np.sin(6.2832*(44*x+6*(1-np.exp(-18*x))))*np.exp(-7*x),.55); put(fx,t,clap,.22)
        if k=='whoosh': x=T(.36); put(fx,t-.2,flt(r.normal(size=len(x)),'band',[700,5000])*np.sin(np.pi*x/.36)**2,.30)
        if k=='glitch': x=T(.2); put(fx,t,np.sign(np.sin(6.2832*(900*x-1500*x*x)))*(np.sin(6.2832*31*x)>0)*np.exp(-6*x),.09)
    wet=mu*1.25+ld*2.3; qn=np.arange(L)/SR/b; m=np.clip((qn-(drop-4))/4,0,1)**2*.6; m[qn>=drop]=1
    lo=np.stack([flt(wet[:,c],'low',750) for c in(0,1)],1); wet=lo*(1-m)[:,None]*1.25+wet*m[:,None]
    ir=r.normal(size=(int(1.3*SR),2))*np.exp(-5*T(1.3))[:,None]; rv=np.stack([fftconvolve(flt(ld[:,c]+.35*mu[:,c]+.3*fx[:,c],'high',350),ir[:,c])[:L] for c in(0,1)],1)*.011
    a=dr*.95+(wet+rv)*env[:,None]*.95+fx; a=np.stack([flt(a[:,c],'high',30) for c in(0,1)],1)[:n]
    a*=np.minimum(1,(n-np.arange(n))/(SR*.7))[:,None]
    g=.27/np.sqrt((a[int(drop*b*SR):int(end*b*SR)]**2).mean()); a=np.tanh(a*g*1.15); return a*.87/np.abs(a).max()
def write(p,a):
    with wave.open(p,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype('<i2').tobytes())
