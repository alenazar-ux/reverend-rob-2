# Häuser aus dem Baukasten zusammensetzen
import math, random
from bau import *
LICHT={'warm':['ffb45a','ff9a3c','ffc680'],'kalt':['8fc4ff','b9d8ff'],'rot':['ff4a2a'],'gruen':['8dffb0']}
def fenster(B,R,x,z,w,h,st,an,rahmen,kaputt=.25,bogen=False,laden=None,bank='stein:b5a894:2'):
    """Fenster mit Laibung, Rahmen, Scheibe, Zimmerlicht, Gardine oder Brettern"""
    x0,x1=x-w/2,x+w/2; z1=z+h; yg=.24
    if an: 
        c=R.choice(LICHT[an]); s=R.choice([.55,.9,1.3]); B.box(f'innen:{c}:{s}',x0-.02,x1+.02,.34,.36,z-.02,z1+.02)
        k=R.random()
        if k<.45: # Gardinen
            for a,b in((x0,x0+w*R.uniform(.18,.34)),(x1-w*R.uniform(.18,.34),x1)): B.box('stoff:b98a5a:a67748:60',a,b,.27,.30,z+.02,z1)
        elif k<.62: # Rollo halb unten
            B.box('holz:c9a878:q',x0,x1,.27,.29,z+h*R.uniform(.35,.7),z1)
        elif k<.74: # Schatten eines Untoten am Fenster
            cx=x+R.uniform(-.1,.1)*w; B.rad('dunkel',cx,.28,.30,z+h*.62,.13); B.box('dunkel',cx-.24,cx+.24,.28,.30,z,z+h*.55); B.box('dunkel',cx+.1,cx+.2,.28,.30,z+h*.3,z+h*.8,R.uniform(-.5,.5))
    else: 
        B.box('glas' if R.random()>kaputt else 'dunkel',x0,x1,yg,yg+.02,z,z1); B.box('dunkel',x0-.05,x1+.05,.36,.4,z-.05,z1+.05)
        if R.random()<.3: B.box('stoff:8f8574:766c5e:50',x0,x0+w*R.uniform(.3,.5),.265,.28,z+h*R.uniform(0,.3),z1)
    t=.07; fy0,fy1=.16,.25
    for a,b,c,d in((x0,x1,z,z+t),(x0,x1,z1-t,z1),(x0,x0+t,z,z1),(x1-t,x1,z,z1)): B.box(rahmen,a,b,fy0,fy1,c,d)
    if st in('kreuz','sprosse'): B.box(rahmen,x-.03,x+.03,fy0+.02,fy1,z,z1); B.box(rahmen,x0,x1,fy0+.02,fy1,z+h*.64,z+h*.64+.05)
    if st=='sprosse':
        for q in(.22,.43): B.box(rahmen,x0,x1,fy0+.03,fy1,z+h*q,z+h*q+.03)
    if st=='schieb': B.box(rahmen,x0,x1,fy0,fy1,z+h*.48,z+h*.48+.07)
    if bank: B.box(bank,x0-.12,x1+.12,-.13,.1,z-.12,z)
    if laden:
        for d,a in((-1,x0),(1,x1)):
            if R.random()<.14: continue
            sch=R.uniform(-.16,.16) if R.random()<.25 else 0; l0,l1=(a-w*.5,a-.02) if d<0 else (a+.02,a+w*.5)
            B.box(laden,l0,l1,-.07,-.01,z,z1,sch)
            if not sch:
                for i in range(9): B.box(laden,l0+.05,l1-.05,-.10,-.06,z+.08+i*(h-.16)/9,z+.08+(i+.55)*(h-.16)/9)
    if not an and R.random()<.28:
        for i in range(R.randint(2,4)): zz=z+h*(.15+.24*i); B.box('holz:8a6a48:q',x0-.16,x1+.16,-.07-.02*i,-.02-.02*i,zz,zz+.17,R.uniform(-.14,.14))
def gesims(B,m,x0,x1,z,aus=.32,h=.42,konsolen=True):
    B.box(m,x0-.05,x1+.05,-aus*.5,.1,z,z+h*.35); B.box(m,x0-.1,x1+.1,-aus,.1,z+h*.55,z+h); B.box(m,x0-.07,x1+.07,-aus*.75,.1,z+h*.35,z+h*.55)
    if konsolen:
        n=int((x1-x0)/.55)
        for i in range(n+1): a=x0+(x1-x0-.14)*i/n; B.box(m,a,a+.14,-aus*.85,0,z-.24,z+h*.4)
def balkon(B,R,x,z,w,m='beton:9a9288',g='farbe:20262a:.7',t=.95):
    B.box(m,x-w/2,x+w/2,-t,0,z-.16,z); B.box(g,x-w/2,x+w/2,-t,-t+.05,z+.95,z+1.0)
    n=int(w/.13)
    for i in range(n+1): a=x-w/2+w*i/n; B.box(g,a-.012,a+.012,-t+.01,-t+.035,z,z+.96)
    for a in(x-w/2,x+w/2-.04):
        B.box(g,a,a+.04,-t,0,z+.95,z+1.0)
        for i in range(6): B.box(g,a,a+.02,-t+i*t/6,-t+i*t/6+.02,z,z+.96)
    for a in(x-w*.38,x+w*.38): B.prism(m,[(a-.07,z-.16),(a+.07,z-.16),(a+.07,z-.55),(a-.07,z-.55)],-.25,0)
    if R.random()<.6: 
        for i in range(R.randint(1,3)): a=x+R.uniform(-.35,.35)*w; B.zyl('stein:8a4a30:9',a,-t*.5,z,z+.28,.13,.17); [B.zyl('laub',a+R.uniform(-.1,.1),-t*.5+R.uniform(-.1,.1),z+.25,z+R.uniform(.45,.75),.14,.03,6) for _ in range(4)]
def feuerleiter(B,R,x,w,zs,m='farbe:1d2224:.62'):
    t=1.05
    for i,z in enumerate(zs):
        for q in range(int(w/.11)): a=x-w/2+q*.11; B.box(m,a,a+.05,-t,0,z-.04,z)
        for a,b,c,d in((x-w/2,x+w/2,-t,-t+.05),):
            for h in(.5,1.0): B.box(m,a,b,c,d,z+h-.02,z+h+.02)
        for q in range(9): a=x-w/2+w*q/8; B.box(m,a-.014,a+.014,-t,-t+.03,z,z+1)
        for a in(x-w/2,x+w/2): B.rohr(m,(a,-t,z),(a,0,z-.9),.025); [B.box(m,a-.015,a+.015,-t,0,z+h-.02,z+h+.02) for h in(.5,1.0)]
        if i:
            a0,a1=(x-w*.36,x+w*.36) if i%2 else (x+w*.36,x-w*.36); zz=zs[i-1]
            for y in(-t*.72,-t*.34): B.rohr(m,(a0,y,zz),(a1,y,z),.028); B.rohr(m,(a0,y,zz+.85),(a1,y,z+.85),.016)
            n=13
            for q in range(1,n): u=q/n; a=a0+(a1-a0)*u; B.box(m,a-.11,a+.11,-t*.72,-t*.34,zz+(z-zz)*u-.015,zz+(z-zz)*u+.015)
    a=x+w*.3; z=zs[0]
    for q in(-.2,.2): B.box(m,a+q-.02,a+q+.02,-t*.6,-t*.55,z-2.3,z+.1)
    for q in range(8): B.box(m,a-.2,a+.2,-t*.6,-t*.56,z-2.2+q*.29,z-2.17+q*.29)
def markise(B,x0,x1,z,c1,c2,t=1.3,h=.75,zerrissen=False):
    n=max(6,int((x1-x0)/.3)); w=(x1-x0)/n
    for i in range(n):
        m=f'stoff:{c1}:{c1}' if i%2 else f'stoff:{c2}:{c2}'; a=x0+i*w
        if zerrissen and i%5==2: continue
        B.poly(m,[(a,0,z+h),(a+w,0,z+h),(a+w,-t,z),(a,-t,z)],[(0,1,2,3),(3,2,1,0)]); B.prism(m,[(a,z),(a+w,z),(a+w,z-.14),(a+w/2,z-.24),(a,z-.14)],-t-.015,-t)
def klima(B,x,z): 
    B.box('farbe:b9b6ac:.62',x-.42,x+.42,-.42,0,z,z+.6); B.rad('dunkel',x-.08,-.44,-.42,z+.3,.23); [B.box('farbe:7d7b74:.7',x-.33,x+.17,-.46,-.44,z+.1+i*.08,z+.12+i*.08) for i in range(6)]; B.box('farbe:30302e',x-.4,x-.35,-.4,0,z-.25,z); B.box('farbe:30302e',x+.35,x+.4,-.4,0,z-.25,z)
def regenrohr(B,x,z1,m='farbe:5c5f5c:.58'):
    B.zyl(m,x,-.10,0.2,z1,.065,n=10); [B.box(m,x-.1,x+.1,-.18,0,z,z+.06) for z in (1,3.4,6.1,9) if z<z1]; B.rohr(m,(x,-.1,.2),(x+.02,-.35,.05),.065)
def lampe(B,x,z,c='ffb45a',p=60,m='farbe:1b1d1e:.8',t=.55):
    B.rohr(m,(x,0,z+.25),(x,-t,z+.3),.025); B.zyl(m,x,-t,z+.1,z+.3,.2,.05); B.zyl(f'neon:{c}:14',x,-t,z+.02,z+.1,.09); B.licht(x,-t,z-.1,c,p)
def laden(B,R,x0,x1,z1,name,c,an='warm',art='fenster',schild='neon',sf='Anton-Regular.ttf',rahmen='holz:3a2618',marki=None,tuer=None):
    """Ladenfront im Erdgeschoss"""
    w=x1-x0; tw=1.15; tx=x0+w*(tuer if tuer is not None else .5); h=z1-.95
    lo=[(x0+.15,tx-tw/2-.12,.55,h),(tx-tw/2,tx+tw/2,0,h),(tx+tw/2+.12,x1-.15,.55,h)]; lo=[l for l in lo if l[1]-l[0]>.5]
    for l in lo:
        a,b,z,zz=l; t=l[2]==0; yy=.5 if t else .2
        if an: c_=R.choice(LICHT[an]); B.box(f'innen:{c_}:{1.0 if not t else .7}',a,b,1.5,1.52,z,zz); [B.box('holz:4a3018:q',a,b,1.35,1.5,z+q,z+q+.05) for q in(.5,1.0,1.5) if z+q<zz]; [B.box(R.choice(['farbe:a03a28:.9','farbe:cdb98a:.9','farbe:2f5a58:.9','farbe:57402c:.9']),a+.1+j*.24,a+.24+j*.24,1.38,1.48,z+q+.05,z+q+.05+R.uniform(.12,.34)) for q in(.5,1.0,1.5) for j in range(int((b-a-.2)/.24)) if R.random()<.7]; B.box('ziegelinnen',a,b,.3,1.5,z-.02,z+.02); B.licht((a+b)/2,.9,zz-.3,c_,38,.3)
        else: B.box('dunkel',a,b,1.2,1.25,z,zz)
        if not t:
            for i in range(int((b-a)/.42)): # Auslage
                q=a+.25+i*.42; hh=R.uniform(.2,.75); B.box(R.choice(['holz:7a5230:q','farbe:7d2f22:.9','farbe:c7b48a:.9','farbe:2f4a50:.9']),q-.13,q+.13,.5,.8,z,z+hh)
        if R.random()<.55 and not an: B.box('glas',a,b,yy,yy+.02,z,zz)
        t_=.08
        for p,q,r,s in((a,b,z,z+t_),(a,b,zz-t_,zz),(a,a+t_,z,zz),(b-t_,b,z,zz)): B.box(rahmen,p,q,yy-.12,yy+.04,r,s)
        if t: B.box(rahmen,a,b,yy-.1,yy,1.0,1.1); B.box(rahmen,a+.02,b-.02,yy-.06,yy,0,.9); B.box('farbe:c9a24a:.9',b-.2,b-.15,yy-.2,yy-.1,.95,1.35)
        else:
            n=max(1,int((b-a)/1.1)); [B.box(rahmen,a+(b-a)*i/n-.03,a+(b-a)*i/n+.03,yy-.1,yy+.02,z,zz) for i in range(1,n)]; B.box(rahmen,a,b,yy-.1,yy+.02,zz-.5,zz-.45)
            if R.random()<.5: # Bretter
                for i in range(R.randint(2,4)): zq=z+.25+i*.48; B.box('holz:8f6d47:q',a-.1,b+.1 if b-a<2.4 else a+2.3,-.06,0,zq,zq+.2,R.uniform(-.07,.07))
    B.box('stein:8d8578:1.2',x0,tx-tw/2,0,.3,0,.55); B.box('stein:8d8578:1.2',tx+tw/2,x1,0,.3,0,.55); B.box(rahmen,x0,x1,0,.3,h,z1); B.box('ziegelinnen',x0,x1,.3,1.5,-.02,0)
    for a,b in((x0,x0+.15),(x1-.15,x1),(tx-tw/2-.12,tx-tw/2),(tx+tw/2,tx+tw/2+.12)): B.box(rahmen,a,b,-.06,.3,0,z1)
    # Schild
    sz0,sz1=z1-.88,z1-.14; B.box(c,x0+.05,x1-.05,-.16,0,sz0,sz1); B.box(rahmen,x0,x1,-.2,0,sz1,sz1+.08); B.box(rahmen,x0,x1,-.2,0,sz0-.08,sz0)
    if name:
        sm={'neon':'neon:ff3a1c:3.2','blau':'neon:2f9cff:3.2','gruen':'neon:3cff6a:2.6','gold':'farbe:d8b25a:.72','weiss':'farbe:eadfc6:.7','gelb':'neon:ffab24:3'}[schild]
        B.text(sm,name,(x0+x1)/2,-.2,(sz0+sz1)/2,.52,sf,.035,breit=w*.86)
        if schild in('neon','blau','gruen','gelb'): B.licht((x0+x1)/2,-.9,(sz0+sz1)/2,{'neon':'ff5a36','blau':'58c8ff','gruen':'7dff9a','gelb':'ffc24a'}[schild],70,.5)
    if marki: markise(B,x0+.1,x1-.1,z1-1.45,marki[0],marki[1],zerrissen=R.random()<.6)
def haustuer(B,R,x,w=1.25,h=2.5,m='farbe:39423a:.6',stufen=2,st='stein:a89c88:1.4',licht=None):
    B.box(m,x-w/2,x+w/2,.18,.26,0,h); [B.box(m,x+d*w*.25-.2,x+d*w*.25+.2,.13,.18,zz,zz+hh) for d in(-1,1) for zz,hh in((.25,.7),(1.1,1.0))]
    for a,b in((x-w/2-.22,x-w/2),(x+w/2,x+w/2+.22)): B.box(st,a,b,-.12,.3,0,h+.1)
    B.box(st,x-w/2-.35,x+w/2+.35,-.25,.3,h+.1,h+.38)
    for i in range(stufen): B.box(st,x-w/2-.3,x+w/2+.3,-.25-.3*(stufen-i),.2,i*.16,(i+1)*.16)
    if licht: lampe(B,x+w/2+.45,2.1,licht,45)
def schornstein(B,x,y,z,h=1.4,m='brick:6a3a2c'):
    B.box(m,x-.35,x+.35,y,y+.6,z,z+h); B.box('stein:8a8074:1',x-.42,x+.42,y-.07,y+.67,z+h,z+h+.12); [B.zyl('stein:7a4430:5',x+d,y+.3,z+h+.1,z+h+.42,.1,.08) for d in(-.18,.18)]
def antenne(B,x,y,z,h=2):
    m='farbe:3a3c3c:.6'; B.rohr(m,(x,y,z),(x+.05,y,z+h),.022); [B.rohr(m,(x-.5+.06*i,y,z+h*(.6+.1*i)),(x+.55-.06*i,y,z+h*(.6+.1*i)),.012) for i in range(4)]
def wassertank(B,x,y,z):
    m='holz:5a4230'; s='farbe:2a2c2c:.55'
    for dx in(-.75,.75):
        for dy in(0,1.3): B.rohr(s,(x+dx,y+dy,z),(x+dx*.9,y+dy,z+1.6),.06)
    for d in(-1,1): B.rohr(s,(x-.75*d,y,z+.1),(x+.72*d,y,z+1.5),.025)
    B.box(s,x-1,x+1,y-.2,y+1.6,z+1.55,z+1.68); B.zyl(m,x,y+.65,z+1.68,z+3.5,1.0,.96,20); [B.zyl(s,x,y+.65,z+q,z+q+.05,1.02,n=20) for q in(1.9,2.5,3.1)]; B.zyl('well:4a4c4c:9',x,y+.65,z+3.5,z+4.25,1.12,.05,20)
def schaden_oben(R,x0,x1,z1,tiefe,seiten=None):
    pts=[]; n=14; 
    for i in range(n+1):
        u=i/n; v=R.uniform(.1,1)*tiefe*(.35+.65*abs(math.sin(u*3.1+R.uniform(-.4,.4)))) ; pts.append(v)
    def f(x,z):
        u=min(max((x-x0)/(x1-x0),0),.999)*n; i=int(u); q=pts[i]+(pts[i+1]-pts[i])*(u-i); return z>z1-q+.18*math.sin(x*23+z*17)
    return f
def haus(B,R,x0,w,st,eg=3.6,og=3.15,tiefe=7,wand='brick:7a3f2e',rahmen='farbe:cfc6b2:.6',sim='stein:b5a894:3',achsen=3,fw=1.05,fh=1.75,fst='kreuz',lichter=.3,lichtart='warm',fensterladen=None,dach='flach',ruine=0,eck=None,extra=(),erd=None,sturz=True,dachm='dach:7a3a28',gurt=True):
    """Ein ganzes Haus. st=Obergeschosse. Gibt Höhe zurück."""
    x1=x0+w; H=eg+og*st+.35; lo=[]; fe=[]
    for s in range(st):
        for i in range(achsen):
            x=x0+w*(i+.5)/achsen; z=eg+og*s+.85; lo.append((x-fw/2,x+fw/2,z,z+fh)); fe.append((x,z,s,i))
    erdlo=[(x0+.25,x1-.25,0,eg-.0)] if erd=='laden' else []
    tf=w*.5
    if erd=='tuer':
        tx=x0+w*(.5/achsen); erdlo=[(tx-.62,tx+.62,0,2.5)]
        for i in range(1,achsen): x=x0+w*(i+.5)/achsen; erdlo.append((x-fw/2,x+fw/2,1.1,1.1+fh)); fe.append((x,1.1,-1,i))
    sch=schaden_oben(R,x0,x1,H,ruine) if ruine else None
    B.wand(wand,x0,x1,0,eg,erdlo); B.wand(wand,x0,x1,eg,H,lo,schaden=sch)
    # Seiten, Rückwand, Decken
    hh=H-ruine*.6 if ruine else H
    B.box(wand,x0,x0+.3,.35,tiefe,0,hh); B.box(wand,x1-.3,x1,.35,tiefe,0,hh)
    if ruine:
        B.box('ziegelinnen',x0+.3,x1-.3,tiefe-.3,tiefe,eg,H-ruine*.25)
        for s in range(st+1):
            z=eg+og*s-.15
            if z<H-ruine*.9: B.box('beton:7d766c',x0+.3,x1-.3,.35,tiefe-.3,z,z+.22)
        for i in range(16): a=R.uniform(x0+.4,x1-.4); z=H-ruine*R.uniform(.5,1.05); B.rohr('farbe:5a2e18:.2',(a,.2,z-.4),(a+R.uniform(-.3,.3),.1,z+R.uniform(.3,.9)),.016,5)
    else: B.box('beton:5a554e',x0+.3,x1-.3,.35,tiefe,H-.5,H-.35)
    for x,z,s,i in fe:
        if sch and (sch(x,z+fh) or sch(x-fw/2,z+fh*.8) or sch(x+fw/2,z+fh*.8)): continue
        an=lichtart if R.random()<lichter else None; fenster(B,R,x,z,fw,fh,fst,an,rahmen,laden=fensterladen,bank=sim)
        if sturz: B.box(sim,x-fw/2-.14,x+fw/2+.14,-.07,.1,z+fh,z+fh+.24); B.box(sim,x-.1,x+.1,-.11,.1,z+fh-.03,z+fh+.3)
    if gurt: 
        B.box(sim,x0,x1,-.12,.1,eg-.02,eg+.2)
    if dach=='flach' and not ruine: gesims(B,sim,x0,x1,H-.1)
    if dach=='sattel': # Traufe vorn, Dachfläche sichtbar
        a=3.4; B.poly(dachm,[(x0-.25,-.45,H-.1),(x1+.25,-.45,H-.1),(x1+.25,tiefe*.5,H+a),(x0-.25,tiefe*.5,H+a)],[(0,1,2,3)]); B.poly(wand,[(x1,0,H-.1),(x1,tiefe,H-.1),(x1,tiefe*.5,H+a-.15)],[(0,1,2)]); B.box('farbe:4a4c48:.55',x0-.25,x1+.25,-.55,-.42,H-.16,H-.04)
    if erd=='tuer': haustuer(B,R,tx,licht='ffb45a' if R.random()<.6 else None); 
    for e in extra: e(B,R,x0,x1,H,eg,og)
    return H
def schutt(B,R,x0,x1,n=26,m=('brick:7a3f2e','beton:8a8278','putz:a09682')):
    for i in range(n):
        x=R.uniform(x0,x1); s=R.uniform(.08,.34)*(1 if R.random()<.8 else 1.5); y=R.uniform(-1.3,-.1); k=R.randint(5,7); pts=[(x+math.cos(6.283*j/k)*s*R.uniform(.7,1.1),max(0,s*.45+math.sin(6.283*j/k)*s*R.uniform(.5,.9))) for j in range(k)]; B.prism(R.choice(m),pts,y,y+s*1.2)
