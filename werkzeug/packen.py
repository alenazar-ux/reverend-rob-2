# Figuren-Atlanten: Rob und jede Zombie-Art einzeln, aus den (nur gelesenen) Bildern des alten Spiels
import json,sys,os
from PIL import Image
Q='/home/claude/alenazar-ux/reverend-rob/bilder'; Z=sys.argv[1]; os.makedirs(Z,exist_ok=True)
d=json.load(open(f'{Q}/atlas.json')); lo=d.pop('lo'); im={i:Image.open(f'{Q}/a{i}.webp').convert('RGBA') for i in range(5)}
G={}
for k in d: G.setdefault(k[1:].split('_')[0] if k[0]=='z' else 'rob',[]).append(k)
A={'lo':lo}
for g,ks in G.items():
    s=1.0 if g=='rob' else .80; T=[]
    for k in ks:
        a,x,y,w,h,ox,oy=d[k]; c=im[a].crop((x,y,x+w,y+h)); c=c.resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS) if s!=1 else c; T.append((k,c,ox,oy,w,h))
    T.sort(key=lambda t:-t[1].height); best=None
    for W in (1024,1280,1536,1792,2048,2560):
        x=y=zh=0; P={}
        for t in T:
            c=t[1]
            if x+c.width+3>W: x=0;y+=zh+3;zh=0
            P[t[0]]=(x,y); x+=c.width+3; zh=max(zh,c.height)
        H=y+zh
        if H<=2560 and (best is None or W*H<best[0]): best=(W*H,W,H,P)
    _,W,H,P=best; S=Image.new('RGBA',(W,H),(0,0,0,0)); A[g]={'b':[W,H],'f':{}}
    for k,c,ox,oy,w,h in T: x,y=P[k]; S.paste(c,(x,y)); A[g]['f'][k.split('_')[-1] if g!='rob' else k]=[x,y,c.width,c.height,round(ox,1),round(oy,1),w,h]
    S.save(f'{Z}/z_{g}.webp',quality=88,method=6); print(g,W,H,os.path.getsize(f'{Z}/z_{g}.webp')//1024,'KB')
json.dump(A,open(f'{Z}/figuren.json','w'),separators=(',',':'))
for n in('hero','face','z_rob','r_rev1'): 
    i=Image.open(f'{Q}/{n}.webp'); 
    if n=='hero': i=i.convert('RGBA'); i=i.crop(i.getbbox()); print('hero',i.size)
    i.save(f'{Z}/rob_{n.replace("z_rob","nah").replace("r_rev1","kirche")}.webp',quality=86,method=6)
