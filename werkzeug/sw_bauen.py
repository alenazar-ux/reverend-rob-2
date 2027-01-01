# Schreibt sw.js mit neuer Version und der Liste aller Dateien. Vor jedem Hochladen ausführen.
import glob,json,hashlib,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
kern=['index.html','stil.css','manifest.webmanifest','icon-192.png']+sorted(glob.glob('js/*.js'))+sorted(glob.glob('lib/*'))+['bilder/bilder.json','bilder/figuren.json','musik/musik.json','musik/toene.json']
rest=sorted(p for d in('bilder','musik') for p in glob.glob(d+'/*') if p not in kern)
h=hashlib.sha1(); [h.update(open(p,'rb').read()) for p in kern+rest]
open('sw.js','w').write(f"""// Offline-Speicher für die installierte App. Wird von werkzeug/sw_bauen.py geschrieben.
const V='rr2-{h.hexdigest()[:10]}',KERN={json.dumps(['./']+kern)},REST={json.dumps(rest)};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(KERN.map(u=>new Request(u,{{cache:'reload'}})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('rr2-')&&n!=V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{{if(e.data=='alles')e.waitUntil(caches.open(V).then(async c=>{{for(const u of REST)if(!await c.match(u))await c.add(u).catch(()=>{{}})}}))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!='GET'||r.headers.has('range')||new URL(r.url).origin!=location.origin)return;
 if(r.mode=='navigate'){{e.respondWith(fetch(r).then(a=>{{if(a.ok){{const k=a.clone();caches.open(V).then(c=>c.put('index.html',k))}}return a}}).catch(()=>caches.match('index.html')));return}}
 e.respondWith(caches.open(V).then(c=>c.match(r,{{ignoreSearch:true}}).then(h=>h||fetch(r).then(a=>{{if(a.ok)c.put(r,a.clone());return a}}))))}});
""")
print(len(kern),len(rest))
