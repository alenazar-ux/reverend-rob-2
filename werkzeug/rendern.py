# Rendert alle Häuser und Requisiten: python3 rendern.py <Zielordner> [Name ...]
import sys, os, math, random, json, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, bau
from bau import *
STIMMUNG={
 'abend':dict(welt='b08aa6',ws=.62,sonnen=[((-50,0,-40),'ffc48a',4.0,.03)],exp=0),
 'nacht':dict(welt='5d79ac',ws=.55,sonnen=[((-48,0,36),'b4ccff',2.1,.05)],exp=.45),
 'nebel':dict(welt='a9c0b4',ws=.72,sonnen=[((-58,0,-30),'e6efd0',1.5,.3)],exp=0),
 'neon':dict(welt='7a5cae',ws=.48,sonnen=[((-50,0,40),'8aa6ff',1.35,.08),((-70,0,-60),'ff4aa0',1.0,.2)],exp=.3),
 'tunnel':dict(welt='8a9686',ws=.4,sonnen=[((-25,0,15),'dfe8c8',.55,.5)],exp=.2),
 'feuer':dict(welt='7a6c96',ws=.62,sonnen=[((-66,0,-38),'ff9a50',3.1,.12)],exp=.1),
 'neutral':dict(welt='e6ded2',ws=.65,sonnen=[((-48,0,-32),'ffe6c4',3.0,.08)],exp=0),
}
def leer():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    for c in(bpy.data.meshes,bpy.data.curves,bpy.data.lights,bpy.data.materials,bpy.data.cameras):
        for q in list(c): c.remove(q)
    bau.MC.clear()
def render(pfad,x0,x1,z0,z1,ppm,stim,smp=40):
    s=bpy.context.scene; S=STIMMUNG[stim]; w=bpy.data.worlds.get('W') or bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=rgb(S['welt']); bg.inputs[1].default_value=S['ws']
    for r,c,e,a in S['sonnen']:
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=rgb(c)[:3]; l.angle=a; o=bpy.data.objects.new('s',l); 
        # r = (Höhe, -, Seite): Licht von vorn oben, Seite negativ = von links
        h=math.radians(90+r[0]); o.rotation_euler=(h,0,math.radians(r[2])); bpy.context.collection.objects.link(o)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.clip_end=200; W,H=x1-x0,z1-z0; c.ortho_scale=max(W,H); o=bpy.data.objects.new('c',c); o.location=((x0+x1)/2,-60,(z0+z1)/2); o.rotation_euler=(math.pi/2,0,0); bpy.context.collection.objects.link(o); s.camera=o
    r=s.render; r.engine='CYCLES'; r.resolution_x=round(W*ppm); r.resolution_y=round(H*ppm); r.resolution_percentage=100; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=pfad
    y=s.cycles; y.samples=smp; y.use_denoising=True; y.max_bounces=4; y.diffuse_bounces=2; y.glossy_bounces=2; y.device='CPU'; y.sample_clamp_indirect=3; y.use_adaptive_sampling=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=S['exp']+.35
    t=time.time(); bpy.ops.render.render(write_still=True); print('fertig',os.path.basename(pfad),r.resolution_x,r.resolution_y,f'{time.time()-t:.0f}s',flush=True)
