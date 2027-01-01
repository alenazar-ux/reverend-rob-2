import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from rendern import *; from haus import *
import bpy
leer(); B=Bau(k=.03,D=0)
def gold(n,c1,c2):
    N_=N(n); no=N_.noise(N_.P,2.6,7,.62); c=N_.mix(N_.ramp(no,.35,.68),rgb(c1),rgb(c2)); N_.l(c,N_.b.inputs['Base Color']); N_.b.inputs['Metallic'].default_value=.85; N_.b.inputs['Roughness'].default_value=.38; N_.bump(no,.5,.03); MC[n]=N_.m; return n
g=gold('gold','ffc24a','b0641a'); r=gold('rot','e0301a','7a0c06'); k=gold('dunkel2','2a0f0a','120604')
def t(s,x,z,h,m,dick,f='metal-mania-latin-400-normal.ttf',bev=.03,breit=None):
    for mm,y,off in((k,.25,.085),(m,0,0)):
        o=B.text(mm,s,x,y,z,h,f,dick,breit=breit); o.data.offset=off; o.data.bevel_depth=bev if m==mm else .05; o.data.bevel_resolution=2
t('REVEREND',-1.0,2.6,1.5,g,.16,breit=6.9); t('ROB',-2.1,.92,1.9,g,.18,breit=4.1); t('2',1.35,1.05,2.3,r,.24,bev=.05); t('HIT AND RUN',-.95,-.52,.82,r,.10,'staatliches-latin-400-normal.ttf',.02)
B.fertig(); B.licht(-3,-5,5,'ffe0b0',900,1); B.licht(3,-4,-1,'ff6a3c',420,1); render(sys.argv[1],-5.1,3.2,-1.35,3.95,165,'neutral',48)
