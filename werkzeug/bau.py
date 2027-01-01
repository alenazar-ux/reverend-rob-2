# Baukasten für die Häuser von Reverend Rob 2: erzeugt Fassaden in Blender (bpy) und rendert sie mit Cycles.
import bpy, math, random, os, sys
FONTS='/usr/share/fonts'
def font(n):
    for r,_,f in os.walk(FONTS):
        if n in f: return bpy.data.fonts.load(os.path.join(r,n),check_existing=True)
    for r,_,f in os.walk(os.path.expanduser('~/.fonts')):
        if n in f: return bpy.data.fonts.load(os.path.join(r,n),check_existing=True)
    return None
def rgb(h,k=1):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)*k) for c in v)+(1,)
# ---------- Materialien ----------
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
        s.out=s.t.nodes.new('ShaderNodeOutputMaterial'); s.b=s.t.nodes.new('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.out.inputs[0])
        g=s.t.nodes.new('ShaderNodeNewGeometry'); p=s.t.nodes.new('ShaderNodeSeparateXYZ'); s.l(g.outputs['Position'],p.inputs[0]); s.P=g.outputs['Position'];s.x,s.y,s.z=p.outputs
    def l(s,a,b): s.t.links.new(a,b)
    def val(s,i,v):
        if hasattr(v,'is_output') or hasattr(v,'links'): s.l(v,i)
        else: i.default_value=v
    def math(s,op,a,b=0,c=0):
        n=s.t.nodes.new('ShaderNodeMath'); n.operation=op; n.use_clamp=op=='CLAMP'
        if op=='CLAMP': n.operation='ADD'
        s.val(n.inputs[0],a); s.val(n.inputs[1],b); s.val(n.inputs[2],c); return n.outputs[0]
    def vec(s,x,y,z):
        n=s.t.nodes.new('ShaderNodeCombineXYZ'); s.val(n.inputs[0],x); s.val(n.inputs[1],y); s.val(n.inputs[2],z); return n.outputs[0]
    def noise(s,v,scale,det=4,rough=.55):
        n=s.t.nodes.new('ShaderNodeTexNoise'); s.l(v,n.inputs['Vector']); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; return n.outputs[0]
    def ramp(s,f,a,b): # glatte Stufe a..b -> 0..1
        n=s.t.nodes.new('ShaderNodeMapRange'); n.clamp=True; s.l(f,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b; return n.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s.t.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; s.val(n.inputs[0],f); s.val(n.inputs[6],a); s.val(n.inputs[7],b); return n.outputs[2]
    def bump(s,h,str_=.5,dist=.02):
        n=s.t.nodes.new('ShaderNodeBump'); n.inputs['Strength'].default_value=str_; n.inputs['Distance'].default_value=dist; s.l(h,n.inputs['Height']); s.l(n.outputs[0],s.b.inputs['Normal'])
    def brick(s,c1,c2,mort,bw=.24,bh=.08,mo=.012):
        v=s.vec(s.math('ADD',s.x,s.y),s.z,0)
        n=s.t.nodes.new('ShaderNodeTexBrick'); s.l(v,n.inputs['Vector']); n.inputs['Scale'].default_value=1
        n.inputs['Color1'].default_value=c1; n.inputs['Color2'].default_value=c2; n.inputs['Mortar'].default_value=mort
        n.inputs['Mortar Size'].default_value=mo; n.inputs['Mortar Smooth'].default_value=.3; n.inputs['Brick Width'].default_value=bw; n.inputs['Row Height'].default_value=bh; n.inputs['Bias'].default_value=-.1
        return n.outputs[0],n.outputs[1]
    def dreck(s,c,str_=.75):
        st=s.noise(s.vec(s.math('MULTIPLY',s.x,2.2),s.y,s.math('MULTIPLY',s.z,.16)),1.6,6,.62)
        fl=s.noise(s.P,.45,5,.6)
        c=s.mix(s.math('MULTIPLY',s.ramp(st,.47,.75),str_),c,s.mix(1,c,(.20,.17,.15,1),'MULTIPLY'))
        c=s.mix(s.math('MULTIPLY',s.ramp(fl,.5,.72),str_*.7),c,s.mix(1,c,(.34,.29,.25,1),'MULTIPLY'))
        bod=s.math('MULTIPLY',s.ramp(s.math('ADD',s.z,s.math('MULTIPLY',fl,2.2)),2.9,.9),.8)
        return s.mix(bod,c,s.mix(1,c,(.17,.13,.11,1),'MULTIPLY'))
MC={}
def mat(k):
    if k in MC: return MC[k]
    a=k.split(':'); t=a[0]; n=N(k); b=n.b; b.inputs['Roughness'].default_value=.85
    if t=='brick':
        c=rgb(a[1]); c2=rgb(a[1],.55); col,f=n.brick(c,c2,rgb('8d8277',.55)); no=n.noise(n.P,9,4)
        col=n.mix(n.ramp(n.noise(n.P,3.1,3),.35,.7),col,n.mix(1,col,(.62,.58,.56,1),'MULTIPLY'))
        n.l(n.dreck(col),b.inputs['Base Color']); n.bump(n.math('ADD',n.math('MULTIPLY',f,-1),n.math('MULTIPLY',no,.5)),.9,.02)
    elif t=='putz':
        base=n.mix(n.ramp(n.noise(n.P,.8,6),.35,.7),rgb(a[1]),rgb(a[1],.68)); col,f=n.brick(rgb('7a4432'),rgb('5a3024'),rgb('8d8277',.5))
        ab=n.noise(n.vec(n.x,n.y,n.math('MULTIPLY',n.z,1.3)),.55,7,.62); th=float(a[2]) if len(a)>2 else .64
        m=n.ramp(ab,th,th+.012); rand=n.math('MULTIPLY',n.ramp(ab,th-.03,th),n.math('SUBTRACT',1,m))
        vo=n.t.nodes.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=.55
        w=n.t.nodes.new('ShaderNodeVectorMath'); w.operation='ADD'; no=n.t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7; n.l(n.P,no.inputs['Vector']); n.l(n.P,w.inputs[0]); n.l(no.outputs[1],w.inputs[1]); n.l(w.outputs[0],vo.inputs['Vector'])
        riss=n.math('MULTIPLY',n.ramp(vo.outputs['Distance'],.014,.003),n.ramp(n.noise(n.P,.35,2),.48,.56))
        c=n.mix(rand,base,rgb('cfc3ae')); c=n.mix(m,c,col); c=n.mix(riss,c,(.03,.025,.02,1))
        n.l(n.dreck(c),b.inputs['Base Color'])
        h=n.math('ADD',n.math('MULTIPLY',m,-1.6),n.math('ADD',n.math('MULTIPLY',riss,-1),n.math('MULTIPLY',n.noise(n.P,26,3),.16))); h=n.math('SUBTRACT',h,n.math('MULTIPLY',n.math('MULTIPLY',f,m),.6)); n.bump(h,.8,.025)
    elif t in('stein','beton'):
        no=n.noise(n.P,1.4,8,.65); c=n.mix(n.ramp(no,.3,.72),rgb(a[1]),rgb(a[1],.55)); h=n.noise(n.P,14,5)
        if t=='stein':
            bw=float(a[2]) if len(a)>2 else 1.0; col,f=n.brick((1,1,1,1),(.72,.70,.68,1),(.28,.25,.23,1),bw,bw*.42,.018); c=n.mix(1,c,col,'MULTIPLY'); h=n.math('SUBTRACT',n.math('MULTIPLY',h,.5),f)
        n.l(n.dreck(c,.85),b.inputs['Base Color']); n.bump(h,.55,.025)
    elif t=='farbe': # lackiert, mit Rost
        no=n.noise(n.P,2.6,8,.68); th=float(a[2]) if len(a)>2 else .6; m=n.ramp(no,th,th+.03)
        c=n.mix(m,n.mix(n.ramp(n.noise(n.P,7,3),.4,.7),rgb(a[1]),rgb(a[1],.72)),n.mix(n.noise(n.P,18,4),rgb('3a1d10'),rgb('9a4a1c')))
        n.l(c,b.inputs['Base Color']); b.inputs['Metallic'].default_value=.25; n.l(n.mix(m,(.42,)*3+(1,),(.95,)*3+(1,)),b.inputs['Roughness']); n.bump(n.math('ADD',m,n.math('MULTIPLY',no,.3)),.3,.01)
    elif t=='holz':
        w=n.noise(n.vec(n.math('MULTIPLY',n.x,1.4 if len(a)>2 else 14),n.math('MULTIPLY',n.y,6),n.math('MULTIPLY',n.z,14 if len(a)>2 else 1.2)),1.6,6,.6)
        c=n.mix(n.ramp(w,.32,.7),rgb(a[1],1.15),rgb(a[1],.38)); n.l(c,b.inputs['Base Color']); n.bump(w,.6,.02)
    elif t=='dach':
        col,f=n.brick(rgb(a[1]),rgb(a[1],.55),(.01,.01,.01,1),.26,.19,.022); n.l(n.dreck(col,.9),b.inputs['Base Color']); n.bump(n.math('ADD',n.math('MULTIPLY',f,-1),n.noise(n.P,6,3)),1,.04)
    elif t=='well': # Wellblech
        w=n.math('SINE',n.math('MULTIPLY',n.math('ADD',n.x,n.y),float(a[2]) if len(a)>2 else 32)); no=n.noise(n.vec(n.math('MULTIPLY',n.x,1.6),n.y,n.math('MULTIPLY',n.z,.35)),1.5,8,.66)
        m=n.ramp(no,.56,.64); c=n.mix(m,rgb(a[1]),n.mix(n.noise(n.P,14,4),rgb('3a1d10'),rgb('94481e'))); n.l(n.dreck(c,.6),b.inputs['Base Color']); b.inputs['Metallic'].default_value=.3; b.inputs['Roughness'].default_value=.62; n.bump(w,1,.035)
    elif t=='glas':
        n.l(n.mix(n.ramp(n.noise(n.P,1.1,5),.4,.7),(.010,.014,.020,1),(.05,.05,.045,1)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.12; b.inputs['Specular IOR Level'].default_value=.9
        n.bump(n.noise(n.P,1.2,2),.18,.05)
    elif t=='innen': # beleuchtetes Zimmer hinter dem Fenster
        z=n.math('FRACT',n.math('DIVIDE',n.z,3.2)); g=n.ramp(z,.25,.95); fl=n.noise(n.P,2.3,4)
        c=n.mix(g,rgb(a[1],.35),rgb(a[1])); c=n.mix(n.ramp(fl,.42,.72),c,n.mix(1,c,(.35,.28,.24,1),'MULTIPLY')); b.inputs['Base Color'].default_value=(0,0,0,1); n.l(c,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=float(a[2])
    elif t=='neon':
        b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=rgb(a[1]); b.inputs['Emission Strength'].default_value=float(a[2])
    elif t=='dunkel':
        b.inputs['Base Color'].default_value=(.006,.006,.008,1); b.inputs['Roughness'].default_value=1
    elif t=='ziegelinnen':
        n.l(n.dreck(n.mix(n.ramp(n.noise(n.P,1.2,5),.4,.6),rgb('6d6250',.5),rgb('3c3328',.5))),b.inputs['Base Color'])
    elif t=='kachel':
        s=float(a[2]) if len(a)>2 else .15; col,f=n.brick(rgb(a[1]),rgb(a[1],.86),rgb('3a332c'),s*2,s,.01); n.l(n.dreck(col,.95),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.28; n.bump(n.math('MULTIPLY',f,-1),.6,.012)
    elif t=='stoff':
        st=n.math('GREATER_THAN',n.math('SINE',n.math('MULTIPLY',n.x,float(a[3]) if len(a)>3 else 14)),0); c=n.mix(st,rgb(a[1]),rgb(a[2])); n.l(n.dreck(c,.9),b.inputs['Base Color'])
    elif t=='ruß':
        n.l(n.mix(n.noise(n.P,3,6),rgb('1a1512'),rgb('3a322c')),b.inputs['Base Color'])
    elif t=='laub':
        n.l(n.mix(n.noise(n.P,5,4),rgb('1d2a12'),rgb('4b5a22')),b.inputs['Base Color'])
    elif t=='glut':
        f=n.noise(n.P,2.2,7,.7); m=n.ramp(f,.50,.60); n.l(n.mix(m,rgb('120d0a'),rgb('200a04')),b.inputs['Base Color']); n.l(n.mix(m,(0,0,0,1),rgb('ff5a12')),b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=float(a[1]) if len(a)>1 else 3
    MC[k]=n.m; return n.m
# ---------- Geometrie ----------
class Bau:
    def __init__(s,k=.24,D=17.5,eye=1.5): s.g={}; s.k=k; s.D=D; s.eye=eye; s.ob=[]
    def tr(s,x,y,z):
        p=s.D/(s.D+y) if s.D else 1; return (x+s.k*y, y, s.eye+(z-s.eye)*p)
    def poly(s,m,vs,fs):
        V,F=s.g.setdefault(m,([],[])); o=len(V); V.extend(s.tr(*v) for v in vs); F.extend(tuple(i+o for i in f) for f in fs)
    def box(s,m,x0,x1,y0,y1,z0,z1,rot=0):
        if rot:
            cx,cz=(x0+x1)/2,(z0+z1)/2; c,q=math.cos(rot),math.sin(rot); R=lambda x,z:(cx+(x-cx)*c-(z-cz)*q,cz+(x-cx)*q+(z-cz)*c)
        else: R=lambda x,z:(x,z)
        vs=[]
        for y in(y0,y1):
            for x,z in((x0,z0),(x1,z0),(x1,z1),(x0,z1)): a=R(x,z); vs.append((a[0],y,a[1]))
        s.poly(m,vs,[(0,1,2,3),(7,6,5,4),(1,5,6,2),(4,0,3,7),(3,2,6,7),(4,5,1,0)])
    def prism(s,m,pts,y0,y1): # Profil in x,z
        n=len(pts); s.poly(m,[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[((i+1)%n,i,i+n,(i+1)%n+n) for i in range(n)])
    def zyl(s,m,x,y,z0,z1,r,r2=None,n=14):
        r2=r if r2 is None else r2; vs=[]
        for z,q in((z0,r),(z1,r2)): vs+=[(x+math.cos(6.2832*i/n)*q,y+math.sin(6.2832*i/n)*q,z) for i in range(n)]
        s.poly(m,vs,[((i+1)%n,i,i+n,(i+1)%n+n)[::-1] for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))])
    def rohr(s,m,a,b,r,n=8): # Stab zwischen zwei Punkten
        from mathutils import Vector
        A,B=Vector(a),Vector(b); d=(B-A).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); vs=[]
        for P in(A,B): vs+=[tuple(P+(u*math.cos(6.2832*i/n)+w*math.sin(6.2832*i/n))*r) for i in range(n)]
        s.poly(m,vs,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))])
    def rad(s,m,x,y0,y1,z,r,n=28,r2=0): # Scheibe/Ring mit Achse y
        pts=[(x+math.cos(6.2832*i/n)*r,z+math.sin(6.2832*i/n)*r) for i in range(n)]
        if not r2: return s.prism(m,pts,y0,y1)
        q=[(x+math.cos(6.2832*i/n)*r2,z+math.sin(6.2832*i/n)*r2) for i in range(n)]; vs=[(a,y0,b) for a,b in pts+q]+[(a,y1,b) for a,b in pts+q]; f=[]
        for i in range(n):
            j=(i+1)%n; f+=[(i,j,n+j,n+i),(j,i,2*n+i,2*n+j),(n+i,n+j,3*n+j,3*n+i)]
        s.poly(m,vs,f)
    def text(s,m,t,x,y,z,h,f='Anton-Regular.ttf',dick=.05,mitte=True,hoch=False,breit=None):
        c=bpy.data.curves.new('t','FONT'); c.body='\n'.join(t) if hoch else t; fo=font(f); c.font=fo or c.font; c.size=h*1.25; c.extrude=dick; c.align_x='CENTER' if mitte else 'LEFT'; c.align_y='CENTER'
        if hoch: c.space_line=.78
        o=bpy.data.objects.new('t',c); o.location=s.tr(x,y,z); o.rotation_euler=(math.pi/2,0,0); o.data.materials.append(mat(m)); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
        if breit and o.dimensions.x>breit: o.scale=(breit/o.dimensions.x,1,1)
        s.ob.append(o); return o
    def licht(s,x,y,z,c,p,r=.15,spot=None):
        l=bpy.data.lights.new('l','SPOT' if spot else 'POINT'); l.energy=p; l.color=rgb(c)[:3]; l.shadow_soft_size=r
        if spot: l.spot_size=spot; l.spot_blend=.8
        o=bpy.data.objects.new('l',l); o.location=s.tr(x,y,z); bpy.context.collection.objects.link(o); return o
    def fertig(s):
        for m,(V,F) in s.g.items():
            me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('m',me); me.materials.append(mat(m)); bpy.context.collection.objects.link(o); s.ob.append(o)
        s.g={}
    # ---------- Bauteile ----------
    def wand(s,m,x0,x1,z0,z1,loecher,y0=0,y1=.35,schaden=None,zelle=.28):
        xs=sorted({x0,x1,*[min(max(a,x0),x1) for l in loecher for a in l[:2]]}); zs=sorted({z0,z1,*[min(max(a,z0),z1) for l in loecher for a in l[2:4]]})
        for a,b in zip(xs,xs[1:]):
            for c,d in zip(zs,zs[1:]):
                mx,mz=(a+b)/2,(c+d)/2
                if b-a<1e-4 or d-c<1e-4 or any(l[0]<mx<l[1] and l[2]<mz<l[3] for l in loecher): continue
                if not schaden: s.box(m,a,b,y0,y1,c,d); continue
                nx=max(1,round((b-a)/zelle)); nz=max(1,round((d-c)/zelle*1.6)); 
                for i in range(nx):
                    st=None
                    for j in range(nz+1):
                        cx=a+(b-a)*(i+.5)/nx; cz=c+(d-c)*(j+.5)/nz; weg=j==nz or schaden(cx,cz)
                        if not weg and st is None: st=j
                        if weg and st is not None: s.box(m,a+(b-a)*i/nx,a+(b-a)*(i+1)/nx,y0,y1,c+(d-c)*st/nz,c+(d-c)*j/nz); st=None
