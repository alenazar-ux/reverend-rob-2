# Geräusche für Reverend Rob 2: ein gemeinsames Klangband (toene.mp3) plus Sprungliste (toene.json)
import numpy as np, sys, json, subprocess, os
from musik import *
def R(a,b): return RG.uniform(a,b)
def rau(d): return RG.uniform(-1,1,int(d*SR))
def leg(*teile): # (Klang, Startzeit, Lautstärke)
    n=max(int(t*SR)+len(y) for y,t,g in teile); o=np.zeros(n)
    for y,t,g in teile: i=int(t*SR); o[i:i+len(y)]+=y*g
    return o
def hallen(y,d=.9,g=.35,hell=4500): n=int(d*SR); t=np.arange(n)/SR; ir=bp(RG.normal(0,1,n)*np.exp(-t*(6/d)),150,hell,1); ir/=np.sqrt((ir**2).sum()); w=fftconvolve(y,ir); w[:len(y)]+=0; o=w*g; o[:len(y)]+=y; return o
def schuss(k=1):
    t=T(.6); y=np.tanh((np.sin(2*np.pi*(38*t+3.1*(1-np.exp(-t*30))))*np.exp(-t*9)*1.7+bp(rau(.6),60,7000,1)*np.exp(-t*19)*2.3+bp(rau(.6),2200)*np.exp(-t*85)*1.6)*2.3*k); return hallen(y,.8,.42,3000)
def klick(fr,d=.05,g=1): t=T(d); return bp(rau(d),fr*.6,fr*1.6,1)*np.exp(-t*90)*g+np.sin(2*np.pi*fr*t)*np.exp(-t*70)*.3*g
def matsch(k=1,d=.55):
    t=T(d); y=np.sin(2*np.pi*(40*t+1.9*(1-np.exp(-t*26))))*np.exp(-t*14)*1.5+bp(rau(d),90,2600,1)*np.exp(-t*24)*1.7
    for _ in range(int(9*k)+3): 
        q=R(.01,.3); dd=R(.04,.1); tt=T(dd); fr=R(260,1100); z=bp(rau(dd),fr*.7,fr*1.5,1)*np.hanning(len(tt))*R(.8,2); i=int(q*SR); y[i:i+len(z)]+=z[:max(0,len(y)-i)]
    return np.tanh(y*1.5*k)*env(len(y),.001,.08)
def stoehn(p=1,d=1.1,rauh=.3,auf=1.25):
    t=T(d); u=t/d; fr=72*p*(1+(auf-1)*np.sin(np.pi*u)**1.3)*(1+.03*np.sin(2*np.pi*5*t)); jit=1+.09*np.interp(t,np.linspace(0,d,int(d*40)),RG.normal(0,1,int(d*40))); q=saw(np.maximum(fr*jit,20),t)+rauh*rau(d)[:len(t)]; q*=1+.55*np.sin(2*np.pi*R(21,31)*t)
    o=np.zeros(len(t)); 
    for F0,F1,g,b in((R(430,620),R(300,420),1,.16),(R(900,1300),R(760,950),.6,.13),(2400,2200,.2,.12)):
        k=8; seg=len(t)//k
        for i in range(k): 
            fc=F0+(F1-F0)*i/k; w=np.zeros(len(t)); a=max(0,(i-1)*seg); b_=min(len(t),(i+2)*seg); w[a:b_]=np.hanning(b_-a); o+=bp(q*w,fc*(1-b),fc*(1+b),1)*g
    return np.tanh(o*3.2)*np.sin(np.pi*np.clip(u*1.02,0,1))**.5
def glas(): y=bp(rau(.9),1800)*np.exp(-T(.9)*14)*1.2; return leg((y,0,1),*[(np.sin(2*np.pi*R(2200,7800)*T(.25))*np.exp(-T(.25)*R(14,40)),R(0,.5)**1.5,R(.1,.35)) for _ in range(36)])
def bumm(): 
    t=T(1.9); y=np.tanh((np.sin(2*np.pi*(26*t+4.5*(1-np.exp(-t*14))))*np.exp(-t*3.4)*2.2+bp(rau(1.9),40,2600,1)*np.exp(-t*4.2)*2.6+bp(rau(1.9),2500)*np.exp(-t*30))*2.2); return hallen(y,1.4,.3,2000)
def donner(): d=3.4; t=T(d); return np.tanh(bp(rau(d),28,420,1)*(np.exp(-t*1.2)*(1+1.2*np.interp(t,np.linspace(0,d,26),R(0,1)*RG.uniform(0,1,26))))*4.5+bp(rau(d),800,3500,1)*np.exp(-t*11)*1.1)*env(len(t),.01,.6)
K={}
def add(n,*v): K[n]=v
add('schuss',schuss(),schuss(.95)); add('schuss2',schuss(1.5)); add('pump',leg((klick(1500),0,.9),(klick(700,.07),.02,.8),(klick(2200),.14,1),(klick(900,.08),.155,.9)))
add('laden',klick(2500,.05)*.8); add('leer',klick(3200,.03)); add('huelse',leg(*[(np.sin(2*np.pi*q*T(.12))*np.exp(-T(.12)*45),t,g) for q,t,g in((3900,0,.5),(4600,.09,.35),(4100,.16,.2))]))
add('matsch',matsch(.8),matsch(1),matsch(.9)); add('platz',matsch(1.5,.8),matsch(1.6,.8)); add('stoehn',*[stoehn(R(.8,1.25),R(.8,1.4)) for _ in range(5)]); add('kreisch',*[stoehn(R(3.2,4.2),R(.7,1.1),.5,1.5) for _ in range(2)]); add('bruell',hallen(stoehn(.62,1.9,.6,1.35),1.2,.5,2200))
add('sprung',bp(rau(.16),300,1500,1)*np.hanning(int(.16*SR))*.8); add('land',leg((np.tanh(np.sin(2*np.pi*70*T(.12))*np.exp(-T(.12)*30)*1.5),0,.8),(bp(rau(.12),200,1800,1)*np.exp(-T(.12)*40),0,.7)))
add('schritt',*[leg((bp(rau(.07),150,R(800,1600),1)*np.exp(-T(.07)*60),0,.9),(np.sin(2*np.pi*80*T(.06))*np.exp(-T(.06)*50),0,.5)) for _ in range(4)])
add('aua',*[stoehn(R(1.9,2.2),.34,.25,.8) for _ in range(2)]); add('tot',hallen(stoehn(1.6,1.3,.3,.6),.9,.3))
add('kreuz',leg(*[(np.sin(2*np.pi*q*T(.5))*np.exp(-T(.5)*9),t,g) for q,t,g in((1318.5,0,.5),(1975.5,.06,.5),(2637,.06,.2))])); add('leben',leg(*[(np.sin(2*np.pi*q*T(.9))*np.exp(-T(.9)*5),i*.09,.4) for i,q in enumerate((659,784,988,1319,1568))])); add('beute',leg(*[(np.sin(2*np.pi*q*T(.4))*np.exp(-T(.4)*8),i*.06,.5) for i,q in enumerate((523,784,1047))]))
add('speicher',hallen(leg((glocke('E5',2),0,.8),(glocke('B5',1.6),.14,.5)),1.3,.3)); add('glocke',hallen(glocke('E3',4.5)*1.3,2.5,.5)); add('glas',glas()); add('bumm',bumm(),bumm()); add('holz',leg(*[(klick(R(250,900),.09),R(0,.16),R(.8,1.5)) for _ in range(11)],(np.sin(2*np.pi*90*T(.14))*np.exp(-T(.14)*26),0,1.2)))
add('blech',leg((amboss(),0,.8),(bp(rau(.3),400,3000,1)*np.exp(-T(.3)*20),0,1))); add('wurf',bp(rau(.3),500,2400,1)*np.hanning(int(.3*SR))*.7); add('zisch',bp(rau(1.1),1600,7000,1)*np.exp(-T(1.1)*3.6)*env(int(1.1*SR),.02,.3)*.9); add('feuer',bp(rau(1.0),70,1500,1)*np.sin(np.pi*T(1.0))**.6*1.3)
add('spuck',leg((bp(rau(.22),300,1400,1)*np.hanning(int(.22*SR)),0,1.3),(matsch(.5,.3),.1,.4))); add('knarz',leg(*[(saw(R(70,120)*np.ones(int(.12*SR)),T(.12))*np.hanning(int(.12*SR)),i*.11,R(.15,.35)) for i in range(6)]))
d=1.6; t=T(d); add('hupe',hallen(sum(saw(q*np.ones(len(t)),t) for q in(277,370,466))*.22*env(len(t),.05,.25),1.2,.5,2600)); d=2.6; t=T(d); add('zug',np.tanh(bp(rau(d),50,900,1)*3.2*np.sin(np.pi*t/d)**1.2*(1+.5*np.sign(np.sin(2*np.pi*7*t)))+bp(rau(d),2500,6000,1)*.3*np.sin(np.pi*t/d)**2))
add('donner',donner()); add('klick',klick(1200,.05)); add('wumm',hallen(np.tanh(np.sin(2*np.pi*(34*T(1.1)+2.5*(1-np.exp(-T(1.1)*20))))*np.exp(-T(1.1)*4)*2),1.4,.4,1200)); add('erde',np.tanh(bp(rau(1.7),30,260,1)*4*np.sin(np.pi*T(1.7)/1.7)+leg(*[(klick(R(200,600),.1),R(0,1.5),R(.5,1.2)) for _ in range(20)],(np.zeros(int(1.7*SR)),0,0))[:int(1.7*SR)]))
j=leg(*[(gitarre(pow_(n),d_,False,12),q,.6) for n,q,d_ in(('E3',0,.22),('E3',.25,.22),('G3',.5,.3),('A3',.85,.3),('B3',1.2,.55),('E4',1.8,1.9))],*[(orgel(n,1.9),1.8,.25) for n in('E4','G#4','B4','E5')],(crash(),1.8,.7),*[(kick(),q,.8) for q in(0,.25,.5,.85,1.2,1.8)]); add('sieg',hallen(j,1.5,.3)); add('ende',hallen(leg(*[(orgel(n,1.1,(1,.8,.6,.5,.3,.2,.1)),i*.55,.5) for i,n in enumerate(('E4','D4','C4','B3'))],(glocke('E3',3.5),2.2,1.0)),2,.4)); add('melo',hallen(leg(*[(np.sin(2*np.pi*q*T(1.6))*np.exp(-T(1.6)*3.4),i*.07,.45) for i,q in enumerate((523.25,783.99,1046.5,1567.98))]),1.4,.3))
LAUT=dict(schuss=1,schuss2=1,bumm=1,platz=.95,matsch=.8,bruell=.95,sieg=.9,wumm=.9,erde=.8,zug=.8,donner=.8,hupe=.6,glocke=.8,speicher=.7,holz=.7,blech=.6,stoehn=.55,kreisch=.55,aua=.75,tot=.8,pump=.6,kreuz=.45,leben=.6,beute=.55,glas=.6,schritt=.28,sprung=.35,land=.5,huelse=.2,laden=.35,leer=.4,wurf=.5,zisch=.6,feuer=.6,spuck=.7,knarz=.4,klick=.4,ende=.8,melo=.6)
z=sys.argv[1]; band=[]; pos=.05; J={}
for n,v in K.items():
    J[n]=[]
    for y in v: y=np.asarray(y)[:int(5*SR)]; y=y/(np.abs(y).max()+1e-9)*LAUT[n]*.95; J[n].append([round(pos,4),round(len(y)/SR,4)]); band+=[y,np.zeros(int(.08*SR))]; pos+=len(y)/SR+int(.08*SR)/SR
y=np.concatenate([np.zeros(int(.05*SR))]+band); (y*32767).astype('<i2').tofile('/tmp/t.raw'); subprocess.run(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','/tmp/t.raw','-b:a','80k',f'{z}/toene.mp3'],check=True); json.dump(J,open(f'{z}/toene.json','w'),separators=(',',':')); print(round(pos,1),'s',os.path.getsize(f'{z}/toene.mp3')//1024,'KB',len(J))
