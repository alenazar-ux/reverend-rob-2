# Hindernisse, Plattformen und Fundstücke
import sys, os, json
from rendern import *; from haus import *
import szenen; from szenen import container, CF
W={}
def S(name,ppm=185,stim='neutral',k=.16,D=40,eye=.6):
    def d(fn): W[name]=(fn,stim,ppm,dict(k=k,D=D,eye=eye)); return fn
    return d
def kiste(B,x,z,s=.96,h=.90,m='holz:a87444'):
    B.box('dunkel',x+.05,x+s-.05,.06,s-.05,z+.03,z+h-.03); n=5
    for i in range(n): q=(h-.02)/n; B.box(m+':q',x+.03,x+s-.03,.03,s-.03,z+.01+i*q,z+(i+1)*q-.008)
    for a in(x,x+s-.11): B.box(m,a,a+.11,-.02,.06,z,z+h)
    for a in(z,z+h-.11): B.box(m+':q',x+.11,x+s-.11,-.015,.06,a,a+.11)
    B.rohr(m,(x+.14,0,z+.14),(x+s-.14,0,z+h-.14),.05); [B.box('farbe:4a4a46:.5',x+a,x+a+.04,-.035,-.02,z+b,z+b+.04) for a in(.035,s-.075) for b in(.035,h-.075)]
@S('kiste')
def _(B,R): kiste(B,0,0); return(-.05,1.16,-.03,1.0)
def fass(B,m,z=0,h=.9,r=.31,x=.31):
    B.zyl(m,x,r,z,z+h,r-.015,n=40); [B.zyl(m,x,r,z+q,z+q+.035,r+.012,n=40) for q in(0,h*.33,h*.66,h-.035)]
@S('fass_rot')
def _(B,R): fass(B,'farbe:b3200f:.63'); B.box('farbe:e0b020:.66',.15,.47,-.035,-.0,.34,.58); B.text('farbe:1a1210:.9','!',.31,-.045,.46,.2,'ArchivoBlack-Regular.ttf',.004); return(-.06,.78,-.03,.99)
@S('fass')
def _(B,R): fass(B,'farbe:3b565c:.56'); return(-.06,.78,-.03,.99)
@S('fass_gift')
def _(B,R): fass(B,'farbe:8a9a1e:.6'); B.box('farbe:1c1e12:.8',.13,.49,-.035,0,.32,.60); B.text('neon:b4ff3a:1.3','X',.31,-.045,.46,.2,'ArchivoBlack-Regular.ttf',.004); return(-.06,.78,-.03,.99)
@S('sperre')
def _(B,R):
    m='beton:b0a896'; B.prism(m,[(0,0),(2.1,0),(2.1,.16),(2.02,.3),(1.98,.84),(.12,.84),(.08,.3),(0,.16)],0,.5); [B.prism('farbe:c0341c:.6',[(a,.5),(a+.2,.5),(a+.34,.76),(a+.14,.76)],-.012,0) for a in(.2,.62,1.04,1.46)]; return(-.05,2.25,-.03,.9)
def rad_(B,x,y,r=.33): B.rad('ruß',x,y,y+.2,r,r,32,r*.6); B.rad('farbe:8d8a82:.55',x,y+.03,y+.1,r,r*.62,24); B.rad('farbe:4a4844:.5',x,y,y+.04,r,r*.2,12); [B.box('dunkel',x+math.cos(i*1.2566)*r*.4-.03,x+math.cos(i*1.2566)*r*.4+.03,y+.02,y+.04,r+math.sin(i*1.2566)*r*.4-.03,r+math.sin(i*1.2566)*r*.4+.03) for i in range(5)]
@S('auto',160)
def _(B,R):
    m='farbe:35606a:.57'; z0=.26; P=[(0,.42),(.05,.72),(.25,.84),(1.15,.90),(1.75,1.36),(1.95,1.41),(3.05,1.41),(3.25,1.37),(3.85,.95),(4.5,.88),(4.62,.75),(4.66,.45),(4.55,z0),(.12,z0)]
    B.prism(m,P,0,1.72); B.prism('dunkel',[(1.32,.93),(1.84,1.33),(2.35,1.35),(2.35,.93)],-.012,0); B.prism('glas',[(2.45,.93),(2.45,1.35),(3.05,1.34),(3.22,1.28),(3.62,.95)],-.012,0)
    for x in(.95,3.72): B.rad('dunkel',x,-.014,.25,.34,.42,30); rad_(B,x,-.05)
    for x in(1.28,2.4,3.5): B.box('dunkel',x-.008,x+.008,-.012,0,.34,.93)
    B.box('farbe:b8b4a8:.55',-.06,.1,-.03,1.75,.34,.48); B.box('farbe:b8b4a8:.55',4.58,4.72,-.03,1.75,.34,.48); B.box('farbe:b8b4a8:.6',1.45,1.66,-.05,-.01,.8,.84); B.box('farbe:b8b4a8:.6',2.55,2.76,-.05,-.01,.8,.84); B.box('farbe:d8c890:.8',4.5,4.64,-.02,.3,.62,.76); B.box('farbe:8a1a12:.8',0,.1,-.02,.25,.62,.76); B.box('farbe:b8b4a8:.55',.3,4.45,-.02,0,.56,.585); B.box('ruß',.12,4.5,.1,1.6,.1,.3)
    return(-.12,5.05,-.03,1.5)
@S('van',150)
def _(B,R):
    m='farbe:b8aa8a:.58'; B.prism(m,[(0,.3),(0,1.78),(.12,1.86),(3.7,1.86),(4.25,1.2),(5.0,1.02),(5.12,.85),(5.14,.3)],0,1.85); B.prism('glas',[(3.25,1.15),(3.25,1.68),(3.64,1.68),(4.08,1.15)],-.012,0); B.box('farbe:8a2318:.6',0,3.1,-.012,0,.78,1.5); B.text('farbe:efe3cc:.62','METZGEREI WOLF',1.55,-.02,1.14,.26,'Anton-Regular.ttf',.004,breit=2.7)
    for x in(.95,4.15): B.rad('dunkel',x,-.014,.25,.34,.43,30); rad_(B,x,-.05,.35)
    B.box('dunkel',3.16,3.18,-.012,0,.4,1.75); B.box('farbe:3a3632:.6',-.06,5.2,-.03,1.85,.28,.42); B.box('farbe:d8c890:.8',4.98,5.12,-.02,.3,.62,.8); B.box('ruß',.1,5,.1,1.7,.1,.3); return(-.1,5.6,-.03,1.95)
@S('muell')
def _(B,R):
    m='farbe:3e5a34:.55'; B.prism(m,[(.1,.12),(2.0,.12),(2.1,1.12),(0,1.12)],0,1.0); B.box('farbe:2a2c28:.6',-.04,2.14,-.05,1.05,1.12,1.22); [B.box(m,a,a+.07,-.05,0,.2,1.08) for a in(.2,.72,1.3,1.84)]; [B.zyl('dunkel',a,.15,0,.13,.06) for a in(.3,1.8)]; B.prism('stoff:cfc6b0:cfc6b0',[(.5,1.2),(1.1,1.2),(1.0,1.27),(.6,1.28)],-.06,.3); return(-.1,2.35,-.03,1.32)
for i,c in enumerate(('8a3420','2c5a66','a8792c')):
    @S(f'container{i}',120)
    def _(B,R,c=c,i=i): container(B,0,0,6.0,1.85,c,t=1.6,schr=('NAHE CARGO','MELO LINE',None)[i]); return(-.06,6.4,-.03,1.9)
@S('stand',150)
def _(B,R):
    h='holz:6a4a2c'; [B.box(h,a,a+.09,y,y+.09,0,1.62) for a in(.1,3.05) for y in(0,1.1)]; B.box(h+':q',0,3.25,-.05,1.2,.72,.8); B.box(h+':q',.1,3.15,0,.05,.1,.72)
    n=11; w=3.5/n
    for i in range(n): a=-.12+i*w; m='stoff:8a2318:8a2318' if i%2 else 'stoff:d8ccb0:d8ccb0'; B.box(m,a,a+w,-.22,1.25,1.74,1.80); B.prism(m,[(a,1.76),(a+w,1.76),(a+w,1.6),(a+w/2,1.5),(a,1.6)],-.24,-.2)
    for i in range(6): x=.2+i*.5; B.box(h+':q',x,x+.42,.02,.5,.8,.9); [B.zyl(R.choice(['farbe:c05a1a:.9','farbe:8a1c12:.9','farbe:6a7a22:.9']),x+.1+q*.11,.1+.1*(q%2),.9,.98,.06,.03,10) for q in range(3)]
    return(-.2,3.7,-.03,1.86)
@S('geruest',140)
def _(B,R):
    m='farbe:8a8c88:.56'; [B.rohr(m,(a,y,0),(a,y,1.78),.035) for a in(.08,1.9,3.72) for y in(0,.8)]; B.rohr(m,(.08,0,.1),(1.9,0,1.7),.022); B.rohr(m,(3.72,0,.1),(1.9,0,1.7),.022); B.rohr(m,(0,0,.9),(3.8,0,.9),.025); [B.box('holz:9a7448:q',0,3.8,-.05+i*.24,.17+i*.24,1.78,1.85) for i in range(4)]; return(-.05,4.05,-.03,1.9)
@S('klotz',150)
def _(B,R): # Lüftungskasten auf dem Dach
    m='farbe:9a9a90:.58'; B.box(m,0,2.1,0,1.3,.12,1.2); B.box('farbe:3a3c3a:.55',.05,2.05,.1,1.2,0,.12); 
    for c in(.55,1.55): B.rad('dunkel',c,-.012,0,.66,.4,30); [B.rad('farbe:6a6a62:.6',c,-.03,-.012,.66,q,30,q-.025) for q in(.42,.3,.18)]; B.box('farbe:6a6a62:.6',c-.42,c+.42,-.03,-.01,.645,.675)
    return(-.05,2.4,-.03,1.26)
@S('kamin',150)
def _(B,R): B.box('brick:7a4032',0,1.15,0,1.0,0,1.5); B.box('stein:9a9080:2',-.08,1.23,-.08,1.08,1.5,1.66); return(-.12,1.5,-.03,1.72)
@S('saeule',150)
def _(B,R): # umgestürzte Säule
    s='stein:b5a890:3'; r=.45
    for i in range(3): B.rohr(s,(.1+i*1.3,.5,r),(1.35+i*1.3,.5,r),r-.01*i,26)
    B.box(s,3.95,4.25,0,1.0,0,.95); B.box(s,4.25,4.45,-.1,1.1,0,1.0); schutt(B,R,0,4.4,12,('stein:b5a890:3',)); return(-.3,4.8,-.03,1.1)
@S('block',150)
def _(B,R):
    m='beton:9a9082'; B.prism(m,[(0,0),(1.9,0),(1.85,.7),(1.6,1.02),(.3,1.05),(.06,.6)],0,1.1); [B.rohr('farbe:6a3418:.3',(.3+i*.35,.4,.95),(.25+i*.37,.3,1.25+.1*(i%2)),.014,5) for i in range(4)]; schutt(B,R,-.1,2,10); return(-.35,2.35,-.03,1.42)
@S('kreuzstein',185) # Speicherpunkt
def _(B,R):
    s='stein:a39a8a:2'; B.box(s,0,.95,0,.7,0,.18); B.box(s,.13,.82,.1,.6,.18,.42); B.box(s,.36,.59,.22,.46,.42,1.75); B.box(s,.08,.87,.212,.468,1.12,1.34); B.rad(s,.475,.25,.42,1.23,.30,28,.22)
    for a,h in((.07,.14),(.2,.2),(.74,.17),(.87,.11)): B.zyl('farbe:efe6cf:.9',a,-.05,.18 if 0 else 0,h,.035,n=10)
    return(-.08,1.15,-.03,1.82)
@S('laterne',120,'neutral')
def _(B,R): m='farbe:1c1e1e:.68'; B.zyl(m,.5,.2,0,.35,.14,.09); B.zyl(m,.5,.2,.35,3.0,.05,.04,12); B.box(m,.18,.82,.18,.22,2.75,2.79); B.poly('innen:ffb04a:1.6',[(.38,.1,3.05),(.62,.1,3.05),(.69,.05,3.45),(.31,.05,3.45)],[(0,1,2,3)]); [B.rohr(m,(a,.1,3.03),(b,.05,3.47),.018) for a,b in((.37,.30),(.63,.70),(.5,.5))]; B.prism(m,[(.24,3.45),(.76,3.45),(.55,3.68),(.45,3.68)],0,.3); B.zyl(m,.5,.15,3.66,3.8,.03,.01); return(.1,.9,-.03,3.85)
@S('mast',110,'neutral')
def _(B,R): m='farbe:4a4c48:.56'; B.zyl(m,.3,.2,0,.5,.12,.09); B.zyl(m,.3,.2,.5,4.6,.07,.05,12); B.rohr(m,(.3,.2,4.55),(.75,.2,4.95),.045); B.rohr(m,(.75,.2,4.95),(1.55,.2,5.0),.04); B.box(m,1.4,2.05,.1,.35,4.93,5.05); B.box('innen:ffc27a:2',1.45,2.0,.1,.35,4.88,4.93); return(.1,2.15,-.03,5.1)
@S('haenge',185)
def _(B,R): m='farbe:2c3430:.6'; B.zyl(m,.35,.3,.0,.24,.34,.1,24); B.zyl(m,.35,.3,.24,.34,.07,.05); B.zyl('innen:ffc27a:2.2',.35,.3,-.06,.01,.16,n=18); return(-.02,.8,-.1,.38)
@S('last',130) # Kranlast, Plattform
def _(B,R):
    h='holz:8a6238'; [B.box(h+':q',0,3.2,y,y+.2,.34,.42) for y in(0,.27,.54,.81)]; [B.box(h,a,a+.14,0,1,.16,.34) for a in(.1,1.0,2.0,2.96)]; B.box('farbe:b88a1e:.58',-.05,3.25,-.04,1.05,.08,.17); [B.box('farbe:b88a1e:.58',a,a+.1,-.06,1.06,.05,.45) for a in(-.06,3.16)]; return(-.1,3.45,0,.48)
@S('haken',150)
def _(B,R): m='farbe:b88a1e:.56'; B.box(m,.1,.5,0,.2,.3,.62); B.rad('farbe:3a3c3a:.5',.3,-.02,.1,.18,.18,24,.1); return(0,.6,0,.66)
@S('med')
def _(B,R): B.box('farbe:e6dfd0:.75',0,.62,0,.26,0,.44); B.box('farbe:c0241a:.9',.25,.37,-.012,0,.08,.36); B.box('farbe:c0241a:.9',.17,.45,-.013,0,.16,.28); B.box('farbe:b0241a:.8',.19,.43,.077,.163,.49,.535); [B.box('farbe:b0241a:.8',a,a+.04,.08,.16,.43,.52) for a in(.19,.39)]; return(-.04,.72,-.03,.57)
@S('patronen')
def _(B,R): [(B.zyl('farbe:c4281a:.95',.09+i*.115,.1,.16,.44,.046,n=14),B.zyl('farbe:d8a640:.95',.09+i*.115,.1,.1,.18,.049,n=14)) for i in range(5)]; B.box('farbe:6a4a24:.7',0,.64,0,.24,0,.24); B.box('farbe:e0b040:.9',.05,.59,-.012,0,.06,.18); B.text('farbe:3a1a10:.9','12 GA',.32,-.02,.12,.09,'ArchivoBlack-Regular.ttf',.002); return(-.04,.74,-.03,.48)
@S('weihwasser')
def _(B,R): B.zyl('neon:5ac8ff:.9',.17,.17,.03,.34,.16,.16,24); B.zyl('neon:7adcff:.9',.17,.17,.34,.46,.16,.05,24); B.zyl('farbe:cfe6ee:.9',.17,.17,.46,.56,.05,.05,14); B.zyl('holz:8a5a30',.17,.17,.56,.64,.055,.05,12); B.box('farbe:f0e6c8:.95',.145,.195,-.02,-.0,.1,.34); B.box('farbe:f0e6c8:.95',.09,.25,-.026,0,.21,.26); return(-.04,.42,-.01,.67)
@S('kreuz')
def _(B,R): 
    m='farbe:f2f0e8:.99'; B.box(m,.15,.25,0,.07,0,.52); B.box(m,.02,.38,0,.07,.28,.38); B.rad('farbe:d8a640:.95',.2,-.02,.0,.33,.045,14); B.rad(m,.2,.01,.05,.56,.05,16,.03); return(-.03,.46,-.03,.64)
@S('zugkopf',80,'neutral',.1)
def _(B,R):
    m='farbe:b0702a:.66'; d='farbe:8f8c78:.64'; w=11; B.prism(m,[(.0,.7),(w-.5,.7),(w,1.1),(w-.15,2.6),(w-.9,3.3),(0,3.3)],0,2.2); B.prism('farbe:6a675c:.6',[(0,3.3),(w-.9,3.3),(w-1.2,3.6),(0,3.6)],0,2.2); B.box(d,0,w-.15,-.02,0,1.4,1.55)
    for a in(.6,2.1,5.0,6.5): B.box('innen:e0f0b0:1.2',a,a+1.3,-.012,0,1.75,2.75); R.random()<.8 and (B.box('dunkel',a+.5,a+.8,-.02,-.01,1.75,2.3),B.rad('dunkel',a+.65,-.02,-.01,2.4,.13))
    B.box(d,3.6,4.7,-.02,0,.85,2.9); B.box('innen:e0f0b0:1.2',3.7,4.1,-.03,-.02,1.75,2.75); B.box('innen:e0f0b0:1.2',4.2,4.6,-.03,-.02,1.75,2.75); B.prism('innen:fff0b0:1.0',[(w-1.9,1.8),(w-.6,1.8),(w-.75,2.7),(w-1.9,2.7)],-.012,0); B.rad('neon:fff4c8:12',w-.25,-.05,0,1.15,.16); B.box('dunkel',.2,w-.6,.2,2,.2,.7); [B.rad('farbe:3a3632:.5',a,-.03,.15,.4,.4) for a in(1.4,2.5,w-3,w-1.9)]; return(0,w+.35,-.03,3.66)
@S('zugwagen',80,'neutral',.1)
def _(B,R):
    m='farbe:b0702a:.62'; d='farbe:8f8c78:.6'; w=12; B.box(m,0,w,0,2.2,.7,3.3); B.prism('farbe:6a675c:.6',[(0,3.3),(w,3.3),(w,3.6),(0,3.6)],0,2.2); B.box(d,0,w,-.02,0,1.4,1.55)
    for a in(.5,4.3,5.8,9.6,): B.box('innen:e0f0b0:1.2',a,a+1.25,-.012,0,1.75,2.75); R.random()<.8 and (B.box('dunkel',a+.5,a+.8,-.02,-.01,1.75,2.3),B.rad('dunkel',a+.65,-.02,-.01,2.4,.13))
    for a in(2.4,7.8): B.box(d,a,a+1.1,-.02,0,.85,2.9); [B.box('innen:e0f0b0:1.2',a+q,a+q+.4,-.03,-.02,1.75,2.75) for q in(.1,.6)]
    B.box('dunkel',.2,w-.2,.2,2,.2,.7); [B.rad('farbe:3a3632:.5',a,-.03,.15,.4,.4) for a in(1.4,2.5,w-2.5,w-1.4)]; return(0,w,-.03,3.66)
# ---------- Kletterhäuser: stehen direkt hinter Rob, Decks und Dach sind begehbar ----------
def deck(B,x0,x1,z,m='farbe:2a3234:.6',holz=None):
    if holz: [B.box(holz+':q',x0,x1,-1.0+i*.25,-.77+i*.25,z-.09,z) for i in range(4)]; B.box(holz+':q',x0,x1,-1.02,-.94,z-.24,z-.09)
    else: B.box(m,x0,x1,-1.0,0,z-.06,z); B.box(m,x0,x1,-1.04,-.98,z-.2,z)
    n=max(2,round((x1-x0)/2.4))
    for i in range(n+1): a=x0+.1+(x1-x0-.2)*i/n; B.rohr(holz or m,(a,-.95,z-.12),(a,0,z-1.0),.05)
def gelaender(B,x0,x1,z,m,y=-.08,h=1.0):
    for q in(.5,h): B.box(m,x0,x1,y-.02,y+.02,z+q-.02,z+q+.02)
    n=int((x1-x0)/.55); [B.box(m,x0+(x1-x0)*i/n-.015,x0+(x1-x0)*i/n+.015,y-.02,y+.02,z,z+h) for i in range(n+1)]
@S('front1',115,'neutral',.10,40,1.5)
def _(B,R):
    w=10
    def ex(B,R,x0,x1,H,eg,og): laden(B,R,x0+.3,x1-.3,eg-.1,'AUTOTEILE KRAUSE','farbe:23404a:.62',an='warm',schild='weiss',sf='ArchivoBlack-Regular.ttf',tuer=.5)
    H=haus(B,R,0,w,1,eg=3.35,og=2.9,tiefe=3,wand='brick:84432f',erd='laden',achsen=4,extra=[ex],lichter=.5,fst='schieb'); deck(B,0,w,3.35); return(-.3,w+.8,-.05,H+.45)
@S('front2',105,'neutral',.10,40,1.5)
def _(B,R): # Stadtmauer mit Wehrgang
    w=12; m='stein:9a9080:.95'; h='holz:5a3c24'; B.wand(m,0,w,0,5.4,[(5.1,6.9,0,2.5)],0,.5); B.box('dunkel',5.1,6.9,.5,.6,0,2.5); [B.box('holz:4a2c18',5.1+i*.3,5.38+i*.3,.3,.4,0,2.5) for i in range(6)]; B.prism(m,[(4.9,2.45),(7.1,2.45),(6.8,2.95),(5.2,2.95)],-.1,.3)
    for a in(1.6,3.5,8.5,10.4): B.box('dunkel',a-.09,a+.09,-.01,.02,4.0,4.9)
    deck(B,0,w,3.35,holz=h); [B.box(h,a-.08,a+.08,-1.0,-.86,3.35,5.35) for a in(.1,4,8,11.9)]; [B.rohr(h,(a,-.93,4.8),(a+.5,-.93,5.35),.05) for a in(.1,4,8)]; gelaender(B,0,w,3.35,h,-.06)
    B.poly('dach:6e3a2c',[(-.2,-1.35,5.3),(w+.2,-1.35,5.3),(w+.2,.5,6.35),(-.2,.5,6.35)],[(0,1,2,3)]); B.box(h+':q',-.2,w+.2,-1.38,-1.28,5.2,5.34); [lampe(B,a,2.3,'ffa648',50) for a in(3.6,8.4)]; return(-.3,w+.5,-.05,6.45)
@S('front3',105,'neutral',.10,40,1.5)
def _(B,R): # Lagerhalle aus Wellblech
    w=11; m='well:6f8078:26'; B.wand(m,0,w,0,6.5,[(1.2,4.4,0,2.9),(6.2,7.6,1.1,2.4),(8.6,10,1.1,2.4),(2,3.4,4.3,5.5),(5,6.4,4.3,5.5),(8,9.4,4.3,5.5)],0,.2); B.box('dunkel',1.2,4.4,1.2,1.3,0,2.9); [B.box('holz:8f6a40:q',1.4+i*1.0,2.3+i*1.0,.3,1.1,0,.85) for i in range(3)]; B.box('well:8a4a2c:26',1.2,4.4,.1,.16,2.1,2.9)
    for a,b,z,h in((6.2,7.6,1.1,1.3),(8.6,10,1.1,1.3),(2,3.4,4.3,1.2),(5,6.4,4.3,1.2),(8,9.4,4.3,1.2)): fenster(B,R,(a+b)/2,z,b-a,h,'sprosse','warm' if R.random()<.5 else None,'farbe:4a5450:.5',bank=None)
    B.box('farbe:4a5450:.55',-.1,w+.1,-.15,.4,6.4,6.6); deck(B,0,w,3.35,'farbe:5a4a22:.55'); gelaender(B,0,w,3.35,'farbe:b88a1e:.57'); B.text('farbe:e6dcc6:.55','HALLE 7',5.6,-.02,5.95,.55,'ArchivoBlack-Regular.ttf',.01); lampe(B,5.4,2.7,'ffd08a',70,t=.9); return(-.3,w+.8,-.05,6.65)
@S('front6',110,'neutral',.10,40,1.5)
def _(B,R): # ausgebranntes Haus
    w=11
    def ex(B,R,x0,x1,H,eg,og): [B.rohr('glut:1.3',(R.uniform(.5,w-.5),.9,H-R.uniform(1.6,2.6)),(R.uniform(.5,w-.5),.6,H-R.uniform(.1,.9)),.09) for _ in range(7)]; schutt(B,R,-.2,w+.2,16,('ruß','stein:8a7f70:2'))
    LICHT['rot']=['ff6a1c','ff8a2c','ff4a10']; H=haus(B,R,0,w,2,eg=3.35,og=2.9,tiefe=3,wand='putz:8f7f6a:.55',erd='tuer',achsen=4,extra=[ex],ruine=2.6,lichter=.6,lichtart='rot'); deck(B,0,w,3.35,'farbe:2a2422:.5'); return(-.4,w+.8,-.05,H+.6)
@S('aufbau',115,'neutral',.10,40,1.5)
def _(B,R): # Treppenhaus auf dem Dach
    w=7; B.wand('brick:6a3c34',0,w,0,3.3,[(4.6,5.8,0,2.2),(1.2,2.4,1.0,2.2)],0,.3); B.box('brick:6a3c34',w-.3,w,.3,2.5,0,3.3); B.box('farbe:4a5a50:.6',4.6,5.8,.15,.22,0,2.2); B.box('farbe:c9a24a:.9',5.5,5.6,.08,.15,1,1.15); fenster(B,R,1.8,1,1.2,1.2,'sprosse','warm','farbe:cfc6b2:.6'); B.box('stein:9a9080:2',-.1,w+.1,-.15,2.6,3.2,3.4); lampe(B,3.6,2.4,'ffb45a',60); B.text('farbe:e0d3b4:.56','NOTAUSGANG',5.2,-.02,2.55,.22,'ArchivoBlack-Regular.ttf',.01); B.rohr('farbe:5c5f5c:.55',(3.2,-.08,0),(3.2,-.08,3.2),.05); return(-.2,w+.5,-.03,3.45)
def fachwerk_(B,a,b,z,m):
    for q in(0,.38): B.box(m,a,b,-.95,-.89,z+q-.04,z+q+.04)
    n=12; [B.rohr(m,(a+(b-a)*i/n,-.92,z+(0 if i%2 else .38)),(a+(b-a)*(i+1)/n,-.92,z+(.38 if i%2 else 0)),.025) for i in range(n)]
@S('buehne',115,'neutral',.10,40,1.5)
def _(B,R): # Wartungsbühne in der U-Bahn
    w=10; m='farbe:a8862a:.57'
    for a in(.15,w-.15): [B.rohr(m,(a,y,0),(a,y,3.3),.06) for y in(-.9,-.1)]; B.rohr(m,(a,-.9,1.1),(a,-.1,2.2),.03); B.box('farbe:3a3c38:.5',a-.2,a+.2,-1.05,.05,0,.1)
    fachwerk_(B,0,w,2.85,m); B.box('farbe:3a3c38:.55',0,w,-1.0,0,3.28,3.35); B.box(m,0,w,-1.03,-1.0,3.19,3.35); gelaender(B,0,w,3.35,m); return(-.2,w+.5,-.03,4.45)
def wrack(B,x,z,m):
    P=[(0,.30),(.05,.66),(.25,.78),(1.15,.84),(1.7,1.04),(1.9,1.07),(3.0,1.05),(3.25,1.03),(3.85,.88),(4.5,.80),(4.62,.68),(4.66,.36),(4.5,.16),(.12,.16)]; B.prism(m,[(x+a,z+b) for a,b in P],0,1.7); B.prism('dunkel',[(x+a,z+b) for a,b in((1.3,.86),(1.84,1.01),(2.35,1.02),(2.35,.86))],-.012,0); B.prism('dunkel',[(x+a,z+b) for a,b in((2.45,.86),(2.45,1.01),(3.1,1.0),(3.6,.87))],-.012,0)
    [(B.rad('dunkel',x+a,-.014,.25,z+.30,.38,26),B.rad('farbe:5a5048:.45',x+a,-.03,.1,z+.28,.2,18)) for a in(.95,3.72)]; [B.box('dunkel',x+a-.008,x+a+.008,-.012,0,z+.28,z+.86) for a in(1.28,2.4,3.5)]; B.box('farbe:b8b4a8:.5',x-.05,x+.08,-.03,1.7,z+.28,z+.4); B.box('farbe:b8b4a8:.5',x+4.58,x+4.7,-.03,1.7,z+.28,z+.4)
@S('schrott',120,'neutral',.12)
def _(B,R): # drei aufeinander gestapelte Wracks
    [wrack(B,dx,i*.97,f'farbe:{c}:.5') for i,(c,dx) in enumerate((('7a2c20',0),('8a7a3a',.25),('4a5a5c',-.05)))]; return(-.2,5.1,-.03,3.25)
# ---------- Tritte: Gegenstände, über die Rob auf Häuser springt ----------
@S('klima',170,'neutral',.14)
def _(B,R):
    m='farbe:b9b6ac:.60'; B.box(m,0,1.15,0,.62,0,.62); B.rad('dunkel',.42,-.015,0,.31,.25,26); [B.rad('farbe:6a6a62:.6',.42,-.035,-.015,.31,q,26,q-.02) for q in(.25,.17,.09)]; B.box('farbe:6a6a62:.6',.17,.67,-.035,-.01,.3,.32); [B.box('farbe:7d7b74:.7',.76,1.08,-.02,0,.12+i*.08,.15+i*.08) for i in range(6)]; B.box(m,-.03,1.18,-.03,.65,.6,.64)
    [B.prism('farbe:30302e:.6',[(a,0),(a+.06,0),(a+.06,-.3),(a,-.06)],0,.5) for a in(.12,.95)]; return(-.05,1.35,-.32,.68)
@S('brett',150,'neutral',.14)
def _(B,R): h='holz:8a623a'; [B.box(h+':q',0,1.9,i*.26,.24+i*.26,0,.09) for i in range(3)]; [B.rohr('holz:5a3c24',(a,.05,-.02),(a+(.28 if a<1 else -.28),.6,-.55),.045) for a in(.2,1.7)]; B.box('holz:5a3c24:q',.02,1.88,-.03,.02,-.06,.03); return(-.05,2.1,-.6,.12)
@S('holzstapel',150,'neutral',.14)
def _(B,R):
    for i in range(5): z=i*.235; [B.box('holz:5f4026',a,a+.16,0,1,z,z+.08) for a in(.1,.95,1.8)]; [B.box('holz:a07444:q',0,2.06,.02+j*.26,.24+j*.26,z+.085,z+.225) for j in range(4)]
    return(-.05,2.3,-.02,1.2)
@S('regal',150,'neutral',.14)
def _(B,R):
    m='farbe:5c6a72:.57'; [B.box(m,a,a+.07,y,y+.07,0,2.24) for a in(0,1.53) for y in(0,.75)]; [B.box(m,0,1.6,0,.82,z,z+.06) for z in(.12,.85,1.55,2.22)]; B.box(m,-.03,1.63,-.03,.85,2.24,2.3)
    B.box('holz:a87444:q',.12,.72,.1,.6,.18,.66); B.box('farbe:8a2318:.62',.85,1.45,.1,.6,.18,.58); B.box('farbe:b88a1e:.6',.2,.95,.1,.6,.91,1.26); [B.zyl('farbe:3b565c:.56',1.15+i*.25,.3,.91,1.3,.1,n=14) for i in range(2)]; B.box('holz:8f6a40:q',.15,.8,.1,.6,1.61,2.05); return(-.06,1.82,-.02,2.34)
@S('dachkante',110,'neon',0,40,2)
def _(B,R):
    w=6; m='brick:5d3a3c'; B.wand(m,-1,w+1,-4,0,[(a-.6,a+.6,-3.1,-1.2) for a in(1.5,4.5)],0,.3); gesims(B,'stein:8a8090:3',-1.1,w+1.1,-.42,.3,.42)
    for a,l in((1.5,'warm'),(4.5,None)): fenster(B,R,a,-3.1,1.2,1.9,'kreuz',l,'farbe:cfc6b2:.6',bank='stein:8a8090:3'); B.box('stein:8a8090:3',a-.8,a+.8,-.08,.1,-1.2,-.95)
    return(0,w,-4,.0)
@S('kaikante',110,'nebel',0,40,2)
def _(B,R):
    B.wand('stein:8d8a7e:1.5',-1,7,-4,0,[],0,.3); B.box('beton:8d8a7e',-1,7,-.06,.3,-.3,0); [B.rad('ruß',a,-.3,-.05,-.95,.42,26,.2) for a in(1.2,4.2)]; B.box('farbe:6a7a6a:.5',5.5,5.56,-.1,0,-3.5,-.1); B.box('farbe:6a7a6a:.5',5.9,5.96,-.1,0,-3.5,-.1); [B.box('farbe:6a7a6a:.5',5.5,5.96,-.1,-.05,-.4-i*.35,-.36-i*.35) for i in range(9)]; return(0,6,-4,0)
if __name__=='__main__':
    ziel=sys.argv[1]; q=float(os.environ.get('Q','1')); smp=int(os.environ.get('SMP','18'))
    for k in sys.argv[2:] or list(W):
        try:
            leer(); fn,stim,ppm,o=W[k]; B=Bau(**o); r=fn(B,random.Random(sum(map(ord,k))*7)); B.fertig(); render(f'{ziel}/{k}.png',*r,ppm*q,stim,smp); json.dump(dict(x=r[0],b=r[1]-r[0],u=r[2],h=r[3]-r[2],ppm=ppm*q),open(f'{ziel}/{k}.json','w'))
        except Exception as e: import traceback; traceback.print_exc(); print('FEHLER',k,e,flush=True)
