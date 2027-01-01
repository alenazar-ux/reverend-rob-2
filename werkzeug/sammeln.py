import json,glob,os,shutil
from PIL import Image
Z='/home/claude/reverend-rob-2/bilder'; M={}
for d in('hr','pr'):
    for p in sorted(glob.glob(f'{d}/*.png')):
        n=os.path.basename(p)[:-4]; J=json.load(open(p[:-4]+'.json')); i=Image.open(p).convert('RGBA'); opak=n in('dachkante','kaikante')
        if n in('zugkopf','kaikante','e_zug'): continue
        i.save(f'{Z}/{n}.webp',quality=82 if d=='hr' else 86,method=6); M[n]={k:round(J[k],3) for k in('x','b','u','h')}
json.dump(M,open(f'{Z}/bilder.json','w'),separators=(',',':'))
for p in glob.glob('fl/*.webp')+glob.glob('fig/*'): shutil.copy(p,Z)
for p in glob.glob('musik/*'): shutil.copy(p,'/home/claude/reverend-rob-2/musik/')
print(len(M),sum(os.path.getsize(p) for p in glob.glob(Z+'/*'))//1024,'KB')
