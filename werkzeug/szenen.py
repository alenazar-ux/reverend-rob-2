# Alle Häuser und Requisiten des Spiels
import sys
from rendern import *; from haus import *
W={}          # name -> (Funktion, Stimmung, Pixel je Meter)
def S(name,stim,ppm=76):
    def d(f): W[name]=(f,stim,ppm); return f
    return d
# Jede Funktion baut in B und gibt (x0,x1,z0,z1) zurück
# ========== 1 Blutmeile ==========
def hotel(B,R,name='HOTEL',stim=.3):
    w=9.5
    def ex(B,R,x0,x1,H,eg,og):
        laden(B,R,x0+.3,x1-.3,eg,'GRAND HOTEL','farbe:1f2f2c:.7',schild='gelb',sf='Anton-Regular.ttf',tuer=.5)
        for s in range(4): balkon(B,R,x0+w/2,eg+og*s+.1,3.2)
        m='farbe:23201e:.66'; B.box(m,x1-1.0,x1-.1,-.95,-.6,eg+1.2,eg+1.2+7.6); B.text('neon:ff2a18:3.4',name,x1-.55,-1.0,eg+5,1.12,dick=.03,hoch=True); [B.rohr(m,(x1-.5,0,z),(x1-.5,-.7,z),.05) for z in(eg+1.6,eg+5,eg+8.3)]; B.licht(x1-.6,-1.8,eg+5,'ff4a2a',170,.6); regenrohr(B,x0+.25,H)
    H=haus(B,R,0,w,4,wand='putz:c9ab84:.63',erd='laden',achsen=3,lichter=stim,extra=[ex],sim='stein:cdbfa6:3',fh=1.95); return(-.6,w+2.2,-.25,H+.6)
@S('a_hotel','abend')
def _(B,R): return hotel(B,R)
def diner(B,R,l=.35):
    w=10
    def ex(B,R,x0,x1,H,eg,og):
        laden(B,R,x0+.25,x1-.25,eg,"JOE'S DINER",'farbe:5a1c16:.68',schild='neon',marki=('a8321f','d9c9a6'),tuer=.72); feuerleiter(B,R,x0+w*.33,3.6,[eg+.3+og*i for i in range(3)]); klima(B,x1-1.6,eg+og+.1); klima(B,x0+6.6,eg+og*2+.1); wassertank(B,x0+6.3,.5,H+.2); antenne(B,x0+1,.3,H+.2)
    H=haus(B,R,0,w,3,wand='brick:7e3d2b',erd='laden',extra=[ex],achsen=4,lichter=l); return(-.6,w+2.2,-.25,H+4.7)
@S('a_diner','abend')
def _(B,R): return diner(B,R)
@S('a_kino','abend')
def _(B,R):
    w=12
    def ex(B,R,x0,x1,H,eg,og):
        laden(B,R,x0+.3,x1-.3,eg,None,'farbe:5a1c16:.7',rahmen='farbe:6b1f18:.66',tuer=.5)
        m='farbe:7a1d16:.64'; B.prism(m,[(x0+1,eg-.5),(x1-1,eg-.5),(x1-1,eg+.9),(x0+1,eg+.9)],-2.0,0); B.box('farbe:e8dcc0:.62',x0+1.25,x1-1.25,-2.06,-2.0,eg-.3,eg+.7)
        B.text('farbe:1a1210:.9','NACHT DER LEBENDEN',w/2,-2.07,eg+.42,.36,'ArchivoBlack-Regular.ttf',.01,breit=8.6); B.text('farbe:8a1710:.9','TOTEN  *  HEUTE 22 UHR',w/2,-2.07,eg-.05,.30,'ArchivoBlack-Regular.ttf',.01,breit=8.2)
        n=34
        for i in range(n): 
            if R.random()<.75: a=x0+1.1+(w-2.2)*i/(n-1); [B.zyl('neon:ffcf7a:5',a,-2.05,z,z+.09,.045,n=6) for z in(eg-.46,eg+.78)]
        B.licht(w/2,-3,eg+.2,'ffc070',190,1); B.licht(w/2,-1.2,eg-.9,'ffc070',90,1)
        B.box('farbe:8a2318:.64',w/2-.75,w/2+.75,-1.1,0,eg+1.2,H+1.8); B.text('neon:ffb02c:3.2','ODEON',w/2,-1.15,eg+4.9,1.22,dick=.03,hoch=True); B.licht(w/2,-2,eg+5,'ffb64a',150,.8)
        for d in(-1,1):
            for q in range(3): a=w/2+d*(1.15+q*.34); B.box('stein:cdbfa6:3',a-.09,a+.09,-.18,0,eg+1.2,H+.9-q*.55)
    H=haus(B,R,0,w,2,eg=4.3,wand='putz:b9905c:.66',erd='laden',extra=[ex],achsen=4,lichter=.2,fst='sprosse'); return(-.6,w+2.2,-.25,H+2.2)
@S('a_ruine','abend')
def _(B,R):
    w=9
    def ex(B,R,x0,x1,H,eg,og): schutt(B,R,x0-.3,x1+.5,46); klima(B,x0+1.5,eg+.1)
    H=haus(B,R,0,w,3,wand='putz:a89a86:.57',erd='tuer',ruine=3.6,extra=[ex],achsen=3,lichter=.05); return(-.6,w+2.2,-.25,H+.8)
@S('a_pfand','abend')
def _(B,R):
    w=8
    def ex(B,R,x0,x1,H,eg,og):
        laden(B,R,x0+.25,x1-.25,eg,'PFANDHAUS','farbe:2b3a2c:.66',an=None,schild='gold',sf='Bevan-Regular.ttf',tuer=.2); [B.rad('farbe:d8a640:.7',x1-1+d,-.75,-.6,eg+.6+z,.2) for d,z in((-.22,.15),(.22,.15),(0,-.2))]; B.rohr('farbe:222222',(x1-1,0,eg+1),(x1-1,-.7,eg+1),.03); regenrohr(B,x1-.3,H); [schornstein(B,x0+1.6+i*3,.2,H+.2) for i in range(2)]; klima(B,x0+4,eg+og*2+.1)
    H=haus(B,R,0,w,2,wand='brick:8a6248',erd='laden',extra=[ex],achsen=3,lichter=.3,fst='schieb',sim='stein:9f9484:2'); return(-.6,w+2.2,-.25,H+2.4)
@S('a_ziegelruine','abend')
def _(B,R):
    w=11
    def ex(B,R,x0,x1,H,eg,og):
        laden(B,R,x0+.3,x1-.3,eg,'WAFFEN  ANGELBEDARF','farbe:3a2b1a:.55',an=None,schild='weiss',sf='ArchivoBlack-Regular.ttf',tuer=.5); schutt(B,R,x0-.2,x1+.5,40); feuerleiter(B,R,x1-2.6,3.2,[eg+.3,eg+.3+og])
    H=haus(B,R,0,w,4,wand='brick:6c3226',erd='laden',ruine=4.2,extra=[ex],achsen=4,lichter=.06,fst='schieb'); return(-.6,w+2.2,-.25,H+.8)
@S('a_tanke','abend')
def _(B,R):
    w=11; B.wand('kachel:d9cfb8:.16',0,w*.62,0,3.3,[(.5,3.4,.9,2.6),(4.2,5.3,0,2.5)],3,3.3); B.box('innen:ffb45a:.8',.3,6.5,5,5.05,0,3.2); B.licht(2,3.9,2.5,'ffc27a',60,.4); [B.box('farbe:8a2318:.6',a,a+.06,2.95,3.1,.9,2.6) for a in(.5,1.45,2.4,3.34)]
    B.box('farbe:b3261a:.63',-.2,w*.66,2.4,3.4,3.3,4.0); B.text('farbe:efe3cc:.7','TANKSTELLE',w*.32,2.38,3.65,.46,breit=5.5)
    B.box('farbe:d9cfb8:.6',3.6,w+.3,-2,2.2,4.1,4.6); B.box('farbe:b3261a:.62',3.55,w+.35,-2.05,-2,4.1,4.34); [B.zyl('farbe:c9c0ae:.58',a,-.2,0,4.1,.14) for a in(4.6,w-.9)]; B.text('neon:ffab24:2.6','24 h',w-1.5,-2.1,4.36,.34,dick=.02)
    for a in(6.1,8.1): B.box('farbe:b3261a:.55',a-.4,a+.4,-.5,.1,.15,1.75); B.box('farbe:e6dac0:.6',a-.33,a+.33,-.53,-.5,1.0,1.6); B.box('dunkel',a-.25,a+.25,-.55,-.53,1.2,1.5); B.rohr('dunkel',(a+.4,-.3,1.3),(a+.7,-.4,.5),.035); B.rohr('dunkel',(a+.7,-.4,.5),(a+.45,-.4,1.0),.035)
    B.box('stein:8d8578:1.2',5.3,8.9,-.9,.5,0,.15); B.licht(7.1,-.6,3.8,'ffe0b0',160,.8); schutt(B,R,0,w,20); B.zyl('farbe:c9c0ae:.55',.6,-.8,0,6.6,.12); B.rad('farbe:b3261a:.62',.6,-1.0,-.8,7.1,.95); B.text('farbe:efe3cc:.7','GAS',.6,-1.05,7.1,.5); return(-1,w+2.4,-.25,8.3)
# ========== 2 Altstadt ==========
def giebelhaus(B,R,w,st,name=None,balken='holz:3b2517',putz='putz:cbb994:.70',lad=None,licht=.45,dachm='dach:6e3324',eg=3.1,og=2.7,grund='stein:8e8678:1.1',gieb=4.2,muster=0,schild='gold'):
    """Fachwerkhaus, Giebel zur Straße, jedes Geschoss kragt etwas vor"""
    B.wand(grund,0,w,0,eg,[(w*.5-.6,w*.5+.6,0,2.4),(.5,w*.5-1.1,.95,2.35),(w*.5+1.1,w-.5,.95,2.35)]); B.box(grund,0,.3,.35,8,0,eg); B.box(grund,w-.3,w,.35,8,0,eg)
    for a,b in((.5,w*.5-1.1),(w*.5+1.1,w-.5)): 
        x=(a+b)/2; fenster(B,R,x,.95,b-a,1.4,'sprosse','warm' if R.random()<licht+.25 else None,'farbe:cfc2a4:.7',bank=balken+':q'); B.box(balken+':q',a-.1,b+.1,-.3,-.05,.75,.95); [B.zyl('laub',R.uniform(a,b),-.2,.9,R.uniform(1.1,1.35),.16,.05,6) for _ in range(9)]
    haustuer(B,R,w*.5,1.2,2.3,'holz:4a2c18',1,'stein:9a9080:.8',licht='ffa648')
    if name: B.box('holz:2c1a10:q',w*.12,w*.88,-.16,-.02,2.52,3.02); B.text('farbe:d8b25a:.8',name,w/2,-.19,2.77,.34,'UnifrakturMaguntia-Book.ttf' if schild=='gold' else 'Cardo-Bold.ttf',.02,breit=w*.7)
    n=max(4,round(w/1.35)); y=0
    for s in range(st):
        z=eg+og*s; y=-.22*(s+1); lo=[]; d=.16
        fx=[i for i in range(n) if i%2==(1 if n%2 else s%2)] ; fw=w/n
        for i in fx: lo.append((fw*(i+.5)-.42,fw*(i+.5)+.42,z+.95,z+2.2))
        B.wand(putz,0,w,z,z+og,lo,y+.05,y+.35); [B.box(putz,a,b,y+.35,8,z,z+og) for a,b in((0,.25),(w-.25,w))]
        for i in range(-1,int(w/.5)+1): a=.25+i*.5; 0<=a<w and B.box(balken+':q',a,a+.2,y-.12,y+.3,z-.18,z+.02)
        for zz in(z,z+.82,z+2.24,z+og-d): B.box(balken+':q',0,w,y-.03,y+.1,zz,zz+d)
        for i in range(n+1): a=min(max(fw*i,d/2),w-d/2); B.box(balken,a-d/2,a+d/2,y-.03,y+.1,z,z+og)
        for i in range(n):
            a0,a1=fw*i+d/2,fw*(i+1)-d/2
            if i in fx: 
                x=fw*(i+.5); B2=Versatz(B,y); fenster(B2,R,x,z+.97,.86,1.25,'sprosse','warm' if R.random()<licht else None,'farbe:d8ccb0:.72',bank=None,laden=R.choice(['holz:2f4a34','holz:6a2a1e',None])); B.rohr(balken,(a0,y,z+.16),(a1,y,z+.82),.06); B.rohr(balken,(a1,y,z+.16),(a0,y,z+.82),.06)
            elif (i+s+muster)%2: B.rohr(balken,(a0,y,z+.16),(a1,y,z+og-.16),.075)
            else: B.rohr(balken,(a1,y,z+.16),(a0,y,z+og-.16),.075); B.rohr(balken,(a0,y,z+.95),(a1,y,z+2.1),.05)
    z=eg+og*st; y-=.15; c=w/2
    B.prism(putz,[(0,z),(w,z),(c,z+gieb)],y+.05,y+.35); B.box(balken+':q',-.05,w+.05,y-.05,y+.1,z-.05,z+.16)
    for zz in(.33,.64): a=c*zz; B.box(balken+':q',a,w-a,y-.03,y+.1,z+gieb*zz,z+gieb*zz+.15)
    for q in(.25,.5,.75): a=w*q; B.box(balken,a-.07,a+.07,y-.03,y+.1,z,z+gieb*(1-abs(q-.5)*2)-.1)
    B2=Versatz(B,y); fenster(B2,R,c-.7 if w>6 else c,z+.35,.7,.9,'kreuz','warm' if R.random()<.6 else None,'farbe:d8ccb0:.72',bank=None); B.rad('dunkel',c,y-.04,y+.1,z+gieb*.5,.2)
    for a,b in((-.45,c),(w+.45,c)): # Dachflächen mit Ortgang
        m=dachm; zz0=z-gieb*.45/c*1.0; B.poly(m,[(a,y-.35,zz0),(b,y-.35,z+gieb+.05),(b,8,z+gieb+.05),(a,8,zz0)],[(0,1,2,3),(3,2,1,0)]); B.poly(m,[(a,y-.35,zz0-.16),(b,y-.35,z+gieb-.13),(b,y-.35,z+gieb+.08),(a,y-.35,zz0+.05)],[(0,1,2,3),(3,2,1,0)]); B.rohr(balken,(a,y-.3,zz0-.12),(b,y-.3,z+gieb-.12),.1)
    schornstein(B,c+w*.2,1.5,z+gieb*.55,1.9); return(-1.0,w+2.3,-.25,z+gieb+1.0)
class Versatz: # Bauteile auf eine vorkragende Wand setzen
    def __init__(s,B,y): s.B,s.v=B,y
    def box(s,m,a,b,c,d,*r): s.B.box(m,a,b,c+s.v,d+s.v,*r)
    def rad(s,m,x,a,b,*r,**k): s.B.rad(m,x,a+s.v,b+s.v,*r,**k)
@S('b_ochsen','nacht')
def _(B,R): 
    r=giebelhaus(B,R,8.2,2,'Gasthaus zum Ochsen'); B.rohr('farbe:2a2420',(7.4,0,4.4),(7.4,-1.1,4.4),.03); B.box('farbe:6a2018:.7',7.0,7.8,-1.1,-1.03,3.3,4.2); B.text('farbe:d8b25a:.8','OX',7.4,-1.12,3.78,.34); return r
@S('b_baecker','nacht')
def _(B,R): return giebelhaus(B,R,6.2,2,'Bäckerei',putz='putz:b98a62:.72',balken='holz:2c1c13',muster=1,gieb=4.0,dachm='dach:5a2c22')
@S('b_schmal','nacht')
def _(B,R): return giebelhaus(B,R,5.0,3,None,putz='putz:d8cdb0:.68',balken='holz:4a2e1c',gieb=3.8,dachm='dach:4a3a38')
@S('b_apotheke','nacht')
def _(B,R): 
    r=giebelhaus(B,R,9.4,2,'Alte Apotheke',putz='putz:a7a98a:.70',balken='holz:33241a',gieb=5.0,muster=1); B.box('farbe:20241f:.8',-.1,.0,-1.2,-.1,4.6,4.66); B.box('neon:3cff6a:2.6',.2,.5,-1.2,-1.15,3.2,4.2); B.box('neon:3cff6a:2.6',-.15,.85,-1.2,-1.15,3.55,3.85); B.licht(.3,-1.6,3.7,'5aff86',70,.4); return r
@S('b_rathaus','nacht')
def _(B,R):
    w=11
    def ex(B,R,x0,x1,H,eg,og):
        for i in range(4): a=x0+.9+i*3.07; 
        balkon(B,R,w/2,eg+.15,4.2,'stein:a89c88:1.2'); B.prism('stein:b0a48e:1.1',[(w/2-2,H),(w/2+2,H),(w/2+2,H+2.6),(w/2+1.3,H+3.4),(w/2+.8,H+4.6),(w/2,H+5.3),(w/2-.8,H+4.6),(w/2-1.3,H+3.4),(w/2-2,H+2.6)],-.2,.5)
        B.rad('farbe:e9dcc0:.75',w/2,-.27,-.2,H+2,1.15); B.rad('farbe:3a2a18:.9',w/2,-.3,-.2,H+2,1.25,r2=1.12); [B.box('farbe:20160e:.9',w/2+math.sin(i*.5236)*.95-.04,w/2+math.sin(i*.5236)*.95+.04,-.3,-.27,H+2+math.cos(i*.5236)*.95-.09,H+2+math.cos(i*.5236)*.95+.09) for i in range(12)]; B.box('farbe:20160e:.9',w/2-.05,w/2+.05,-.32,-.29,H+1.8,H+2.85); B.box('farbe:20160e:.9',w/2-.04,w/2+.04,-.33,-.30,H+1.75,H+2.65,1.1); B.licht(w/2,-1.4,H+1.2,'ffc070',60,.4)
        [lampe(B,a,2.3,'ffa648',50) for a in(2.3,8.7)]
    H=haus(B,R,0,w,2,eg=3.8,og=3.3,wand='stein:9c9382:1.15',erd='tuer',achsen=5,extra=[ex],lichter=.5,fst='sprosse',dach='sattel',fw=.95,sim='stein:bdb19a:2',dachm='dach:3f3f46'); return(-.8,w+2.4,-.25,H+5.9)
@S('b_tor','nacht')
def _(B,R): # Stadttor mit Turm
    m='stein:857c6e:.95'; w=7
    def bog(x0,x1,z,r,y0,y1): 
        c=(x0+x1)/2; n=14; pts=[(c-r*math.cos(math.pi*i/n),z+r*math.sin(math.pi*i/n)) for i in range(n+1)]
        for (a,b),(e,f) in zip(pts,pts[1:]): B.prism(m,[(a,b),(e,f),(e,z+r+.6),(a,z+r+.6)],y0,y1)
    B.box(m,0,1.9,0,3,0,5.2); B.box(m,w-1.9,w,0,3,0,5.2); bog(1.9,w-1.9,3,1.6,0,3); B.box(m,0,w,0,3,5.2,11); B.box('dunkel',1.2,w-2.1,2.9,3,0,5)
    for i in range(7): a=2.1+i*.45; B.rohr('farbe:2a2420:.5',(a,.5,2.6),(a,.5,5),.04)
    for i in range(6): a=i*w/5.5; B.box(m,a,a+.75,-.35,.4,11,12.1)
    B.box(m,-.1,w+.1,-.35,.4,10.6,11); [B.box(m,a,a+.3,-.3,0,10.1,10.6) for a in [i*.72 for i in range(10)]]
    for x,z in((1.7,7.2),(w-1.7,7.2),(w/2,8.8)): fenster(B,R,x,z,.55,1.3,'kreuz','warm','holz:3a2618',bank=None)
    B.poly('dach:3a3438',[(-.4,-.6,12),(w+.4,-.6,12),(w+.4,3.6,12),(-.4,3.6,12),(w/2,1.5,17)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]); B.rohr('farbe:b08a3a:.8',(w/2,1.5,16.8),(w/2,1.5,18.1),.05); B.rohr('farbe:b08a3a:.8',(w/2-.35,1.5,17.6),(w/2+.35,1.5,17.6),.05)
    lampe(B,1.2,2.6,'ffa648',70); lampe(B,w-1.2,2.6,'ffa648',70); return(-.9,w+1.9,-.25,18.3)
# ========== 3 Hafen ==========
CF=['8a3420','2c5a66','a8792c','4b5a3a','6d6f6a','8a5a2c']
def container(B,x,z,l=6.1,h=2.6,c='8a3420',y=0,t=2.4,schr='MELO LINE'):
    m=f'well:{c}:30'; f=f'farbe:{c}:.56'; B.box(m,x+.1,x+l-.1,y,y+t,z+.12,z+h-.1); [B.box(f,a,b,y-.05,y+t,p,q) for a,b,p,q in((x,x+.16,z,z+h),(x+l-.16,x+l,z,z+h),(x,x+l,z,z+.16),(x,x+l,z+h-.14,z+h))]
    if schr: B.text('farbe:e6dcc6:.55',schr,x+l*.5,y-.07,z+h*.56,.55*h/2.6,dick=.01,breit=l*.72)
def kranbalken(B,a,b,br,m):
    for dx,dz in((0,0),(0,br)): B.rohr(m,(a[0],a[1],a[2]+dz),(b[0],b[1],b[2]+dz),.07)
    n=max(3,int(abs(b[0]-a[0])/br)); 
    for i in range(n): u,v=i/n,(i+1)/n; P=lambda t,d:(a[0]+(b[0]-a[0])*t,a[1],a[2]+(b[2]-a[2])*t+d); B.rohr(m,P(u,0 if i%2 else br),P(v,br if i%2 else 0),.035)
@S('c_stapel1','nebel')
def _(B,R):
    for s,(n,off) in enumerate(((2,0),(2,.3),(1,3.2),(1,2.9))):
        for i in range(n): container(B,off+i*6.25,s*2.62,c=R.choice(CF),schr=R.choice(['MELO LINE','NAHE CARGO',None,'KIRN SHIPPING']))
    return(-.5,14.0,-.25,11)
@S('c_stapel2','nebel')
def _(B,R):
    for s in range(3): container(B,.2*s,s*2.62,c=CF[(s*2+1)%6],schr=[None,'NAHE CARGO','MELO LINE'][s])
    container(B,6.5,0,c=CF[4],schr=None); return(-.5,13.6,-.25,8.2)
@S('c_lager','nebel')
def _(B,R):
    w=14; lo=[(1,4.6,0,4.2),(5.6,9.2,0,4.2),(10.6,13.2,1.2,3.6)]; B.wand('brick:7a4434',0,w,0,7.2,lo+[(a,a+1.5,5,6.4) for a in(1.2,3.6,6,8.4,10.8)]); B.box('brick:7a4434',w-.3,w,.35,9,0,7.2)
    for a,b in((1,4.6),): B.box('well:5d6f6c:24',a,b,.2,.25,0,4.2)
    B.box('well:5d6f6c:24',5.6,9.2,.2,.25,2.1,4.2); B.box('dunkel',5.0,9.2,2,2.1,0,2.4); B.box('brick:5a3024',5.3,5.6,.35,2.1,0,4.2); [B.box('holz:7d5a34:q',6+i*1.05,6.95+i*1.05,.6,1.5,0,.9) for i in range(3)]; fenster(B,R,11.9,1.2,2.6,2.4,'sprosse','warm','farbe:5a625e:.5')
    for a in(1.2,3.6,6,8.4,10.8): fenster(B,R,a+.75,5,1.5,1.4,'sprosse','warm' if R.random()<.35 else None,'farbe:5a625e:.5',bank='stein:a39a8a:2')
    B.box('farbe:20302e:.58',2.2,11.8,-.16,0,4.25,4.9); B.text('farbe:e0d3b4:.56','LAGERHAUS 13',7,-.18,4.57,.46,'ArchivoBlack-Regular.ttf',breit=6.4)
    for i in range(4): a=i*3.5; B.prism('brick:7a4434',[(a,7.2),(a+3.5,7.2),(a+3.5,9.3)],0,.35); B.poly('well:566260:9',[(a-.05,-.2,7.25),(a+3.5,-.2,9.38),(a+3.5,9,9.38),(a-.05,9,7.25)],[(0,1,2,3)]); B.poly('glas',[(a+3.5,.35,7.25),(a+3.5,9,7.25),(a+3.5,9,9.3),(a+3.5,.35,9.3)],[(0,1,2,3)])
    [lampe(B,a,4.5,'ffd08a',90,t=.9) for a in(.6,5.1,10)]; regenrohr(B,13.6,7); return(-.5,w+2.6,-.25,9.8)
@S('c_kran','nebel')
def _(B,R):
    m='farbe:b88a1e:.57'; 
    for a in(1,7): 
        for d in(-.5,.5): B.rohr(m,(a+d,0,0),(a+d*.6,0,13),.12)
        for i in range(10): z=i*1.3; B.rohr(m,(a-.5,0,z),(a+.48,0,z+1.3),.05); B.rohr(m,(a+.5,0,z),(a-.48,0,z+1.3),.05)
        B.box('farbe:3a3c3a:.5',a-.9,a+.9,-.4,.4,0,.5)
    kranbalken(B,(-6,0,13),(14,0,13),1.3,m); kranbalken(B,(.5,0,7),(7.5,0,7),.8,m); B.rohr(m,(4,0,14.3),(4,0,18),.14); B.rohr(m,(4,0,18),(13.5,0,14.3),.04); B.rohr(m,(4,0,18),(-5.5,0,14.3),.04)
    B.box('farbe:b88a1e:.6',2.8,5,-.6,1.2,11,13); B.box('innen:ffb45a:1',2.95,4.85,-.64,-.6,11.7,12.7); B.rohr('dunkel',(11,0,13),(11,0,7.6),.03); B.rohr('dunkel',(10.5,0,13),(10.9,0,7.6),.03); container(B,8.2,4.9,c='2c5a66',schr=None,l=5.4,h=2.4,y=-.3); return(-6.4,14.4,-.25,18.4)
@S('c_tanks','nebel')
def _(B,R):
    for x,y,r,h,c in((2.4,2.6,2.3,7.6,'c2c0ae'),(7.4,2.9,2.4,6.2,'b3b5a4'),(11.6,2.4,1.5,8.8,'a88458')):
        B.zyl(f'farbe:{c}:.57',x,y,0,h,r,n=36); B.zyl(f'farbe:{c}:.6',x,y,h,h+.9,r,.3,36); [B.zyl('farbe:4a4e48:.5',x,y,z,z+.08,r+.04,n=36) for z in(h*.33,h*.66,h)]
        for i in range(int(h/.4)): B.box('farbe:3a3e3a:.5',x-.2,x+.2,y-r-.12,y-r-.08,.3+i*.4,.34+i*.4)
        [B.box('farbe:3a3e3a:.5',x+d-.02,x+d+.02,y-r-.13,y-r-.07,0,h+.6) for d in(-.22,.22)]
    B.rohr('farbe:6a7a6a:.55',(-.5,0,3.4),(13.6,0,3.4),.22,14); B.rohr('farbe:8a4a2c:.5',(-.5,0,2.8),(13.6,0,2.8),.16,12); [B.rohr('farbe:3a3e3a:.5',(a,0,0),(a,0,3.6),.08) for a in(.4,5,9.6,13.2)]; B.text('farbe:8a2318:.56','GIFT',7.4,.45,4.5,1.2,dick=.01); return(-.5,14.6,-.25,10.4)
@S('c_kontor','nebel')
def _(B,R):
    w=8.5
    def ex(B,R,x0,x1,H,eg,og): B.box('farbe:20302e:.58',1.5,7,-.15,0,eg-.75,eg-.15); B.text('farbe:e0d3b4:.56','HAFENAMT',4.25,-.17,eg-.45,.42,'ArchivoBlack-Regular.ttf'); schutt(B,R,-.2,w+.4,26); antenne(B,2,.3,H,3)
    H=haus(B,R,0,w,2,wand='putz:8fa096:.60',erd='tuer',achsen=4,extra=[ex],lichter=.25,ruine=1.7,fst='schieb'); return(-.6,w+2.2,-.25,H+3)
# ========== 4 Dächer ==========
@S('d_hotel','neon')
def _(B,R): return hotel(B,R,stim=.6)
@S('d_diner','neon')
def _(B,R): return diner(B,R,.6)
def turm(B,R,w,st,c1,an,neon,krone):
    og=3.3; H=og*st
    B.box('stein:5a5868:2.2',0,w,.2,7,0,H); n=int(w/1.1)
    for s in range(st):
        for i in range(n):
            a=.25+(w-.5)*i/n; b=a+(w-.5)/n-.28; z=s*og+.8
            if R.random()<an: k=R.choice(LICHT[R.choice(['warm','warm','kalt'])]); B.box(f'innen:{k}:{R.choice([.5,.9,1.4])}',a,b,.17,.2,z,z+1.9); R.random()<.3 and B.box('holz:c9a878:q',a,b,.15,.17,z+R.uniform(.6,1.4),z+1.9)
            else: B.box('glas',a,b,.17,.2,z,z+1.9)
        B.box(c1,0,w,-.05,.25,s*og,s*og+.35)
    for i in range(n+1): a=.1+(w-.5)*i/n; B.box(c1,a,a+.2,-.16,.25,0,H+.5)
    B.box(c1,-.1,w+.1,-.25,.4,H,H+.9); [B.box(f'neon:{neon}:3',a,a+.07,-.2,-.17,1,H+.4) for a in(.16,w-.25)]; B.licht(w/2,-2,H-2,neon,160,1)
    if krone: 
        for i,q in enumerate((.16,.28,.38)): B.box(c1,w*q,w*(1-q),0,5,H+.9+i*1.7,H+2.6+i*1.7); [B.box('innen:ffb45a:1.1',w*q+.3+j*.8,w*q+.7+j*.8,-.03,0,H+1.2+i*1.7,H+2.3+i*1.7) for j in range(int((w*(1-2*q)-.4)/.8))]
        B.zyl(c1,w/2,2,H+6,H+11,.25,.02); B.zyl('neon:ff2a18:6',w/2,1.8,H+10.6,H+10.9,.14)
    return H
@S('d_turm1','neon')
def _(B,R): H=turm(B,R,8,6,'stein:6a6476:1.3',.55,'ff3aa8',True); return(-.5,10,-.2,H+11.2)
@S('d_turm2','neon')
def _(B,R): 
    H=turm(B,R,10,5,'beton:4c5a68',.42,'2f9cff',False); m='farbe:1b1d22:.7'; [B.rohr(m,(a,.5,H+.8),(a,.5,H+2.4),.08) for a in(1.4,5,8.6)]; B.box(m,.6,9.4,.3,.6,H+2.2,H+5.4); B.box('farbe:1a0f18:.8',.8,9.2,.26,.3,H+2.4,H+5.2); B.text('neon:ff2ea0:3.2','NOCTURNA',5,.22,H+4.1,1.25,'Anton-Regular.ttf',.03,breit=7.6); B.text('neon:3ae0ff:2.6','bis die Sonne aufgeht',5,.22,H+2.95,.42,'Pacifico-Regular.ttf',.02,breit=6.6); B.licht(5,-1.2,H+3.8,'ff3aa8',260,1.4); klima(B,2,8); return(-.5,12,-.2,H+5.9)
@S('d_backstein','neon')
def _(B,R):
    w=9
    def ex(B,R,x0,x1,H,eg,og): feuerleiter(B,R,3,3.4,[eg+.3+og*i for i in range(3)]); wassertank(B,6.4,.5,H+.2); antenne(B,1.3,.3,H+.2,2.6); klima(B,7.4,eg+og+.1); klima(B,7.4,eg+og*2+.1); B.box('farbe:20161c:.7',7.9,8.8,-.9,-.6,eg+.6,eg+7); B.text('neon:3cff6a:2.8','BAR',8.35,-.95,eg+3.8,1.5,dick=.03,hoch=True); B.licht(8.2,-1.8,eg+4,'3cff6a',150,.6)
    H=haus(B,R,0,w,4,wand='brick:5d3a3c',achsen=4,extra=[ex],lichter=.55,fst='schieb'); return(-.6,w+2.2,-.25,H+4.8)
# ========== 5 U-Bahn ==========
def station(B,R,w,mitte):
    k='kachel:b9bfa4:.15'; g='kachel:3f5a48:.15'; 
    B.wand(k,0,w,0,5.2,[(1.2,w-1.2,.6,3.9)] if mitte else [],0,.4); B.box(g,0,w,-.03,.02,3.95,4.4); B.box(g,0,w,-.05,.02,0,.55); [B.box(k,a,a+.75,-.28,.05,0,5.2) for a in(0,w-.75)]; [B.box(g,a-.04,a+.79,-.32,.05,z,z+.25) for a in(0,w-.75) for z in(0,4.6)]
    B.box('beton:6a675c',0,w,-.5,.4,5.2,6.4); 
    for i in range(4): a=w*(i+.5)/4; B.box('farbe:4a4c44:.5',a-.55,a+.55,-.42,-.2,5.02,5.18); R.random()<.72 and (B.box('neon:e6f6c8:5',a-.48,a+.48,-.36,-.26,4.96,5.02),B.licht(a,-.7,4.75,'e0f2c0',38,.3))
    B.rohr('farbe:5a4a34:.5',(0,-.35,4.72),(w,-.35,4.72),.07); B.rohr('farbe:3a3c38:.5',(0,-.4,4.56),(w,-.4,4.56),.045)
@S('e_name','tunnel')
def _(B,R):
    w=10; station(B,R,w,False); B.box('farbe:1c2f5a:.66',2.2,7.8,-.1,0,2.9,3.7); B.text('farbe:efe8d6:.72','MAUERGASSE',5.3,-.12,3.3,.5,'ArchivoBlack-Regular.ttf',.01,breit=4.3); B.box('farbe:2a5ad0:.7',2.35,2.95,-.12,-.1,3.0,3.6); B.text('farbe:efe8d6:.8','U',2.65,-.14,3.3,.42,'ArchivoBlack-Regular.ttf',.01)
    for x,t,c,d in((1.9,'ERWACHET!','8a2318','e8d8b0'),(8.0,'REVEREND ROB','1e1a18','d8a640')): B.box('farbe:b9b09a:.7',x-.72,x+.72,-.08,0,.85,2.7); B.box(f'farbe:{c}:.66',x-.64,x+.64,-.1,-.08,.93,2.62); B.text(f'farbe:{d}:.75',t,x,-.12,2.3,.24,'Anton-Regular.ttf',.01,breit=1.1); B.box(f'farbe:{d}:.72',x-.06,x+.06,-.12,-.1,1.1,2.0); B.box(f'farbe:{d}:.72',x-.3,x+.3,-.12,-.1,1.62,1.74)
    [B.box('holz:6a4a2a:q',3.4,6.6,-.75,-.3,.42+i*0,.5) for i in range(1)]; [B.box('farbe:3a3c38:.5',a,a+.08,-.7,-.3,0,.45) for a in(3.7,6.2)]; return(0,w,-.02,6.3)
@S('e_bogen','tunnel')
def _(B,R):
    w=10; station(B,R,w,True); B.box('beton:3a3a34',1.2,w-1.2,2.8,2.9,0,4); B.box('ziegelinnen',1.2,w-1.2,.4,2.8,.55,.6); [B.rohr('farbe:5a4a34:.45',(1.2,2.5,z),(w-1.2,2.5,z),.09) for z in(1.2,1.5,3.4)]; [B.box('farbe:2a2c28:.5',1.3+i*.62,1.35+i*.62,.15,.2,.6,3.9) for i in range(13)]; [B.box('farbe:2a2c28:.5',1.2,w-1.2,.13,.2,z,z+.07) for z in(.7,2.2,3.7)]; B.licht(3,1.8,3.3,'ff4a2a',90,.3); B.zyl('neon:ff2a18:6',3,1.8,3.4,3.6,.1); return(0,w,-.02,6.3)
@S('e_kiosk','tunnel')
def _(B,R):
    w=10; station(B,R,w,False); m='farbe:5a2418:.6'; B.box(m,2.4,7.4,-.9,0,0,.95); B.box(m,2.4,7.4,-.9,0,2.5,3.5); B.box(m,2.4,2.6,-.9,0,.9,2.6); B.box(m,7.2,7.4,-.9,0,.9,2.6); B.box('innen:ffb45a:.8',2.6,7.2,-.06,-.03,.95,2.5); [B.box(R.choice(['farbe:a03a28:.9','farbe:cdb98a:.9','farbe:2f5a58:.9']),2.7+i*.3,2.92+i*.3,-.3,-.1,z,z+.3) for i in range(15) for z in(1.0,1.55) if R.random()<.7]; B.box('holz:7a5230:q',2.3,7.5,-1.1,-.6,.93,1.0); B.text('neon:ffab24:3','KIOSK',4.9,-.95,3.0,.62,dick=.03); B.licht(4.9,-1.6,2.4,'ffb45a',110,.5); [B.box('holz:8f6d47:q',2.3,4.9,-.98-.02*i,-.94-.02*i,1.2+i*.4,1.38+i*.4,R.uniform(-.1,.1)) for i in range(3)]; return(0,w,-.02,6.3)
@S('e_zug','tunnel')
def _(B,R): # stehender, demolierter Wagen
    w=15; m='farbe:b0702a:.62'; d='farbe:8f8c78:.6'; 
    fe=[(a,a+1.35,1.75,2.85) for a in(1.0,4.3,5.85,9.0,10.55,13)]; tu=[(2.75,3.95,.85,2.95),(7.45,8.65,.85,2.95),(12.0,12.9,.85,2.95)]; B.wand(m,0,w,.75,3.5,fe+tu,0,.12); B.box(d,0,w,-.02,0,1.45,1.6); B.box('innen:cfe0a0:.5',0,w-.4,1.0,1.1,.8,3.4); B.box(m,w-.12,w,0,2.4,.75,3.5); B.box(m,0,.12,0,2.4,.75,3.5); [B.box('farbe:8a3a20:.6',a,a+.9,.6,1.0,.85,1.35) for a in(1.2,4.6,5.9,9.2,10.6)]; B.box('farbe:4a4a40:.5',0,w,.12,2.3,.7,.8)
    for q in fe: B.box('farbe:3a3a34:.6',q[0],q[1],.05,.1,q[2],q[2]+.06); R.random()<.6 and B.box('glas',q[0],q[1],.07,.09,q[2],q[3])
    for q in tu: c=R.uniform(.25,.6); B.box(d,q[0],q[0]+c,.03,.09,q[2],q[3]); B.box(d,q[1]-c,q[1],.03,.09,q[2],q[3])
    [B.licht(a,1.2,3.2,'d8f0a0',40,.3) for a in(2,7,12)]; B.prism('farbe:6a675c:.55',[(0,3.5),(w,3.5),(w-.2,3.9),(.2,3.9)],0,2.4); B.box('farbe:24241f:.6',.3,w-.3,.2,2,.25,.75); [(B.rad('farbe:3a3632:.5',a,-.05,.15,.42,.42),B.rad('dunkel',a,-.07,-.05,.42,.1)) for a in(1.6,2.9,w-2.9,w-1.6)]; B.text('farbe:efe8d6:.66','U13',6.95,-.02,1.2,.34,'ArchivoBlack-Regular.ttf',.01); return(-.3,w+.7,-.05,4.1)
# ========== 6 Kathedrale ==========
@S('f_dom','feuer',70)
def _(B,R):
    m='stein:6f665c:1.05'; s='stein:8a7f70:1.6'; gl='innen:ff6a20:1.5'; w=18
    def spitz(x,z,br,h,y,tiefe=.4,licht=gl): # gotisches Fenster
        n=8; L=[(x-br/2,z)]+[(x-br/2+br*.5*(1-math.cos(i/n*math.pi/2)),z+h-br*.9+br*.9*math.sin(i/n*math.pi/2)) for i in range(n+1)]; Q=L+[(2*x-a,b) for a,b in reversed(L)]; B.prism(licht,Q,y-.03,y-.01); 
        for (a,b),(c,d) in zip(Q,Q[1:]): B.rohr(s,(a,y-.1,b),(c,y-.1,d),.12)
        [B.rohr(s,(x+q*br,y-.08,z),(x+q*br,y-.08,z+h-br*(.18 if q==0 else .55)),.05) for q in(-.25,0,.25)]
    for tx in(0,w-5):
        B.box(m,tx,tx+5,0,5,0,19); [B.box(m,a,a+.9,-.6,.1,0,16) for a in(tx-.2,tx+4.3)]; [B.prism(m,[(a-.1,16),(a+1,16),(a+.45,18.6)],-.6,.1) for a in(tx-.2,tx+4.3)]; spitz(tx+2.5,2.4,1.7,5,0); spitz(tx+2.5,9.2,1.7,6.2,0); [B.box(s,tx-.3,tx+5.3,-.35,.1,z,z+.35) for z in(8.2,16.2,18.8)]
        if tx: B.poly('dach:3a3438',[(tx-.3,-.3,19.1),(tx+5.3,-.3,19.1),(tx+5.3,5,19.1),(tx-.3,5,19.1),(tx+2.5,2.3,29)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
        else: f=schaden_oben(R,0,5,21.5,2.4); B.wand(m,0,5,19,21.5,[],0,.6,f); [B.rohr('glut:1.5',(R.uniform(.3,4.7),.5,19),(R.uniform(.3,4.7),.4,R.uniform(20.5,23)),.12) for _ in range(8)]
    B.box(m,5,w-5,.4,6,0,14); B.prism(m,[(5,14),(w-5,14),(w/2,18.4)],.4,1); B.rohr(s,(5,.3,14),(w/2,.3,18.5),.2); B.rohr(s,(w-5,.3,14),(w/2,.3,18.5),.2)
    B.rad(gl,w/2,.34,.38,11,2.3,40); B.rad(s,w/2,.05,.4,11,2.65,40,2.25); [B.rohr(s,(w/2,.2,11),(w/2+2.3*math.cos(i*math.pi/6),.2,11+2.3*math.sin(i*math.pi/6)),.07) for i in range(12)]; B.rad(s,w/2,.1,.4,11,.6,24)
    [B.rad(s,w/2+1.6*math.cos(i*math.pi/6+.26),.12,.3,11+1.6*math.sin(i*math.pi/6+.26),.4,16,.3) for i in range(12)]
    spitz(w/2,0,3.4,6.6,.4,licht='innen:ff8a34:2.0'); [spitz(w/2+d*3,1.2,1.0,4.6,.4) for d in(-1,1)]; B.box(s,5,w-5,0,.5,7.6,7.95); [B.box(s,5.5+i*.75,5.75+i*.75,.1,.5,7.0,7.6) for i in range(10)]; B.licht(w/2,-2.4,3,'ff8a3c',420,1); B.licht(w/2,-3,11,'ff6a2a',300,1); [B.box('stein:7a7064:2',w/2-3+i*.3,w/2+3-i*.3,-2+i*.4,.4,i*.16,i*.16+.16) for i in range(4)]
    B.rohr('farbe:b08a3a:.8',(w-2.5,2.3,28.8),(w-2.5,2.3,31),.07); B.rohr('farbe:b08a3a:.8',(w-3.1,2.3,30.2),(w-1.9,2.3,30.2),.07); schutt(B,R,-.5,6,30,('stein:6f665c:1.05','ruß')); return(-.9,w+1.9,-.2,31.3)
@S('f_bank','feuer')
def _(B,R):
    w=13; m='stein:a3937c:1.7'; s='stein:b5a48a:3'; B.wand(m,0,w,0,9.5,[(w/2-1,w/2+1,.8,4.4)]+[(a-.6,a+.6,z,z+2) for a in(2.1,10.9) for z in(1.8,6)],1.6,2); B.box('dunkel',0,w,2.2,2.3,0,9); B.box('innen:ff8a3c:1.2',w/2-1,w/2+1,2.1,2.2,.8,4.4); [fenster(Versatz(B,1.6),R,a,z,1.2,2,'sprosse','warm','farbe:4a3a28:.6') for a in(2.1,10.9) for z in(1.8,6)]
    for i in range(6):
        a=1+i*2.2; h=7.1 if i!=4 else 3.1; B.zyl(s,a,.3,1.1,1.1+h,.48,.42,22); B.box(s,a-.62,a+.62,-.35,.95,.8,1.1); 
        if i!=4: B.box(s,a-.66,a+.66,-.38,1,8.1,8.5); [B.rad(s,a+d*.5,-.42,-.3,8.1,.22,14) for d in(-1,1)]
    B.box(s,-.3,w+.3,-.5,2,8.5,9.7); B.text('farbe:4a2a18:.8','STAATSBANK',w/2,-.53,9.1,.62,'Cardo-Bold.ttf',.03,breit=6.5); B.prism(s,[(-.5,9.7),(w+.5,9.7),(w/2,12.6)],-.6,2); B.prism('stein:7a6c5a:3',[(.6,9.95),(w-.6,9.95),(w/2,12.1)],-.64,-.6); B.rad('farbe:b08a3a:.7',w/2,-.74,-.64,10.9,.55); [B.box(m,-.3-i*.2,w+.3+i*.2,-.6-i*.35,1.6,.8-(i+1)*.2,.8-i*.2) for i in range(4)]; B.licht(w/2,-.6,3,'ff7a2c',220,1); schutt(B,R,8,12,26,('stein:b5a48a:3',)); return(-1.2,w+1.6,-.2,13)
def brand(B,R,w,st,wand):
    def ex(B,R,x0,x1,H,eg,og):
        schutt(B,R,x0-.3,x1+.5,40,('ruß','brick:5a3024')); [B.rohr('glut:1.5',(R.uniform(.5,w-.5),1.5,H-R.uniform(3,5)),(R.uniform(.5,w-.5),1,H-R.uniform(.2,1.6)),.1) for _ in range(12)]; [B.licht(R.uniform(1,w-1),1.6,eg+og*i+1.2,'ff6a1c',260,.6) for i in range(st) for _ in range(2)]
    H=haus(B,R,0,w,st,wand=wand,erd='tuer',achsen=max(3,round(w/3)),extra=[ex],ruine=3.4,lichter=.8,lichtart='rot'); return(-.6,w+2.2,-.2,H+.8)
@S('f_brand1','feuer')
def _(B,R): LICHT['rot']=['ff6a1c','ff8a2c','ff4a10']; return brand(B,R,9,3,'brick:5a2c22')
@S('f_brand2','feuer')
def _(B,R): LICHT['rot']=['ff6a1c','ff8a2c','ff4a10']; return brand(B,R,12,4,'putz:8f7f6a:.56')
@S('f_statue','feuer')
def _(B,R): # Denkmal: Engel mit Schwert, abgebrochener Flügel
    s='stein:8f8676:2.5'; B.box(s,0,4,0,3,0,.5); B.box(s,.5,3.5,.3,2.7,.5,1); B.box('stein:7a7062:1.4',.9,3.1,.6,2.4,1,4); B.box(s,.7,3.3,.4,2.6,4,4.4); B.text('farbe:3a2a18:.9','PAX',2,.57,2.6,.6,'Cardo-Bold.ttf',.02)
    x=2; B.zyl(s,x,1.5,4.4,6.6,.75,.34,18); B.zyl(s,x,1.5,6.5,7.4,.34,.46,14); B.zyl(s,x,1.5,7.4,7.55,.46,.12,14); B.zyl(s,x,1.5,7.5,7.7,.11,.11,10)
    for i in range(7): a=-math.pi/2+math.pi*i/7; b=-math.pi/2+math.pi*(i+1)/7; B.zyl(s,x,1.5,7.95+.27*math.sin(a),7.95+.27*math.sin(b),.24*math.cos(a)+.001,.24*math.cos(b)+.001,14)
    B.rohr(s,(x+.4,1.4,7.3),(x+.95,1.0,7.9),.12); B.rohr(s,(x+.95,1,7.9),(x+1.0,.9,8.7),.1); B.rohr('farbe:b08a3a:.6',(x+1,.9,8.5),(x+1.05,.8,10.8),.05); B.rohr('farbe:b08a3a:.6',(x+.75,.88,8.85),(x+1.3,.88,8.85),.05); B.rohr(s,(x-.4,1.4,7.3),(x-.75,1.2,6.5),.11); B.rohr(s,(x-.75,1.2,6.5),(x-.35,.9,6.2),.09)
    for i in range(9): u=i/8; B.prism(s,[(x-.2,7.1-u*.5),(x-1.1-1.3*math.sin(u*2.2+.5),8.9-u*3.0),(x-1.0-1.2*math.sin(u*2.2+.4),8.5-u*3.0),(x-.2,6.9-u*.5)],1.75+i*.02,1.85+i*.02)
    for i in range(5): u=i/8; B.prism(s,[(x+.2,7.1-u*.5),(x+.9+.3*math.sin(u*2.2+.5),7.9-u*1.6),(x+.9+.25*math.sin(u*2.2+.4),7.6-u*1.6),(x+.2,6.9-u*.5)],1.75+i*.02,1.85+i*.02)
    return(-.5,5,-.2,11)
if __name__=='__main__':
    ziel=sys.argv[1]; q=float(os.environ.get('Q','1')); smp=int(os.environ.get('SMP','18')); namen=[a for a in sys.argv[2:]] or list(W)
    M={}
    for n in namen:
        for k in ([n] if n in W else [x for x in W if x.startswith(n)]):
            try:
                leer(); f,stim,ppm=W[k]; B=Bau(); r=f(B,random.Random(sum(map(ord,k))*7)); B.fertig(); render(f'{ziel}/{k}.png',*r,ppm*q,stim,smp); M[k]=r
                mp=f'{ziel}/{k}.json'; json.dump(dict(x=r[0],b=r[1]-r[0],u=r[2],h=r[3]-r[2],ppm=ppm*q),open(mp,'w'))
            except Exception as e: import traceback; traceback.print_exc(); print('FEHLER',k,e,flush=True)
