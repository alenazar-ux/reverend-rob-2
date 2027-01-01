# Himmel, Skyline, Straßen und Teilchen: alles mit numpy gerechnet, waagerecht nahtlos
import numpy as np, sys, os, json
from PIL import Image, ImageFilter, ImageDraw
HR,ZIEL=sys.argv[1],sys.argv[2]; os.makedirs(ZIEL,exist_ok=True)
GY,HOR,U,VH=650,410,150,800
def hx(h): return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def nz(W,H,px,py,okt=5,seed=1,rau=.5,X=None,Y=None): # periodisches Rauschen in x: px Zellen auf die Breite
    r=np.random.default_rng(seed); x=(np.arange(W)/W)[None,:] if X is None else X; y=(np.arange(H)/H)[:,None] if Y is None else Y; o=np.zeros(np.broadcast(x,y).shape); a=1; s=0
    for k in range(okt):
        nx=int(px*2**k); ny=int(np.ceil(py*2**k))+2; g=r.random((ny,nx)); u=x*nx; v=y*py*2**k; i=np.floor(u).astype(int); j=np.floor(v).astype(int)%ny; fu=u-np.floor(u); fv=v-np.floor(v); fu=fu*fu*(3-2*fu); fv=fv*fv*(3-2*fv); i0=i%nx; i1=(i+1)%nx; j1=(j+1)%ny
        o+=a*((g[j,i0]*(1-fu)+g[j,i1]*fu)*(1-fv)+(g[j1,i0]*(1-fu)+g[j1,i1]*fu)*fv); s+=a; a*=rau
    return o/s
def st(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mi(a,b,t): t=np.asarray(t)[...,None]; return a*(1-t)+b*t
def sp(a,name,q=84): Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'{ZIEL}/{name}.webp',quality=q,method=6); print(name,a.shape,os.path.getsize(f'{ZIEL}/{name}.webp')//1024,'KB',flush=True)
# ---------- Himmel ----------
def himmel(name,stufen,wolke,licht,sonne=None,dicht=.5,sterne=0,mond=None,seed=3,stark=.9,kraft=1):
    W,H=1600,720; y=np.linspace(0,1,H); C=np.stack([np.interp(y,[s[0] for s in stufen],[hx(s[1])[k] for s in stufen]) for k in range(3)],1)[:,None,:]*np.ones((1,W,1)); X,Y=np.meshgrid(np.arange(W),np.arange(H))
    if sterne:
        r=np.random.default_rng(5); 
        for _ in range(sterne): a,b=r.integers(0,W),int(r.random()**1.4*H*.75); C[b,a]+=r.uniform(50,200)
    sx,sy=(sonne or mond or (W*.6,H*.5))[:2]; D=np.hypot(X-sx,(Y-sy)*1.1)
    if sonne: C+=hx(licht)*(np.exp(-D/170)*.95+np.exp(-D/480)*.5)[...,None]*kraft; C=mi(C,hx('fff6dc')+10,st(sonne[2]+2,sonne[2]-2,D))
    if mond:
        R=mond[2]; C+=hx(licht)*(np.exp(-np.maximum(D-R,0)/60)*.55+np.exp(-np.maximum(D-R,0)/260)*.28)[...,None]; n=nz(W,H,26,12,5,9); mo=hx('e8ebee')*(.80+.22*st(.3,.7,n))[...,None]; C=mi(C,mo,st(R+1,R-1,D))
    n=nz(W,H,5,4.2,7,seed,.54); n2=nz(W,H,5,4.2,7,seed,.54,Y=((np.arange(H)+9)/H)[:,None]); b=np.linspace(1,.55,H)[:,None]; w=st(dicht,dicht+.17,n*b**.25)
    hell=np.clip((n-n2)*9+.38,0,1); nah=np.exp(-D/420); wf=mi(hx(wolke)[None,None]*np.ones((H,W,1)),hx(licht)[None,None]*np.ones((H,W,1)),np.clip(hell*(.28+.95*nah)+nah*.16,0,1)); C=mi(C,wf,w*stark)
    sp(C,name,86)
# ---------- Ferne Skyline ----------
def skyline(name,farbe,dunst,fenster,art,seed=4,hoch=300):
    W,H=2048,420; im=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); d=ImageDraw.Draw(im); r=np.random.default_rng(seed); x=0; S=2; q=tuple(int(v) for v in hx(farbe))
    while x<W-10:
        w=int(r.uniform(46,120)); w=min(w,W-x); h=int(hoch*r.uniform(.35,1.0)); t=H-h; f=tuple(int(c*r.uniform(.86,1.1)) for c in q)+(255,)
        k=r.random(); R_=lambda a,b,c,e,fi=f: d.rectangle([a*S,b*S,c*S,e*S],fill=fi)
        if art=='alt':
            d.polygon([(x*S,(t+40)*S),((x+w/2)*S,(t-10 if k<.8 else t-90)*S),((x+w)*S,(t+40)*S),((x+w)*S,H*S),(x*S,H*S)],fill=f)
            if k<.25: R_(x+w*.7,t-4,x+w*.8,t+30)
        elif art=='hafen':
            if k<.3: 
                [d.line([(a*S,H*S),(a*S,(H-240)*S)],fill=f,width=9) for a in(x+10,x+w*.6)]; d.line([((x-60)*S,(H-240)*S),((x+w+80)*S,(H-240)*S)],fill=f,width=12); d.line([((x+20)*S,(H-300)*S),((x+w+80)*S,(H-240)*S)],fill=f,width=4); d.line([((x+20)*S,(H-300)*S),((x+20)*S,(H-240)*S)],fill=f,width=8)
            elif k<.55: d.ellipse([x*S,(H-130)*S,(x+w)*S,(H-90)*S],fill=f); R_(x,H-110,x+w,H)
            else: R_(x,H-h*.35,x+w,H)
        else:
            R_(x,t,x+w,H)
            if k<.3: R_(x+w*.2,t-24,x+w*.8,t); R_(x+w*.36,t-44,x+w*.64,t-24)
            elif k<.45: d.line([((x+w*.5)*S,t*S),((x+w*.5)*S,(t-60)*S)],fill=f,width=4)
            elif k<.65 and art=='kaputt': 
                P=[(x*S,t*S)]; a=x
                while a<x+w: P.append((a*S,(t+r.uniform(0,60))*S)); a+=r.uniform(6,20)
                d.rectangle([x*S,(t-2)*S,(x+w)*S,(t+62)*S],fill=(0,0,0,0)); d.polygon(P+[((x+w)*S,(t+30)*S),((x+w)*S,(t+64)*S),(x*S,(t+64)*S)],fill=f)
        if art!='hafen' or k>=.55:
            for a in range(x+7,x+w-9,11):
                for b in range(t+(52 if art=='alt' else 14)+ (50 if art=='kaputt' else 0),H-4,15):
                    if r.random()<fenster[1] and (art!='hafen' or b>H-h*.35+10): c=hx(fenster[0][int(r.integers(len(fenster[0])))])*r.uniform(.6,1); R_(a,b,a+5,b+7,tuple(int(v) for v in c)+(255,))
        x+=w+int(r.uniform(-4,10))
    a=np.array(im.resize((W,H),Image.LANCZOS)).astype(float); u=np.linspace(0,1,H)[:,None]; a[...,:3]=mi(a[...,:3],hx(dunst)[None,None],np.broadcast_to(.15+.75*u**1.5,(H,W))); sp(a,name,80)
# ---------- Mittlere Häuserreihe aus den gerenderten Häusern ----------
def mitte(name,namen,ppm,dunst,anteil,seed=2,H=430,luecke=(-6,26)):
    W=2048; im=Image.new('RGBA',(W,H),(0,0,0,0)); r=np.random.default_rng(seed); teile=[]; x=-20; i=0
    while x<W-60:
        n=namen[i%len(namen)]; i+=1; J=json.load(open(f'{HR}/{n}.json')); q=Image.open(f'{HR}/{n}.png').convert('RGBA'); s=ppm/J['ppm']*r.uniform(.92,1.12); q=q.resize((max(1,int(q.width*s)),max(1,int(q.height*s))),Image.LANCZOS); teile.append((x,q)); x+=q.width+int(r.uniform(*luecke))
    for x,q in teile:
        for o in(-W,0,W):
            if x+o<W and x+o+q.width>0: l=Image.new('RGBA',(W,H)); l.paste(q,(x+o,H-q.height)); im=Image.alpha_composite(im,l)
    a=np.array(im).astype(float); u=np.linspace(0,1,H)[:,None]; a[...,:3]=mi(a[...,:3],hx(dunst)[None,None],np.broadcast_to(anteil+(.85-anteil)*u**2.2,(H,W))); sp(a,name,80)
# ---------- Straße in Perspektive: jede Zeile hat ihre eigene Entfernung ----------
L=16; TW=2048; TH=440; Y0,Y1=500,812
def boden(name,art,farben,licht=(-.5,.6),nass=0,himmelf='8899bb',seed=11):
    ss=3; ys=Y0+(Y1-Y0)*(np.arange(TH*ss)+.5)/(TH*ss); s=(ys-HOR)/(GY-HOR); d=7/s; d0=7.0; N=TW
    # Höhe und Farbe als Funktion von (x in m, Tiefe in m)
    X=(np.arange(N)/N*L)[None,:]; Z=d[:,None]; zz=(Z-4)/16
    def n(px,py,o=5,sd=0,ra=.5): return nz(N,len(d),px*L/16,py,o,seed+sd,ra,X=X/L,Y=zz)
    fein=n(420,420,2,1,.6); mittel=n(46,46,5,2,.55); gross=n(7,8,4,3); riss=np.abs(n(9,11,5,4,.55)-.5); farbe=np.zeros((len(d),N,3)); h=fein*.35+mittel*.5; glanz=np.zeros((len(d),N))
    bord=10.6 # dahinter Gehweg
    gw=(Z>bord).astype(float)*np.ones((1,N))
    if art in('asphalt','brand'):
        farbe=mi(hx(farben[0])[None,None],hx(farben[1])[None,None],st(.3,.7,mittel*.6+gross*.4)); farbe=farbe*(.78+.5*fein)[...,None]; r=st(.007,.001,riss)*st(.45,.58,gross); farbe=mi(farbe,hx('0c0a0a'),r*.85*(1-gw)); h-=r*1.6
        flick=st(.62,.63,n(5,6,2,5)); farbe=mi(farbe,farbe*.72,flick*(1-gw)); strich=((np.abs(Z-8.25)<.075)&((X%4)<2.3)).astype(float)*st(.34,.5,mittel); farbe=mi(farbe,hx('b8ae92'),strich*.62*(1-gw)); rand=(np.abs(Z-5.0)<.06).astype(float)*st(.36,.52,mittel); farbe=mi(farbe,hx('b8ae92'),rand*.5)
        if art=='brand': gl=st(.016,.002,np.abs(n(14,14,5,8,.55)-.5))*st(.45,.62,gross); farbe=mi(farbe,hx('ff7a22')*1.1,gl*(1-gw))
    elif art=='pflaster':
        bw,bt=.25,.20; zl=Z/bt; zi=np.floor(zl); vx=X/bw+.5*(zi%2)+.15*np.sin(zi*12.9); fx=vx-np.floor(vx)-.5; fz=zl-zi-.5; id_=(np.floor(vx)%(L/bw)*7.13+zi*3.77); zu=np.sin(id_*91.7)*43758.5; zu=zu-np.floor(zu); k=1-np.clip(np.maximum(np.abs(fx),np.abs(fz))*2,0,1)**5; k*=1-.35*(fx**2+fz**2)*4; h=k*2.4+mittel*.5+fein*.2; farbe=mi(hx(farben[0])[None,None],hx(farben[1])[None,None],zu*.7+mittel*.3); farbe=farbe*(.24+.80*st(.02,.4,k))[...,None]*(.85+.3*fein)[...,None]; farbe=mi(farbe,hx('2c3a20'),st(.5,.62,gross)*st(.35,.1,k)*.7); glanz=st(.3,.8,k)
    elif art=='kai':
        pl=2.0; fx=np.abs((X/pl)%1-.5); fz=np.abs((Z/pl)%1-.5); fu=np.maximum(st(.488,.497,fx),st(.475,.495,fz)); farbe=mi(hx(farben[0])[None,None],hx(farben[1])[None,None],st(.3,.7,mittel*.5+gross*.5))*(.82+.4*fein)[...,None]; farbe=mi(farbe,hx('14160f'),fu*.8); h-=fu*1.5
        for g in(8.0,9.2): sch=(np.abs(Z-g)<.05).astype(float); farbe=mi(farbe,hx('6a6258'),sch*.9); farbe=mi(farbe,hx('0c0d0a'),((np.abs(Z-g-.1)<.05)).astype(float)*.9)
        gelb=((Z>4.6)&(Z<4.9)&(((X+Z*1.5)%.8)<.4)).astype(float)*st(.36,.5,mittel); farbe=mi(farbe,hx('b8902a'),gelb*.7); gw=gw*0
    elif art=='bahnsteig':
        pl=.5; fx=np.abs((X/pl)%1-.5); fz=np.abs((Z/pl)%1-.5); fu=np.maximum(st(.47,.49,fx),st(.44,.48,fz)); zu=np.sin((np.floor(X/pl)*7.1+np.floor(Z/pl)*3.3)*91.7)*43758.5; zu-=np.floor(zu); farbe=mi(hx(farben[0])[None,None],hx(farben[1])[None,None],st(.25,.75,mittel*.55+gross*.25+zu*.2))*(.86+.3*fein)[...,None]; farbe=mi(farbe,hx('0e100c'),fu*.75); h-=fu; ge=((Z>5.0)&(Z<5.45)).astype(float)*st(.3,.45,mittel); farbe=mi(farbe,hx('c0a030'),ge*.75); gw=gw*0; glanz=(1-fu)*.6
    if gw.any():
        pl=1.2; fx=np.abs((X/pl)%1-.5); fz=np.abs(((Z-bord)/pl)%1-.5); fu=np.maximum(st(.48,.495,fx),st(.455,.49,fz)); g=mi(hx(farben[2])[None,None],hx(farben[2])[None,None]*.66,st(.3,.7,mittel*.6+gross*.4))*(.85+.3*fein)[...,None]; g=mi(g,hx('15110f'),fu*.75); farbe=mi(farbe,g,gw); k=((Z>bord-.28)&(Z<bord)).astype(float)*np.ones((1,N)); farbe=mi(farbe,hx(farben[2])*1.12*(.8+.4*mittel)[...,None],k); farbe=mi(farbe,hx('0a0808'),((Z>bord-.42)&(Z<bord-.28)).astype(float)*np.ones((1,N))*.7)
    # Relief: Gefälle entlang x und Tiefe
    gx=np.roll(h,-2,1)-np.roll(h,2,1); gz=np.gradient(h,axis=0); farbe=farbe*np.clip(1+gx*licht[0]*.9+gz*licht[1]*1.2,.45,1.7)[...,None]
    # Abfall: Steine, Papier, Blut
    r=np.random.default_rng(seed+9)
    for _ in range(150):
        x0,zq=r.uniform(0,L),r.uniform(4.4,16); g=r.uniform(.02,.09); dx=np.abs((X-x0+L/2)%L-L/2); m=st(1,.75,np.hypot(dx/g,(Z-zq)/(g*1.5))); c=hx(['6a6058','8a7a68','3a342e','b8b09a'][r.integers(4)])*r.uniform(.5,1); sh=st(1,.3,np.hypot((dx)/g/1.3,(Z-zq+g)/(g*1.9))); farbe=mi(farbe,farbe*.45,sh*.8); farbe=mi(farbe,c,m)
    for _ in range(6):
        x0,zq=r.uniform(0,L),r.uniform(5,10); g=r.uniform(.25,.6); dx=np.abs((X-x0+L/2)%L-L/2); m=st(1,.45,np.hypot(dx/g,(Z-zq)/g)+(mittel-.5)*3.2+(fein-.5)*.7); farbe=mi(farbe,hx('2a0806')*(.7+.6*fein)[...,None],m*.62)
    if nass:
        pf=st(.50,.56,n(5,5,4,21)*.75+gross*.25)*(1-gw*.6); farbe=mi(farbe*(1-.28*nass),farbe*.45+hx(himmelf)*.42,pf*nass*.8)
    farbe*=np.clip(1.12-.10*(16/Z-1),.6,1.1)[...,None]; C=farbe.reshape(TH,ss,N,3).mean(1); sp(C,name,84)
# ---------- Kleine Texturen ----------
def erde():
    n=nz(512,256,8,5,6,31,.56); v=nz(512,256,16,10,4,32); c=mi(hx('3c2a20')[None,None],hx('7a5c44')[None,None],st(.3,.7,n)); st_=st(.62,.66,v); c=mi(c,hx('8d8070'),st_*.8); gx=np.roll(n,-1,1)-np.roll(n,1,1); gy=np.gradient(n,axis=0); c=c*np.clip(1+gx*6-gy*9,.4,1.8)[...,None]; y=np.arange(256)[:,None]; c=mi(c,hx('4c4a4a')*(.7+.6*v)[...,None],(y<26)*np.ones((1,512))); c=mi(c,hx('0d0a08'),((y>25)&(y<29))*np.ones((1,512))*.8); sp(c,'erde',80)
def dachflaeche():
    n=nz(1024,128,60,8,4,41,.6); g=nz(1024,128,8,2,4,42); f=nz(1024,128,500,64,1,43); c=mi(hx('4a4450')[None,None],hx('2c2834')[None,None],st(.3,.7,g*.5+n*.5))*(.7+.6*f)[...,None]; x=np.arange(1024)[None,:]; c=mi(c,hx('16131c'),((x%256)<3)*np.ones((128,1))*.7); y=np.linspace(0,1,128)[:,None]; c=mi(c,hx('8a8298'),(y>.93)*np.ones((1,1024))*.75); c=c*(.62+.5*y)[...,None]; sp(c,'dachflaeche',82)
def teilchen(): # 4x4 Felder zu 128: weicher Punkt, harter Punkt, Rauch x3, Blut x4, Funke, Flamme x4, Ring, Strahl
    A=np.zeros((512,512,4)); Y,X=np.mgrid[-1:1:128j,-1:1:128j]; D=np.hypot(X,Y); r=np.random.default_rng(3)
    def put(i,a,c=None): y,x=divmod(i,4); A[y*128:y*128+128,x*128:x*128+128,:3]=255 if c is None else c; A[y*128:y*128+128,x*128:x*128+128,3]=np.clip(a,0,1)*255
    put(0,np.clip(1-D,0,1)**2.2); put(1,st(.9,.82,D))
    for k in range(3): n=nz(128,128,4,4,5,50+k,.58); put(2+k,st(.95,.15,D+(n-.5)*1.1)*(.45+.75*st(.3,.7,n)))
    for k in range(4):
        a=np.zeros((128,128))
        for j in range(22): q=r.uniform(0,6.28); e=r.uniform(0,.3) if j<7 else r.uniform(.3,.82); s=r.uniform(.16,.34) if j<7 else r.uniform(.03,.11); a=np.maximum(a,st(1,.8,np.hypot(X-np.cos(q)*e,Y-np.sin(q)*e)/s))
        put(5+k,a,(np.array([255,255,255])*(.75+.25*nz(128,128,6,6,3,70+k)[...,None])))
    put(9,np.clip(1-np.abs(Y)*9,0,1)*np.clip(1-np.abs(X)**2.2,0,1))
    for k in range(4):
        n=nz(128,128,4,3.4,4,80+k,.5); w=.62*(1-((Y+1)/2-.72).clip(-1,1)**2*1.5)*np.clip((Y+1.02)*1.1,0,1)**.7; a=st(1,.5,np.abs(X+(n-.5)*.7*(1-Y)*.6)/np.maximum(w,.01)+(n-.5)*1.1)*st(1,.78,Y); ht=a*(.35+.65*st(-.9,.7,Y)); c=np.stack([255*np.ones_like(a),60+195*ht**1.3,20+190*ht**3.4],-1); put(10+k,a,c)
    put(14,st(.14,.0,np.abs(D-.82))); put(15,np.clip(1-np.abs(X)/(.12+.8*(Y+1)/2),0,1)*np.clip(1-(Y+1)/2,0,1)**.8)
    Image.fromarray(A.astype('uint8')).save(f'{ZIEL}/teilchen.webp',lossless=True,quality=80,method=6)
if __name__=='__main__':
    w=sys.argv[3:] or ['himmel','sky','boden','klein','mitte']
    if 'himmel' in w:
        himmel('h1',[(0,'3a3054'),(.3,'7a4a62'),(.58,'d0705a'),(.8,'f2a45c'),(1,'ffd694')],'51384f','ffb26a',(1060,470,46),.47)
        himmel('h2',[(0,'0a1026'),(.45,'1a2a4c'),(.8,'33507a'),(1,'4a6a8c')],'141c34','9ab4e0',None,.46,420,(1080,190,64),8)
        himmel('h3',[(0,'6c7c78'),(.5,'93a59a'),(.8,'c3c8ac'),(1,'dcd9b4')],'74857f','eef0cc',(520,330,34),.42,seed=12,stark=.75,kraft=.42)
        himmel('h4',[(0,'0d0a24'),(.45,'2a1a4c'),(.75,'5c2a68'),(1,'a8447a')],'1c1236','e06ab0',None,.48,500,(420,170,48),21)
        himmel('h6',[(0,'1c1018'),(.35,'4a1c1c'),(.65,'9a3418'),(.85,'e0702a'),(1,'ffb054')],'221418','ff8a3c',(820,560,2),.38,seed=33)
    if 'sky' in w:
        skyline('f1','8a5560','eaa070',(['ffd08a','3a2430','3a2430'],.34),'kaputt',91); skyline('f2','1c2a4a','3c587e',(['ffc46a','ffb04a'],.10),'alt',17,210); skyline('f3','6f807c','b9c0a8',(['e8e0a8'],.05),'hafen',23); skyline('f4','241a44','74407e',(['ffd08a','8ac8ff','ff8ac0','ffb060'],.30),'stadt',37,380); skyline('f6','3a1a1c','c4582a',(['ff9a3c','ff6a1c','1a0c0c'],.34),'kaputt',58)
    if 'boden' in w:
        boden('b1','asphalt',('5c5358','453e44','8d7a72')); boden('b2','pflaster',('5a6478','39415a','566078'),(.5,.6),.85,'7a9ad0'); boden('b3','kai',('7d8478','5a6258','7d8478'),(-.4,.6),.6,'b8c8b8'); boden('b5','bahnsteig',('6c7060','4a4e42','6c7060'),(.2,.6),.35,'98a888'); boden('b6','brand',('473c3c','2e2626','6a5650'),(-.5,.6))
    if 'klein' in w: erde(); dachflaeche(); teilchen()
    if 'mitte' in w:
        mitte('m1',['a_pfand','a_ruine','a_hotel','a_ziegelruine','a_diner','a_kino'],30,'d98a68',.42); mitte('m2',['b_schmal','b_rathaus','b_baecker','b_tor','b_apotheke','b_ochsen'],27,'33507a',.40,5); mitte('m3',['c_tanks','c_stapel1','c_kran','c_lager','c_stapel2'],27,'a9b6a4',.48,7,H=520); mitte('m4',['d_backstein','d_turm2','d_turm1','d_hotel'],27,'4a2a66',.30,9,H=760); mitte('m6',['f_brand1','f_bank','f_brand2','f_statue'],30,'a8452a',.38,11,H=470)
