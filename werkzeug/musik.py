# Musik für Reverend Rob 2, komplett selbst erzeugt (numpy). Jede Spur ist eine nahtlose Schleife.
import numpy as np, sys, os, subprocess, json
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR=44100; RG=np.random.default_rng(7)
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'H':11,'B':11}
def f(n): # 'E4', 'F#3', 'Bb2'
    if isinstance(n,(int,float)): return 440*2**((n-69)/12)
    a=NN[n[0]]+(n.count('#')-n[1:].count('b')); return 440*2**((a+12*(int(n[-1])+1)-69)/12)
def m(n): a=NN[n[0]]+(n.count('#')-n[1:].count('b')); return a+12*(int(n[-1])+1)
def T(d): return np.arange(int(d*SR))/SR
def bp(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def env(n,a=.004,r=.03): e=np.ones(n); A=min(int(a*SR),n//2); R=min(int(r*SR),n//2); e[:A]*=np.linspace(0,1,A); e[n-R:]*=np.linspace(1,0,R); return e
def saw(fr,t,ph=0):
    p=np.cumsum(np.broadcast_to(fr,t.shape))/SR+ph; p%=1; y=2*p-1; dt=np.broadcast_to(fr,t.shape)/SR # PolyBLEP gegen Aliasing
    a=p<dt; q=p[a]/dt[a]; y[a]-=q+q-q*q-1; b=p>1-dt; q=(p[b]-1)/dt[b]; y[b]-=q*q+q+q+1; return y
def ks(fr,d,hell=.5,halt=.996): # gezupfte Saite
    n=int(d*SR); q=SR/fr-.5; N=int(q); w=q-N; L=N+2; x=np.zeros(n); b=lfilter([hell],[1,hell-1],RG.uniform(-1,1,L)); x[:min(L,n)]=b[:n]; h=np.convolve([1-w,w],[.5,.5])*halt # Verzögerung genau eine Periode
    return lfilter([1],np.concatenate([[1],np.zeros(N-1),-h]),x)
def cab(x): return bp(bp(x,95,4300,2)+.5*bp(x,700,1900,1),None,5200,2)
# ---------- Instrumente ----------
def gitarre(noten,d,daempf=False,drive=14,vib=0,bend=0):
    t=T(d); y=np.zeros(len(t))
    for n in noten:
        fr=f(n)*np.ones(len(t)); 
        if bend: fr=fr*2**(-bend/12*np.exp(-t*16))
        if vib: fr=fr*(1+vib*.012*np.sin(2*np.pi*5.6*t)*np.clip((t-.18)*4,0,1))
        y+=saw(fr,t,RG.random())+.6*saw(fr*1.004,t,RG.random())
    an=np.exp(-t*(17 if daempf else .9)); y=y*an/len(noten); y=bp(y,80); 
    if daempf: y=bp(y,None,1500,1)*1.5
    return cab(np.tanh(y*drive))*env(len(t),.003,.02 if daempf else .05)
def clean(n,d,trem=0): t=T(d); y=ks(f(n),d,.55,.9965); y=bp(y,90,3800,1); return y*(1+trem*np.sin(2*np.pi*5.2*t))*env(len(t),.001,.08)*1.3
def cembalo(n,d): t=T(d); y=ks(f(n),d,.95,.995)+.5*ks(f(n)*2,d,.95,.992); return bp(y,250,9000,1)*env(len(t),.001,.05)
def bass(n,d,drive=3.2,hell=900): t=T(d); fr=f(n); y=saw(fr,t)*.7+np.sin(2*np.pi*fr*t)*.9; y=np.tanh(y*drive*np.exp(-t*1.6))*.8; return bp(y,None,hell,2)*env(len(t),.003,.03)
def orgel(n,d,reg=(1,.8,.6,.5,.25,.3,.15),les=.5):
    t=T(d); y=np.zeros(len(t)); fr=f(n)
    for k,a in zip((.5,1,2,3,4,5,6,8),(.6,)+tuple(reg)): y+=a*np.sin(2*np.pi*fr*k*t+les*.25*k**.5*np.sin(2*np.pi*6.1*t+k))
    return y/3*env(len(t),.02,.09)
def pad(n,d,hell=1400): t=T(d); y=sum(saw(f(n)*2**(c/1200),t,RG.random()) for c in(-11,-4,5,12)); return bp(y,120,hell,2)/3*env(len(t),.25,.3)
def chor(n,d): 
    t=T(d); fr=f(n)*(1+.006*np.sin(2*np.pi*5*t)); y=sum(saw(fr*2**(c/1200),t,RG.random()) for c in(-9,0,8)); return (bp(y,520,760,2)*1.5+bp(y,980,1300,2)*.9+bp(y,2500,3000,2)*.25)*env(len(t),.12,.2)
def geige(n,d): t=T(d); fr=f(n)*(1+.007*np.sin(2*np.pi*5.8*t)*np.clip(t*5,0,1)); y=saw(fr,t)+.6*saw(fr*1.005,t,.3)+.5*saw(fr*.5,t,.1); return bp(y,220,5200,1)*env(len(t),.05,.09)*.6
def synth(n,d,hell=3600,dec=1.2): t=T(d); fr=f(n)*(1+.005*np.sin(2*np.pi*5.5*t)*np.clip((t-.15)*5,0,1)); y=saw(fr,t)+saw(fr*1.007,t,.4)+.5*np.sign(np.sin(2*np.pi*fr*.5*t)); return bp(y,120,hell,2)*np.exp(-t*dec)*env(len(t),.006,.05)*.5
def pfiff(n,d,von=None): 
    t=T(d); a=f(von) if von else f(n)*.94; fr=f(n)+(a-f(n))*np.exp(-t*22); fr=fr*(1+.011*np.sin(2*np.pi*5.4*t)*np.clip((t-.2)*3,0,1)); p=2*np.pi*np.cumsum(fr)/SR; y=np.sin(p)+.10*np.sin(2*p); return (y+.05*bp(RG.uniform(-1,1,len(t)),1200,4500,1))*env(len(t),.05,.12)
def glocke(n,d=4): t=T(d); fr=f(n); return sum(a*np.sin(2*np.pi*fr*k*t)*np.exp(-t*q) for k,a,q in((.5,.6,.7),(1,1,.9),(1.19,.6,1.2),(1.5,.45,1.5),(2,.6,1.7),(2.74,.35,2.6),(3.76,.2,4),(5.1,.1,6)))*.4*env(len(t),.002,.3)
def kick(k=1): t=T(.34); return np.tanh((np.sin(2*np.pi*(47*t+ 118/38*(1-np.exp(-t*38))))*np.exp(-t*9)+.5*bp(RG.uniform(-1,1,len(t)),1800,6000,1)*np.exp(-t*190))*2.1*k)*env(len(t),.0005,.05)
def snare(k=1): t=T(.3); return np.tanh((.75*np.sin(2*np.pi*(185*t+1.3*(1-np.exp(-t*45))))*np.exp(-t*20)+1.0*bp(RG.uniform(-1,1,len(t)),900,9500,1)*np.exp(-t*15))*1.9*k)*.8*env(len(t),.0005,.05)
def hat(auf=False): d=.3 if auf else .07; t=T(d); return bp(RG.uniform(-1,1,len(t)),7200)*np.exp(-t*(11 if auf else 60))*.55*env(len(t),.0005,.02)
def crash(): t=T(2.2); return bp(RG.uniform(-1,1,len(t)),3800)*np.exp(-t*2.1)*.5*env(len(t),.001,.3)
def tom(n='A2'): t=T(.4); fr=f(n); return np.tanh(np.sin(2*np.pi*(fr*t+fr/42*(1-np.exp(-t*28))))*np.exp(-t*7.5)*1.8)*env(len(t),.001,.05)
def amboss(): t=T(.7); return sum(a*np.sin(2*np.pi*q*t)*np.exp(-t*c) for q,a,c in((1870,.5,9),(2790,.5,11),(4130,.35,15),(5510,.25,20),(930,.4,12)))*.6+bp(RG.uniform(-1,1,len(t)),2000)*np.exp(-t*80)*.5
def clap(): t=T(.24); return bp(RG.uniform(-1,1,len(t)),900,3600,1)*(np.exp(-t*24)+sum(np.where((t>q),np.exp(-(t-q)*160),0) for q in(0,.012,.024)))*.6
class Spur:
    def __init__(s,bpm,takte,schlaege=4): s.b=60/bpm; s.n=int(round(takte*schlaege*s.b*SR)); s.S=schlaege; s.bus={}
    def add(s,y,beat,g=1,pan=0,bus='t',raum=0):
        i=int(round(beat*s.b*SR))%s.n; 
        for b,k in((bus,1),)+((('raum',raum),) if raum else ()):
            B=s.bus.setdefault(b,np.zeros((2,s.n))); l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414; idx=(i+np.arange(len(y)))%s.n
            np.add.at(B[0],idx,y*g*k*l); np.add.at(B[1],idx,y*g*k*r)
    def fertig(s,name,ziel,hall=1.9,hallhell=5200,laut=.92,br=112):
        n=int(hall*SR); t=np.arange(n)/SR; out=s.bus.get('t',np.zeros((2,s.n))).copy()
        R=s.bus.get('raum')
        if R is not None:
            for c in(0,1): ir=bp(RG.normal(0,1,n)*np.exp(-t*(6.2/hall)),180,hallhell,1); ir/=np.sqrt((ir**2).sum()); w=fftconvolve(R[c],ir)[:s.n+n]; out[c]+=w[:s.n]*1.0; out[c][:min(n,len(w)-s.n)]+=w[s.n:s.n+min(n,len(w)-s.n)]
        # Ducking durch die Bassdrum
        k=s.bus.get('kick')
        if k is not None:
            e=np.abs(k).max(0); e=lfilter([1],[1,-np.exp(-1/(SR*.07))],e); e=e/e.max(); out*=1-.28*np.clip(e*1.3,0,1); out+=k
        out=np.stack([bp(np.concatenate([c[-SR:],c]),32)[SR:] for c in out]); out/=np.sqrt((out**2).mean()); out=np.tanh(out*.27*laut)*1.02; out*=.95/np.abs(out).max()
        r=int(.3*SR); y=np.concatenate([out[:,-r:],out,out[:,:r]],1); p=f'{ziel}/{name}'; (y.T*32767).astype('<i2').tofile(p+'.raw')
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i',p+'.raw','-b:a',f'{br}k',p+'.mp3'],check=True); os.remove(p+'.raw'); print(name,round(s.n/SR,3),'s',os.path.getsize(p+'.mp3')//1024,'KB RMS',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),flush=True); return s.n/SR
MOT=[('E5',0,1.5),('D5',1.5,.5),('B4',2,1),('G4',3,1),('A4',4,1.5),('B4',5.5,.5),('G4',6,1),('E4',7,1),('E5',8,1.5),('G5',9.5,.5),('F#5',10,1),('D5',11,1),('E5',12,3.2)]
MOT2=[('G5',0,1),('F#5',1,.5),('E5',1.5,1.5),('D5',3,1),('E5',4,1),('D5',5,.5),('B4',5.5,2),('C5',8,1),('D5',9,1),('E5',10,1),('G5',11,1),('F#5',12,1.5),('D#5',13.5,.5),('E5',14,1.9)]
def motiv(s,ins,start,g,tr=0,M=MOT,k=1,pan=0,raum=.3,**kw):
    for n,b,d in M: s.add(ins(m(n)+tr,d*k*s.b*.96,**kw),start+b*k,g,pan,raum=raum)
def pow_(n): a=m(n); return [a,a+7,a+12]
def drums(s,takt0,n,art='rock',hh=True,fill=True,g=1):
    for b in range(n):
        o=(takt0+b)*s.S
        K,Sn={'rock':([0,1.5,2.5],[1,3]),'voll':([0,.75,1.5,2,2.75,3.5],[1,3]),'vier':([0,1,2,3],[1,3]),'galopp':([0,.5,.75,1,1.5,1.75,2,2.5,2.75,3,3.5,3.75],[1,3]),'doppel':(list(np.arange(0,4,.25)),[1,3]),'halb':([0,.75,2.5],[2]),'bruch':([0,1.25,2.5],[1,2.25,3]),'ind':([0,1,2,3],[1,3])}[art]
        for q in K: s.add(kick(),o+q,.95*g,bus='kick')
        for q in Sn:
            if fill and b==n-1 and q==Sn[-1]: continue
            s.add(snare(),o+q,.8*g,raum=.16)
        if fill and b==n-1:
            for i,q in enumerate((3,3.25,3.5,3.75)): s.add(tom(['D3','B2','A2','E2'][i]) if i else snare(),o+q,.8*g,[-.3,-.1,.2,.4][i],raum=.15)
        if hh:
            for q in np.arange(0,4,.5): s.add(hat(q%1==.5 and b%2==1 and q>2),o+q,.5*g*(1 if q%1==0 else .65),.25)
        if b==0: s.add(crash(),o,.55*g,-.3,raum=.1)
def riffgit(s,o,pat,g=.55,**k): # pat: (Note, Schlag, Länge, gedämpft)
    for n,b,d,p in pat:
        for pan in(-.85,.85): s.add(gitarre(pow_(n) if not p else pow_(n)[:2],d*s.b*(.96 if not p else .85),p,**k),o+b,g,pan,raum=.05)
Z={}
def spur(fn): Z[fn.__name__]=fn; return fn
@spur
def titel(z):
    s=Spur(84,16); ch=['E2','E2','C3','D3','E2','G2','A2','B2']*2; A={'E2':('E3','B3','E4','G4'),'C3':('C3','G3','C4','E4'),'D3':('D3','A3','D4','F#4'),'G2':('G3','B3','D4','G4'),'A2':('A2','E3','A3','C4'),'B2':('B2','F#3','B3','D#4')}
    for b,c in enumerate(ch):
        a=A[c]; 
        for i,q in enumerate((0,.5,1,1.5,2,2.5,3,3.5)): s.add(clean(a[[0,1,2,3,2,1,3,2][i]],1.7*s.b,.35),b*4+q,.42,[-.4,.4][i%2],raum=.34)
        s.add(bass(c if m(c)<48 else m(c)-12,3.6*s.b,2,420),b*4,.42)
        for i,q in enumerate((0,2.75,3)): s.add(tom('E2'),b*4+q,.55 if i==0 else .3,raum=.3)
        if b%4==0: s.add(glocke('E4'),b*4,.34,raum=.5)
        if b>7: [s.add(chor(m(x)+0,4*s.b),b*4,.13,p,raum=.3) for x,p in zip(a[1:],(-.5,0,.5))]
    motiv(s,pfiff,16,.26,raum=.5); motiv(s,pfiff,32,.24,raum=.5,M=MOT2); motiv(s,pfiff,48,.26,raum=.5); motiv(s,gitarre_lead,48,.20,-12,raum=.4); return s.fertig('titel',z,2.6,4200,.8)
def gitarre_lead(n,d): return gitarre([n],d,False,9,1,1)
@spur
def blutmeile(z):
    s=Spur(138,24); E=[('E2',0,.5,1),('E2',.5,.5,1),('G2',1,.5,0),('E2',1.5,.5,1),('A2',2,.75,0),('E2',2.75,.25,1),('Bb2',3,.25,0),('A2',3.25,.25,0),('G2',3.5,.5,0)]
    E2=[('E2',0,.5,1),('E2',.5,.5,1),('G2',1,.5,0),('E2',1.5,.5,1),('D3',2,1,0),('B2',3,1,0)]
    for b in range(24):
        o=b*4
        if b<8 or b>=16:
            pa=E2 if b%4==3 else E; riffgit(s,o,pa); [s.add(bass(n,d*s.b*.9),o+q,.62) for n,q,d,p in pa]
        else:
            c=['E2','G2','D2','A2','C3','G2','A2','B2'][b-8]; riffgit(s,o,[(c,0,1.5,0),(c,1.5,.5,1),(c,2,1.5,0),(c,3.5,.5,1)],.42); [s.add(bass(c if m(c)<46 else m(c)-12,.45*s.b),o+q,.6) for q in np.arange(0,4,.5)]
            t=m(c)+24; mi=c in('E2','A2','B2'); [s.add(orgel(t+x,3.9*s.b),o,.17,p,raum=.25) for x,p in((0,-.4),(3 if c in('E2','A2') else 4,0),(7,.4))]
    drums(s,0,8,'rock'); drums(s,8,8,'voll'); drums(s,16,8,'rock'); motiv(s,gitarre_lead,32,.36,0,MOT); motiv(s,gitarre_lead,48,.36,0,MOT2); motiv(s,pfiff,80,.16,12,raum=.5); return s.fertig('blutmeile',z)
@spur
def altstadt(z): # düsterer 6/8-Takt, d-Moll: 6 Schläge = Achtel
    s=Spur(264,24,6); ch=['D3','D3','Bb2','A2','D3','F3','G2','A2']*3; Q={'D3':(0,3,7),'Bb2':(0,4,7),'A2':(0,4,7),'F3':(0,4,7),'G2':(0,3,7)}
    for b,c in enumerate(ch):
        o=b*6; r=m(c); q=Q[c]; arp=[r+12,r+12+q[1],r+12+q[2],r+24,r+12+q[2],r+12+q[1]]
        for i,n in enumerate(arp): s.add(cembalo(n,2.2*s.b),o+i,.30,[-.5,.5][i%2],raum=.25)
        s.add(bass(r-12 if r>45 else r,2.7*s.b,2.4,600),o,.62); s.add(bass(r-5 if r>45 else r+7,2*s.b,2.4,600),o+3.0,.4)
        [s.add(orgel(r+12+x,5.9*s.b),o,.12 if b<8 else .17,p,raum=.4) for x,p in zip(q,(-.5,0,.5))]
        s.add(kick(),o,.85,bus='kick'); b>3 and s.add(snare(),o+3,.7,raum=.35); b%2 and s.add(kick(.7),o+4.5,.6,bus='kick'); [s.add(hat(),o+i,.34 if i%3 else .5,.3) for i in range(6)]
        if b>=16: [s.add(gitarre([r-12 if r>45 else r,r-5 if r>45 else r+7],2.8*s.b,False),o+i,.40,p) for i in(0,3) for p in(-.85,.85)]
        if b%8==0: s.add(glocke('D4'),o,.42,raum=.6); s.add(crash(),o,.35)
    def mo(st,ins,g,tr=-2): 
        for n,b,d in MOT: s.add(ins(m(n)+tr,d*3*s.b*.97),st+b*3,g,raum=.4)
    mo(48,geige,.40); mo(96,geige,.38); mo(96,gitarre_lead,.24,-14); return s.fertig('altstadt',z,2.7)
@spur
def hafen(z):
    s=Spur(116,20); R1=[('D2',0,.75,0),('D2',.75,.25,1),('D2',1.5,.5,1),('F2',2,.5,0),('D2',2.5,.5,1),('Ab2',3,.5,0),('G2',3.5,.5,0)]; R2=[('D2',0,.75,0),('D2',.75,.25,1),('D2',1.5,.5,1),('C3',2,1,0),('Bb2',3,1,0)]
    for b in range(20):
        o=b*4; pa=R2 if b%4==3 else R1; riffgit(s,o,pa,.5,drive=20); [s.add(bass(n,d*s.b*.9,5,1200),o+q,.66) for n,q,d,p in pa]
        for q in(.5,1.75,2.5,3.75): s.add(amboss(),o+q,.22,[-.6,.6][int(q)%2],raum=.4)
        if b>=8: [s.add(pad(n,4.1*s.b,1100),o,.20,p,raum=.3) for n,p in(('D4',-.5),('F4',.1),('A4' if b%4<2 else 'Ab4',.5))]
        for q in np.arange(0,4,.25): s.add(hat(),o+q,.26 if q%.5 else .42,-.2)
    drums(s,0,8,'ind',False); drums(s,8,12,'rock',False); motiv(s,lambda n,d:orgel(n,d,(1,.9,.3,.6,.1,.1,.1),1.1),32,.34,-14); motiv(s,gitarre_lead,48,.34,-2,MOT2); motiv(s,lambda n,d:synth(n,d,2400,.6),64,.2,-2); return s.fertig('hafen',z,1.8)
@spur
def daecher(z):
    s=Spur(148,24); ch=['F#2','D2','A2','E2']*6; Q={'F#2':(0,3,7),'D2':(0,4,7),'A2':(0,4,7),'E2':(0,4,7)}
    for b,c in enumerate(ch):
        o=b*4; r=m(c); q=Q[c]
        for i,x in enumerate(np.arange(0,4,.25)): s.add(bass(r+(12 if i%4==2 else 0),.23*s.b,4,1500),o+x,.5)
        for i,x in enumerate(np.arange(0,4,.25)): n=r+24+(list(q)+[12])[[0,1,2,3,2,1,2,3][i%8]]; s.add(synth(n,.3*s.b,5200,9),o+x,.30,.7*np.sin(i*.8),raum=.28)
        if b>=4: [s.add(pad(r+12+x+(12 if r<42 else 0),4.1*s.b,2400),o,.19,p,raum=.3) for x,p in zip(q,(-.6,0,.6))]
        if b>=16: [s.add(gitarre([r,r+7],3.8*s.b),o,.34,p) for p in(-.85,.85)]
        for x in(0,1,2,3): s.add(kick(),o+x,.9,bus='kick')
        for x in(1,3): s.add(snare(1.2),o+x,.78,raum=.55); s.add(clap(),o+x,.5,raum=.3)
        for x in np.arange(.5,4,1): s.add(hat(True),o+x,.4,.25)
        if b%8==7: [s.add(tom(n),o+3+i*.25,.8,-.4+i*.3,raum=.5) for i,n in enumerate(('F#3','D3','B2','F#2'))]
        if b%8==0: s.add(crash(),o,.5,raum=.2)
    motiv(s,lambda n,d:synth(n,d,4600,.5),32,.48,2,raum=.45); motiv(s,lambda n,d:synth(n,d,4600,.5),64,.46,2,raum=.45); motiv(s,gitarre_lead,80,.3,2,MOT2); motiv(s,lambda n,d:synth(n,d,4600,.5),80,.28,2,MOT2); return s.fertig('daecher',z,2.0)
@spur
def ubahn(z):
    s=Spur(164,24); ch=['C2','C2','Ab1','G1','C2','Eb2','F1','G1']*3
    for b,c in enumerate(ch):
        o=b*4; r=m(c); [s.add(bass(r+(0 if q!=2.5 else 7),d*s.b,6,700),o+q,.8) for q,d in((0,1.4),(1.5,.4),(2.5,.45),(3,.9))]
        K,Sn=([0,1.25,2.5],[1,3]) if b%2==0 else ([0,.75,2.25],[1,2.75,3.5]); [s.add(kick(),o+q,.9,bus='kick') for q in K]; [s.add(snare(1.1),o+q,.75 if q in(1,3) else .4,raum=.18) for q in Sn]
        for q in np.arange(0,4,.25): s.add(hat(),o+q,(.5 if q%1==0 else .24),.3)
        [s.add(pad(r+24+x,4.1*s.b,900),o,.25,p,raum=.4) for x,p in((0,-.5),(4 if c in('Ab1','Eb2') else 3,0),(7,.5))]
        if b%4==1: [s.add(synth('C6' if i%2 else 'Db6',.22*s.b,5000,6),o+2+i*.25,.10,-.5+i*.3,raum=.6) for i in range(4)]
        if b>=8: [s.add(gitarre([r+12,r+19],.7*s.b if q!=0 else 1.3*s.b,q!=0,18),o+q,.36,p) for q in(0,1.5,2.5,3,3.5) for p in(-.85,.85)]
        if b%8==0: s.add(crash(),o,.5,raum=.4); s.add(amboss(),o,.35,raum=.8)
        if b%2: s.add(amboss(),o+3.5,.14,.6,raum=.7)
    motiv(s,lambda n,d:synth(n,d,2600,.4),32,.32,-4,raum=.5); motiv(s,gitarre_lead,64,.34,-4); motiv(s,lambda n,d:chor(n,d)*1.3,80,.26,-4,MOT2,raum=.5); return s.fertig('ubahn',z,2.4)
@spur
def kathedrale(z):
    s=Spur(156,24); ch=['E2','C2','D2','B1','E2','G2','A2','B1']*3; Q={'E2':(0,3,7),'C2':(0,4,7),'D2':(0,4,7),'B1':(0,4,7),'G2':(0,4,7),'A2':(0,3,7)}
    for b,c in enumerate(ch):
        o=b*4; r=m(c); q=Q[c]
        for i in range(4): riffgit(s,o+i,[(r_(r),0,.5,i%2==1),(r_(r),.5,.25,1),(r_(r),.75,.25,1)],.46)
        [s.add(bass(r if r>35 else r+12,.2*s.b,4,1000),o+i+x,.55) for i in range(4) for x in(0,.5,.75)]
        for x,p in zip(q,(-.6,0,.6)): s.add(orgel(r+24+x,4*s.b,(1,1,.8,.8,.5,.5,.4),.3),o,.24,p,raum=.5); s.add(orgel(r+12+x,4*s.b,(1,.6,.4,.3,.2,.1,.1),.3),o,.12,-p,raum=.4)
        if b>=8: [s.add(chor(r+24+x,4*s.b),o,.24,p,raum=.5) for x,p in zip(q,(-.5,0,.5))]
        if b%4==0: s.add(glocke('E4'),o,.5,raum=.7)
    drums(s,0,8,'rock'); drums(s,8,8,'galopp'); drums(s,16,8,'galopp'); motiv(s,gitarre_lead,32,.36); motiv(s,lambda n,d:chor(n,d)*1.2,32,.2,0); motiv(s,gitarre_lead,64,.34); motiv(s,gitarre_lead,80,.36,0,MOT2); motiv(s,lambda n,d:orgel(n,d),80,.2,0,MOT2); return s.fertig('kathedrale',z,3.0)
def r_(r): 
    N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']; return N[r%12]+str(r//12-1)
@spur
def boss(z):
    s=Spur(174,24); A=[('E2',0,.5,1),('E2',.5,.25,1),('E2',.75,.25,1),('F2',1,.5,0),('E2',1.5,.5,1),('E2',2,.25,1),('E2',2.25,.25,1),('Bb2',2.5,.5,0),('A2',3,.5,0),('F2',3.5,.5,0)]; B=[('C2' if 0 else 'E2',0,2,0),('F2',2,2,0)]
    for b in range(24):
        o=b*4
        if 8<=b<16: c=['E2','F2','G2','F2','E2','C3','Bb2','B2'][b-8]; pa=[(c,0,1.5,0),(c,1.5,.25,1),(c,1.75,.25,1),(c,2,1.5,0),(c,3.5,.5,1)]
        else: pa=A if b%4!=3 else A[:5]+[('G2',2,.5,0),('Bb2',2.5,.5,0),('B2',3,1,0)]
        riffgit(s,o,pa,.56,drive=22); [s.add(bass(n,d*s.b*.9,5,1100),o+q,.6) for n,q,d,p in pa]
        if b>=8: [s.add(chor(n,4*s.b),o,.24,p,raum=.4) for n,p in(('E4',-.5),('G4' if b%2==0 else 'F4',0),('B4' if b%2==0 else 'Bb4',.5))]
        if b%8==0: s.add(glocke('E3'),o,.6,raum=.5)
    drums(s,0,4,'voll'); drums(s,4,4,'doppel'); drums(s,8,8,'galopp'); drums(s,16,8,'doppel'); motiv(s,gitarre_lead,32,.34); motiv(s,lambda n,d:orgel(n,d,(1,1,1,1,.8,.8,.6)),64,.22,0,MOT2); return s.fertig('boss',z,1.6)
if __name__=='__main__':
    z=sys.argv[1]; os.makedirs(z,exist_ok=True); p=f'{z}/musik.json'; L=json.load(open(p)) if os.path.exists(p) else {}
    for n in sys.argv[2:] or list(Z): L[n]=Z[n](z); json.dump(L,open(p,'w'))
