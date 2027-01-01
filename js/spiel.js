'use strict';
{
const $=i=>document.getElementById(i),cv=$('c'),U=150,GY=650,HOR=410,VH=800,K=U/240;
const rnd=(a,b)=>a+Math.random()*(b-a),clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,pick=a=>a[Math.random()*a.length|0],sgn=v=>v<0?-1:1;
const still=matchMedia('(prefers-reduced-motion:reduce)').matches,TEST=/[?&]test/.test(location.search);
const pk=GL.pk,ADD=0xff000000,hx=(h,a=1)=>pk(parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255,a);
const zuf=s=>()=>(s=(s*16807+11)%2147483647)/2147483647;
let VW=1422,T=0,state='lade',L=null,nr=0,FIG=null,BI=null,I={},Z_={},tp,ziff;
const M=window.Matter,MB=M.Bodies,MC=M.Composite;
const keys={l:0,r:0,j:0,f:0,w:0};
let p,Z,D,P,X,items,dec,wave,cam,camY,boss,arena,cp,score,lives,kills,shots,hits,kreuze,combo,comboT,halle,shake,kick,hitstop,slow,zeit,eng,bod,rollen,lasten,bruecken,lampen,leitern,bgx,bgv,blitz,AZ,msgT=0;
const kam={zoom:1};
const ZT={a:{hp:2,v:86,h:1.7,dmg:12,pts:50,rad:104,at:1},b:{hp:2,v:205,h:1.72,dmg:10,pts:70,rad:108,at:.75},c:{hp:16,v:62,h:2.25,dmg:20,pts:250,rad:138,at:1.3,gr:1.16},s:{hp:3,v:70,h:1.8,dmg:12,pts:100,rad:100,at:1},h:{hp:5,v:120,h:2.0,dmg:14,pts:150,rad:118,at:1},k:{hp:1,v:225,h:1.2,dmg:8,pts:60,rad:92,at:.7}};

// ---------- Laden ----------
const bildLaden=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>no(new Error(u));i.src='bilder/'+u+'.webp'});
const cache={};
async function tex(n,o){if(cache[n])return cache[n];const i=await bildLaden(n);if(i.decode)await i.decode().catch(()=>{});return cache[n]=GL.tex(i,o)}
const namenFuer=l=>{const q=baueLevel(l),s=new Set(['kiste','kreuzstein','med','patronen','weihwasser','kreuz','fass_rot','haenge']);q.dinge.forEach(d=>{s.add(DING[d[0]].im||d[0]);if(DING[d[0]].lt)s.add('leiter')});if(q.last.length)s.add('last').add('haken');if(q.rolle.length||l==2||l==4)s.add('fass');if(l==2)s.add('fass_gift');if(q.lampe)s.add(q.lampe);
 const f=new Set(Object.values(q.arten).flat());f.add(q.boss[1]);return{q,ding:[...s],nah:[...new Set([...q.nah.filter(n=>n!='e_zug_'),...(q.ende?[q.ende]:[])])],fig:[...f]}};
let ladeK=Promise.resolve();function ladeLevel(l,fort){const r=ladeK.then(()=>ladeLevel_(l,fort));ladeK=r.catch(()=>{});return r}
async function ladeLevel_(l,fort){const{q,ding,nah,fig}=namenFuer(l),soll=new Set(['teilchen','z_rob',...ding,...nah,...fig.map(f=>'z_'+f)]);for(const k of['himmel','fern','mitte','boden','dach'])if(q[k])soll.add(q[k]);if(q.boden)soll.add('erde');if(q.dach)soll.add('dachflaeche');
 for(const k in cache)if(!soll.has(k)){GL.frei(cache[k]);delete cache[k]}
 let n=0;const a=[...soll],o=k=>k==q.boden?{rep:1,ani:1}:k=='erde'?{rep:2}:['dachflaeche',q.fern,q.mitte,q.dach].includes(k)?{rep:1}:k=='teilchen'?{mip:false}:{};
 const nimm=async()=>{while(a.length){const k=a.shift();let v=3;while(v--)try{await tex(k,o(k));break}catch(e){if(!v)throw e;await new Promise(r=>setTimeout(r,500))}n++;fort&&fort(n/soll.size)}};await Promise.all([nimm(),nimm(),nimm(),nimm()]);tp=cache.teilchen;return q}
function zahlenTex(){const c=document.createElement('canvas');c.width=512;c.height=64;const x=c.getContext('2d');x.font='54px Staatliches,sans-serif';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';'0123456789+x'.split('').forEach((z,i)=>{x.lineWidth=9;x.strokeStyle='#2a0a04';x.strokeText(z,i*42+21,34);x.fillStyle='#fff';x.fillText(z,i*42+21,34)});ziff=GL.tex(c,{mip:false})}

// ---------- Level aufbauen ----------
function neu(){const q=L;uhr=[];
 p={x:2.2*U,y:GY,vx:0,vy:0,d:1,on:true,ph:0,fire:9,cool:0,mag:8,rel:0,hp:100,inv:1.2,land:0,brand:0,wasser:p&&p.wasser||1,dead:0,coy:0,buf:0,ziel:0,hurt:0,hocke:0,flug:9,hart:0,kick:0,neig:0,dz:0,wurf:0,sy:GY};
 Z=[];P=[];X=[];dec=[];bod=[];rollen=[];wave=0;cam=0;camY=0;boss=null;arena=0;combo=0;comboT=0;halle=0;shake=0;kick=0;hitstop=0;slow=1;bgx=0;bgv=0;blitz=0;AZ=null;
 eng=M.Engine.create({enableSleeping:false});eng.gravity.scale=.0021;
 // Gelände als Kästen
 q.T=[];const fest=(a,b,y)=>{const t={x0:a*U,x1:b*U,top:y,bot:y+2400,fest:1};q.T.push(t);const w=t.x1-t.x0;MC.add(eng.world,MB.rectangle(t.x0+w/2,y+150,w,300,{isStatic:true,friction:.9,restitution:.1}))};
 if(q.boden){let a=-20;const e=q.zug||q.len+20;for(const[b,c]of q.loecher){fest(a,b,GY);a=c}fest(a,e,GY)}for(const[a,b,h]of q.segs)fest(a,b,GY-h*U);if(!q.boden)q.T[0].x0=-3000;
 D=q.dinge.map(([k,x,lv,z])=>({k,x:x*U,y:grundY(x*U+40)-(lv*.9+z)*U,hp:DING[k].hp||0,s:Math.random(),an:0}));
 for(const d of D){const t=DING[d.k];if(t.b.length&&!t.ew){d.mb=t.b.map(([a,b,h])=>MB.rectangle(d.x+(a+b)/2*U,d.y-h*U/2,(b-a)*U,h*U,{isStatic:true,friction:.6}));MC.add(eng.world,d.mb)}}
 leitern=[];for(const d of D)for(const[x,a,b,art]of DING[d.k].lt||[])leitern.push({x:d.x+x*U,u:d.y-a*U,o:d.y-b*U,art,d,w:0});
 items=[...q.beute.map(([k,x,z])=>({k,x:x*U,y:grundY(x*U)-z*U,t:rnd(0,6)})),...q.kreuze.map(([x,z,b])=>({k:'kreuz',x:x*U,y:(b?GY:grundY(x*U))-z*U,t:x*.9}))];
 // Kranlasten: Pendel aus Matter.js
 lasten=q.last.map(([x,w],i)=>{const a={x:x*U,y:GY-6.35*U},l=6.2*U,b=MB.rectangle(a.x+Math.sin(w)*l,a.y+Math.cos(w)*l,3.2*U,.42*U,{density:.01,frictionAir:0,collisionFilter:{mask:0},inertia:Infinity}),c=M.Constraint.create({pointA:a,bodyB:b,pointB:{x:0,y:-.2*U},length:l,stiffness:1,damping:0});MC.add(eng.world,[b,c]);return{a,b,l,w,px:b.position.x}});
 // Hängebrücken: Bretterkette
 bruecken=q.bruecke.map(([a,b])=>{const n=Math.round((b-a)/.62),w=(b-a)*U/n,y0=grundY(a*U-20),y1=grundY(b*U+20),B=[];for(let i=0;i<n;i++)B.push(MB.rectangle((a*U)+w*(i+.5),lerp(y0,y1,(i+.5)/n)+12+Math.sin((i+.5)/n*3.14)*34,w*.96,16,{density:.004,frictionAir:.06,collisionFilter:{mask:0}}));const C=[];for(let i=1;i<n;i++)C.push(M.Constraint.create({bodyA:B[i-1],pointA:{x:w/2,y:0},bodyB:B[i],pointB:{x:-w/2,y:0},length:1,stiffness:.9,damping:.1}));C.push(M.Constraint.create({pointA:{x:a*U,y:y0+12},bodyB:B[0],pointB:{x:-w/2,y:0},length:1,stiffness:.9}),M.Constraint.create({pointA:{x:b*U,y:y1+12},bodyB:B[n-1],pointB:{x:w/2,y:0},length:1,stiffness:.9}));MC.add(eng.world,[...B,...C]);return{a:a*U,b:b*U,B,w,n,y0,y1}});
 // Lampen an Ketten schwingen mit
 lampen=[];if(q.haeng)for(let x=5;x<(q.zug||q.len);x+=11.5){const a={x:x*U,y:GY-4.75*U},b=MB.circle(a.x,a.y+1.15*U,20,{density:.002,frictionAir:.006,collisionFilter:{mask:0}}),c=M.Constraint.create({pointA:a,bodyB:b,length:1.15*U,stiffness:.9});MC.add(eng.world,[b,c]);lampen.push({a,b})}
 // Häuserzeile
 const r=zuf(77+nr*13);q.H=[];const S=q.nahS||.4,u=U*S;let x=-(VW/2)/u-2,i=0;const ende=(q.len*U-VW*.5)*1/U+VW/2/u+14;let letzt='';
 while(x<ende){let n=q.nah[i%q.nah.length];i++;if(q.boden=='b5'&&n=='e_zug_')n='e_name';const J=BI[n];q.H.push({n,x:x-(J.x),h:(q.tief||0)+(q.tief?-r()*3.2:0)});x+=J.b+J.x*1.0-(q.luecke[1]?2.1:0)+q.luecke[0]+r()*(q.luecke[1]-q.luecke[0])}
 if(q.ende){const c=(q.arena+6)-(0);const J=BI[q.ende],gx=c-J.b/2;q.H=q.H.filter(h=>h.x+BI[h.n].b<gx-1||h.x>gx+J.b+1);q.H.push({n:q.ende,x:gx,h:0})}
 if(q.lampe)for(let a=6;a<q.len;a+=17){const d=D.find(d=>Math.abs(d.x/U-a)<2);if(!q.loecher.some(([b,c])=>a>b-1&&a<c+1))D.push({k:q.lampe,x:(d?a+3:a)*U,y:GY,hp:0,s:0,an:0,deko:1})}
}
function grundY(x){let y=1e4;for(const b of L.T)if(x>=b.x0&&x<=b.x1&&b.top<y)y=b.top;return y>9e3?GY:y}
const grund=x=>{for(const b of L.T)if(x>=b.x0&&x<=b.x1)return b.top;return 1e4};
function kaesten(x,w=900){const o=[];for(const b of L.T)if(b.x1>x-w&&b.x0<x+w)o.push(b);for(const d of D){if(Math.abs(d.x-x)>w+900)continue;const t=DING[d.k];for(const[a,b,h]of t.b)o.push({x0:d.x+a*U,x1:d.x+b*U,top:d.y-h*U,bot:d.y,d,ew:t.ew})}
 for(const l of lasten)o.push({x0:l.b.position.x-1.6*U,x1:l.b.position.x+1.6*U,top:l.b.position.y-.21*U,bot:l.b.position.y,ew:1,last:l});return o}
function brueckeY(x){for(const b of bruecken)if(x>=b.a&&x<=b.b){const q=(x-b.a)/b.w-.5,i=clamp(Math.floor(q),-1,b.n-1),f=q-i,y=j=>j<0?b.y0+12:j>=b.n?b.y1+12:b.B[j].position.y;return{y:lerp(y(i),y(i+1),clamp(f,0,1))-10,b,i:clamp(Math.round(q),0,b.n-1)}}return null}

// ---------- Teilchen ----------
const tl=q=>{if(P.length>420)P.splice(0,40);P.push(q)};
function blut(x,y,d,n,k=1){n=n*.7|0;for(let i=0;i<n;i++)tl({k:'b',x,y:y+rnd(-20,20),vx:d*rnd(40,560)*k+rnd(-80,80),vy:rnd(-460,130)*k,r:rnd(3,9),t:rnd(.5,1.1)});for(let i=0;i<n/6;i++)tl({k:'n',x:x+rnd(-8,8),y:y+rnd(-20,20),vx:d*rnd(40,200),vy:rnd(-60,20),r:rnd(30,62),t:.4,l:.4,f:5+(Math.random()*4|0),a:rnd(0,6)})}
function rauch(x,y,n,c,vx=0,s=1){for(let i=0;i<n;i++){const l=rnd(.5,1.2);tl({k:'s',x,y,vx:vx*rnd(.2,1)+rnd(-40,40)*s,vy:rnd(-90,-10)*s,r:rnd(22,44)*s,t:l,l,c,f:2+(Math.random()*3|0),a:rnd(0,6),va:rnd(-1,1)})}}
function funken(x,y,n,d,s=1,c='ffc56b'){for(let i=0;i<n;i++)tl({k:'f',x,y,vx:d*rnd(60,900)*s+rnd(-160,160),vy:rnd(-360,220)*s,r:rnd(4,9),t:rnd(.15,.5),c})}
function flammen(x,y,n,s=1,c=0){for(let i=0;i<n;i++){const l=rnd(.3,.7);tl({k:'g',x:x+rnd(-16,16)*s,y,vx:rnd(-20,20),vy:rnd(-190,-70)*s,r:rnd(22,44)*s,t:l,l,f:10+(Math.random()*4|0),c})}}
function fleck(x,r,y){const g=grund(x);if(g>9e3)return;if(y&&Math.abs(g-y)>60)return;if(dec.length>60)dec.shift();dec.push({x,y:g+rnd(-8,40),r,a:rnd(.45,.8),f:5+(Math.random()*4|0),w:rnd(.28,.4)})}
function wurf(x,y,w,h,vx,vy,art,t=4){if(bod.length>54){MC.remove(eng.world,bod.shift())}const b=MB.rectangle(x,y,w,h,{restitution:art=='huelse'?.5:.25,friction:.6,frictionAir:.012,angle:rnd(0,6),collisionFilter:{group:-1,category:2,mask:1}});M.Body.setVelocity(b,{x:vx,y:vy});M.Body.setAngularVelocity(b,rnd(-.4,.4));b.art=art;b.t=t;b.bw=w;b.bh=h;b.s=Math.random();MC.add(eng.world,b);bod.push(b);return b}
const ton=(n,v,r,x)=>Ton.play(n,v,r,x===undefined?0:(x-cam-VW/2)/VW*1.2);
function stoss(x,y,r,k){for(const l of lampen){const dx=l.b.position.x-x;if(Math.abs(dx)<r)M.Body.applyForce(l.b,l.b.position,{x:sgn(dx)*k*.00035*l.b.mass,y:0})}for(const b of bod){const dx=b.position.x-x,dy=b.position.y-y,e=Math.hypot(dx,dy);if(e<r)M.Body.applyForce(b,b.position,{x:dx/(e+20)*k*.0005*b.mass,y:(dy/(e+20)-.6)*k*.0005*b.mass})}}

// ---------- Schießen ----------
function naechster(){let b=null,bd=760;for(const z of Z)if(!z.tot&&!(z.rise>.5)&&z.x>cam-20&&z.x<cam+VW+20){const dx=(z.x-p.x)*p.d,d=Math.abs(z.x-p.x)+Math.abs(z.y-p.y)*.5+(dx<0?140:0);if(d<bd&&Math.abs(z.y-z.fl-p.y)<Math.abs(z.x-p.x)*.9+260){bd=d;b=z}}return b}
function schuss(){if(p.cool>0||p.dead)return;if(p.mag<=0){if(!p.leer||T-p.leer>.5){p.leer=T;ton('leer')}return}
 if(AZ)p.d=sgn(AZ.x-p.x)||p.d;p.dz=.45;const pw=p.brand>0;p.mag--;p.fire=0;p.cool=halle>0?.24:.38;p.rel=.5;shots++;if(pw)p.brand--;
 const mx=p.x+p.d*122,my=p.y-(p.on?184:190);let wy=0;if(AZ){const dx=Math.abs(AZ.x-p.x);wy=clamp((AZ.y-AZ.fl-hoch(AZ)*.6-my)/Math.max(dx,120),-.8,.8)}
 ton(pw?'schuss2':'schuss',1,1,mx);setTimeout(()=>state=='play'&&ton('pump',.7),140);shake=Math.max(shake,pw?15:10);kick=-p.d*(pw?15:10);blitz=1;
 tl({k:'m',x:mx,y:my,d:p.d,t:.07,r:pw?1.5:1,a:Math.atan(wy)*p.d});rauch(mx+p.d*20,my,3,'cbb9a2',p.d*190,.8);funken(mx,my,pw?16:9,p.d);for(let i=0;i<6;i++)tl({k:'t',x:mx,y:my,vx:p.d*3000,vy:3000*wy+rnd(-190,190),t:rnd(.10,.17),c:pw?'ff9638':'ffe0a0'});
 setTimeout(()=>{if(state=='play')wurf(p.x+p.d*14,p.y-190,14,8,-p.d*rnd(2,4),-rnd(6,9),'huelse',3)},220);
 p.vx-=p.d*(p.on?(Math.abs(p.vx)>150?120:220):0);p.kick=pw?1.35:1;stoss(mx,my,420,16);
 const R=pw?960:740,ziel=[];for(const z of Z)if(!z.tot&&!(z.rise>.5)){const dx=(z.x-p.x)*p.d;if(dx<-10||dx>R)continue;const ly=my+wy*dx,o=z.y-z.fl;if(z===AZ||ly>o-hoch(z)-24&&ly<o+14)ziel.push({e:z,dx})}
 for(const d of D)if(d.hp>0){const dx=(d.x+40-p.x)*p.d,h=DING[d.k].b[0][2]*U,ly=my+wy*Math.max(dx,0);if(dx>0&&dx<R&&d.y-h<ly+66&&d.y>ly-10)ziel.push({e:d,dx,o:1})}for(const r of rollen){const dx=(r.position.x-p.x)*p.d;if(dx>0&&dx<R&&Math.abs(r.position.y-my)<200)ziel.push({e:r,dx,o:2})}for(const q of X)if(q.k=='gift'){const dx=(q.x-p.x)*p.d;if(dx>0&&dx<R&&Math.abs(q.y-(my+wy*dx))<60)ziel.push({e:q,dx,o:3})}
 ziel.sort((a,b)=>a.dx-b.dx);let n=pw?6:2,tr=false;for(const q of ziel){if(n<=0)break;if(q.o==3){q.e.t=0;funken(q.e.x,q.e.y,8,0,1,'b4ff3a');continue}n--;tr=true;if(q.o==1)dingTreffer(q.e);else if(q.o==2)rollKnall(q.e);else treffer(q.e,(q.dx<200?6:q.dx<430?4:3)*(pw?2:1),p.d,q.dx<210)}if(tr)hits++}
function flasche(){if(p.wasser<=0||p.dead||p.wurf>0){if(p.wasser<=0)sag('Kein Weihwasser mehr');return}p.wasser--;p.wurf=.5;p.dz=.4;const z=AZ;if(z)p.d=sgn(z.x-p.x);const dx=z?clamp(Math.abs(z.x+z.vx0*.5-p.x),120,820):520,t=.62,b=wurf(p.x+p.d*40,p.y-210,20,34,0,0,'flasche',3);M.Body.setVelocity(b,{x:p.d*dx/t/60,y:-9.5});M.Body.setAngularVelocity(b,.35*p.d);b.bt=T;ton('wurf');hud()}
function segen(x,y){ton('glas');ton('zisch',1);ton('speicher',.6,1.5);shake=Math.max(shake,16);blitz=.8;tl({k:'r',x,y:y-30,t:.5,l:.5,r:330,c:'8fe0ff'});tl({k:'e',x,y:y-40,t:.4,l:.4,r:330,c:'9fe4ff'});for(let i=0;i<46;i++)tl({k:'f',x,y:y-20,vx:rnd(-620,620),vy:rnd(-820,-80),r:rnd(5,11),t:rnd(.3,.8),c:i%3?'a8ecff':'ffffff'});rauch(x,y-20,9,'bfe8f6',0,1.7);for(const z of[...Z])if(!z.tot&&Math.abs(z.x-x)<310&&Math.abs(z.y-z.fl-y)<330)treffer(z,z.b?9:16,sgn(z.x-x),false,1);for(const q of X)if(q.k=='gift'&&Math.abs(q.x-x)<330)q.t=0;stoss(x,y,520,30)}
function weg(d){const i=D.indexOf(d);if(i<0)return false;D.splice(i,1);if(d.mb)d.mb.forEach(b=>MC.remove(eng.world,b));for(const e of D)if(DING[e.k].holz&&Math.abs(e.x-d.x)<130&&e.y<d.y-20&&e.y>d.y-320)e.fall=1;return true}
function dingTreffer(d){if(!weg(d))return;const t=DING[d.k],x=d.x+t.b[0][1]*U/2;if(t.knall)knall(x,d.y-60,t.knall);else{ton('holz',1,1,x);for(let k=0;k<7;k++)wurf(x+rnd(-50,50),d.y-rnd(20,120),rnd(44,98),rnd(10,17),rnd(-7,7),rnd(-11,-3),'holz',3.4);rauch(x,d.y-60,5,'9a8060',0,1.2);score+=10;const q=Math.random();if(q<.6)items.push({k:q<.2?'med':q<.42?'patronen':q<.5?'weihwasser':'kreuz',x,y:d.y,t:0})}}
function knall(x,y,art=1){ton('bumm',1,1,x);shake=28;blitz=1.4;hitstop=.06;const g=art==2;kam.zoom=1.035;gsap.to(kam,{zoom:1,duration:.5,ease:'power2.out',overwrite:true});tl({k:'e',x,y,t:.42,l:.42,r:360,c:g?'c8ff5a':'ffcf7a'});tl({k:'r',x,y,t:.4,l:.4,r:330,c:g?'b4ff3a':'ffb060'});for(let i=0;i<18;i++){const a=rnd(0,6.28),v=rnd(80,560),l=rnd(.35,.8);tl({k:'g',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-120,r:rnd(40,96),t:l,l,f:10+(Math.random()*4|0),c:g?1:0})}rauch(x,y,11,g?'4a5a20':'2a2320',0,2.3);funken(x,y,26,0,1.7);for(let k=0;k<6;k++)wurf(x+rnd(-20,20),y,rnd(14,34),rnd(8,20),rnd(-14,14),rnd(-17,-6),'blech',3.5);stoss(x,y,620,60);
 for(const z of[...Z])if(!z.tot&&Math.abs(z.x-x)<300&&Math.abs(z.y-z.fl-y)<300)treffer(z,z.b?8:14,sgn(z.x-x),true,2);if(Math.abs(p.x-x)<160&&Math.abs(p.y-60-y)<180)aua(20,sgn(p.x-x));
 for(const d of[...D])if(d.hp>0&&Math.abs(d.x-x)<250)nach((110+Math.abs(d.x-x))/1000,()=>{if(D.includes(d))dingTreffer(d)})}
function rollKnall(r){const i=rollen.indexOf(r);if(i<0)return;rollen.splice(i,1);MC.remove(eng.world,r);knall(r.position.x,r.position.y,r.gift?2:1)}
const hoch=z=>ZT[z.k].h*U*z.gr;
function treffer(z,n,d,nah,art){if(z.tot||z.un>0)return;if(!z.b&&z.k=='c')n=Math.max(n,5.5);z.hp-=n;z.hurt=.16;z.kx=d*(z.b?50:nah?330:180)/(z.k=='c'?3:1);const y=z.y-z.fl-hoch(z)*.64;blut(z.x,y,d,nah?20:11,nah?1.2:.9);ton('matsch',.8,1,z.x);hitstop=Math.max(hitstop,nah?.045:.025);if(!z.b&&z.k!='c'&&z.st=='att')z.st='geh';
 if(z.b){$('bossB').firstChild.style.transform=`scaleX(${clamp(bossHp(),0,1)})`}if(z.hp<=0)tod(z,d,nah,art)}
const bossHp=()=>{let a=0,b=0;for(const z of Z)if(z.b){a+=Math.max(0,z.hp);b+=z.max}return b?a/Math.max(b,boss.max*(boss.n||1)):0};
function tod(z,d,nah,art){z.tot=1;z.t=0;kills++;combo++;comboT=2.6;const mal=Math.min(1+(combo/3|0),5),pts=ZT[z.k].pts*mal,y=z.y-z.fl-hoch(z)*.6;score+=pts;tl({k:'p',x:z.x,y:y-70,vx:0,vy:-80,t:.9,l:.9,s:'+'+pts});comboZeig();ton('platz',1,1,z.x);ton('stoehn',.5,z.k=='c'?.7:z.k=='k'?1.7:1.1,z.x);blut(z.x,y,d,nah?38:18,nah?1.6:1.1);const g=z.k=='c'?1.5:1;for(let i=0;i<(nah?8:4)*g;i++)wurf(z.x+rnd(-14,14),y+rnd(-50,40),rnd(9,28),rnd(8,19),d*rnd(-1,11)+rnd(-5,5),rnd(-15,-3),i%4?'fleisch':'knochen',4);fleck(z.x+d*rnd(0,90),rnd(50,100),z.y);if(nah)fleck(z.x+d*rnd(40,150),rnd(34,70),z.y);shake=Math.max(shake,nah?13:7);
 if(z.b){const r=Z.filter(q=>q.b&&!q.tot);if(!r.length)sieg();else sag('Einer weniger')}
 // Körper fliegt als starrer Matter-Körper durch die Luft
 if((nah||art||z.k=='h'||z.fl>20||!z.auf)&&z.k!='c'&&!z.b){const h=hoch(z)*.86,b=MB.rectangle(z.x,z.y-z.fl-h/2-6,46,h,{friction:.7,frictionAir:.008,restitution:.2,density:.002,collisionFilter:{group:-1,category:2,mask:1}}),k=art==2?1.5:art==1?1:nah?1.1:.7;M.Body.setVelocity(b,{x:d*rnd(7,12)*k,y:-rnd(7,12)*k});M.Body.setAngularVelocity(b,d*rnd(.08,.22)*k);MC.add(eng.world,b);z.kp=b;z.hh=h}else{z.kx=d*(nah?700:480)/(z.k=='c'?2.4:1);z.lft=.5;z.vy=-(nah?620:420);z.y-=3}
 if(!z.b&&Math.random()<.10)items.push({k:pick(['med','patronen','weihwasser','kreuz']),x:clamp(z.x,40,L.len*U),y:grundY(z.x),t:0});
 if(combo==12&&halle<=0){halle=7;p.brand=Math.max(p.brand,12);p.mag=8;gross('Halleluja!','Dauerfeuer');ton('glocke',.8,1.5)}}
function comboZeig(){if(combo<3)return;const c=$('combo');c.firstChild.textContent=combo;const w=combo==5?'Amen!':combo==8?'Sauber!':'';gsap.killTweensOf(c);gsap.fromTo(c,{scale:1.5,opacity:1,rotation:-4},{scale:1,rotation:-4,duration:.28,ease:'back.out(2)'});gsap.to(c,{opacity:0,duration:.4,delay:2.1});if(w)sag(w)}

// ---------- Rob ----------
function aua(n,d){if(p.inv>0||p.dead||state!='play'||TEST&&window.GOTT)return;p.hp-=n;p.inv=1;p.hurt=.25;p.ziel=0;p.vx=d*320;if(p.on){p.vy=-240;p.on=false}shake=Math.max(shake,12);ton('aua');blut(p.x,p.y-190,d,7,.6);combo=0;if(navigator.vibrate&&!still)try{navigator.vibrate(40)}catch(e){}gsap.fromTo('#rot',{opacity:.55},{opacity:0,duration:.5,overwrite:true});if(p.hp<=0)stirb()}
function stirb(loch){if(p.dead)return;p.dead=.001;p.loch=loch;p.hp=0;lives--;ton('tot');slow=.5;p.vx*=.4;nach(loch?.9:1.9,()=>{if(lives>0)wieder();else ende()})}
function wieder(){const a={cp,w:p.wasser};neu();p.wasser=Math.max(1,a.w);if(a.cp){p.x=a.cp+70;p.y=grundY(p.x);wave=L.wellen.findIndex(w=>w[0]*U>a.cp-30);if(wave<0)wave=L.wellen.length;D.forEach(d=>{if(d.k=='kreuzstein'&&d.x<=a.cp+5)d.an=1});items=items.filter(i=>i.x>a.cp||i.k!='kreuz')}p.inv=2.2;cam=p.x-VW*.35;$('boss').classList.add('hide');Ton.musik(L.musik);hud();sag(lives==1?'Letztes Leben':'Weiter geht’s')}
// Absprung: Tempo so wählen, dass Rob nicht knapp im Loch landet
function sprungZiel(d){const ks=kaesten(p.x,1100),V=1230,G=2600,land=v=>{let y0=p.y;for(let t=.05;t<1.35;t+=.02){const y=p.y-V*t+G/2*t*t,x=p.x+d*v*t;if(y>y0)for(const b of ks){const o=b.last?b.last.b.velocity.x*60*t*.95:0;if(x>b.x0+14+o&&x<b.x1-14+o&&y0<=b.top+2&&y>=b.top)return true}const q=y>y0&&brueckeY(x);if(q&&y>=q.y&&y0<=q.y+20)return true;y0=y;if(y>GY+300)return false}return false};if(land(490))return 0;for(let k=10;k<=190;k+=10)for(const v of[490+k,490-k])if(v>=250&&land(v)&&land(v+(v>490?12:-12)))return d*v;return d*560}
// Leitern: HOPP halten klettert, links oder rechts springt ab
function klettern(dt,an){const l=p.lt,mv=(keys.r?1:0)-(keys.l?1:0);p.vx=p.vy=0;p.on=false;p.ziel=0;p.hocke=0;p.x=lerp(p.x,l.x,1-Math.exp(-dt*14));p.dz-=dt;p.wurf-=dt;AZ=naechster();if(!an){p.lt=null;return}
 if(keys.j){p.y-=390*dt;const o=p.kt||0;p.kt=o+dt*390/56;if((o|0)!=(p.kt|0))ton('schritt',.9,1.5);if(p.y<=l.o+2){p.y=l.o;p.on=true;p.lt=null;p.ltc=.35;p.coy=.1;p.buf=0;p.sy=p.y;if(l.art==2&&!l.ab){l.ab=.25}}}
 else if(mv&&!p.ltn){p.lt=null;p.ltc=.35;p.vx=mv*420;p.vy=-420;p.boing=1;p.d=mv}p.ltn=keys.j&&mv;
 for(const k of['cool','inv','land','hurt'])p[k]=Math.max(0,p[k]-dt);p.fire+=dt;if(keys.f)schuss();if(keys.w){keys.w=0;flasche()}if(p.mag<8&&(p.rel-=dt)<=0){p.mag++;p.rel=.17;ton('laden',.8)}}
function leiterBricht(l){l.ab=0;l.art=1;const u=l.u;l.u=l.o+2.15*U;ton('blech',1,.8,l.x);ton('holz',.7,1,l.x);shake=12;for(const s of[-34,34]){const b=wurf(l.x+s,(u+l.u)/2,8,u-l.u,rnd(-1,1),2,'blech',5);M.Body.setAngle(b,0)}for(let i=0;i<5;i++)wurf(l.x,l.u+20+i*34,70,7,rnd(-3,3),rnd(0,3),'blech',5);nach(.42,()=>{shake=14;ton('blech',1);for(const z of[...Z])if(!z.tot&&!z.b&&Math.abs(z.x-l.x)<190&&z.y>u-60)treffer(z,9,sgn(z.x-l.x),true,2)})}
function robSchritt(dt,an){
 p.ltc=(p.ltc||0)-dt;if(p.lt)return klettern(dt,an);
 if(an&&keys.j&&p.ltc<=0&&p.vy>-1000)for(const l of leitern)if(Math.abs(p.x-l.x)<(p.on?44:52)&&p.y>l.o+30&&p.y-165<l.u&&p.y<l.u+190){if(p.on&&Math.abs(p.vx)>420&&l.u-p.y>-20&&!l.zeig){}p.lt=l;p.kt=0;p.ltn=1;ton('blech',.35,1.6);return}
 if(!p.hinw&&an)for(const l of leitern)if(Math.abs(p.x-l.x)<260&&p.on&&l.o<p.y-60&&l.u>p.y-320){p.hinw=1;sag(l.art==1?'Abgebrochene Leiter: hochspringen und HOPP halten':'HOPP halten zum Klettern')}
 let mv=an?(keys.r?1:0)-(keys.l?1:0):0;p.dz-=dt;p.wurf-=dt;AZ=naechster();if(mv&&p.dz<=0)p.d=mv;if(p.on&&!p.hocke||p.ziel*mv<0)p.ziel=0;const TV=halle>0?550:490;
 if(p.ziel)p.vx=lerp(p.vx,p.ziel,1-Math.exp(-dt*18));else p.vx=lerp(p.vx,mv*TV,1-Math.exp(-dt*(p.on?(mv?14:17):mv?7:2.2)));if(Math.abs(p.vx)<4)p.vx=0;
 p.buf-=dt;p.coy-=dt;if(p.buf>0&&p.coy>0&&an&&!p.hocke){p.hocke=.001;p.buf=0}
 if(p.hocke){const lf=mv||(Math.abs(p.vx)>150?sgn(p.vx):0);p.hocke+=dt;if(!an)p.hocke=0;else if(lf||p.hocke>.05){p.vy=-1230;p.on=false;p.imLauf=lf;p.ziel=lf?sprungZiel(lf):0;if(lf)p.vx=p.ziel||lf*Math.max(490,Math.abs(p.vx));p.coy=0;p.hocke=0;p.flug=0;ton('sprung');rauch(p.x,p.y,3,'9a8668',0,.7)}}
 p.flug+=dt;if(!keys.j&&!p.ziel&&p.flug>.10&&p.vy<-420&&!p.dead&&!p.boing)p.vy=lerp(p.vy,-420,1-Math.exp(-dt*16));if(p.vy>0)p.boing=0;
 p.vy=Math.min(p.vy+2600*dt,1400);const rechts=arena?arena+VW*.5-50:L.len*U,links=arena?arena-VW*.5+50:50;let nx=clamp(p.x+p.vx*dt,links,rechts),ny=p.y+p.vy*dt;const was=p.on;p.on=false;let auf=null;const ks=kaesten(p.x);
 if(!p.loch)for(const b of ks){if(b.ew)continue;if(ny>b.top+8&&ny-150<b.bot&&p.y>b.top+8){const rein=nx+26>b.x0&&p.x+26<=b.x0+3?1:nx-26<b.x1&&p.x-26>=b.x1-3?-1:0;if(rein){if(ny<b.top+40&&p.vy>-500&&mv==rein){ny=b.top;p.vy=Math.min(p.vy,0);nx+=rein*4;continue}nx=rein>0?b.x0-26:b.x1+26;p.vx=0;p.ziel=0}}}
 for(const b of ks)if(nx+18>b.x0&&nx-18<b.x1&&p.vy>=0&&p.y<=b.top+(b.last?26:10)&&ny>=b.top-(b.last&&was?14:0)&&!p.loch){if(!auf||b.top<auf.top)auf=b}
 if(auf){ny=auf.top;p.on=true;if(auf.last)nx+=auf.last.dx||0}
 if(!p.on&&!p.loch){const q=brueckeY(nx);if(q&&p.vy>=0&&p.y<=q.y+26&&ny>=q.y-(was?30:0)){ny=q.y;p.on=true;const b=q.b.B[q.i];M.Body.applyForce(b,b.position,{x:0,y:b.mass*(was?.0065:.02)})}}
 if(p.on){if(!was&&p.vy>420){p.land=.2;p.hart=clamp(p.vy/1100,.4,1);ton('land');rauch(nx,ny,3,'9a8668',0,.7)}p.vy=0;p.coy=.13;p.sy=ny}
 p.x=nx;p.y=ny;if(p.y>GY+420&&!p.dead){if(L.wasser)for(let i=0;i<20;i++)tl({k:'f',x:p.x+rnd(-30,30),y:GY+130,vx:rnd(-200,200),vy:rnd(-800,-200),r:8,t:rnd(.4,.9),c:'bff0e8'});stirb(true)}
 if(p.on){const o=p.ph;p.ph+=Math.abs(p.vx)*dt/340;if((o*2|0)!=(p.ph*2|0)&&Math.abs(p.vx)>120)ton('schritt',.9)}
 // Auf Köpfe springen
 if(p.vy>150&&!p.dead)for(const z of Z)if(!z.tot&&!z.b&&!(z.rise>0)&&Math.abs(z.x-p.x)<62){const k=z.y-z.fl-hoch(z);if(p.y>k-6&&p.y<k+70){p.vy=-880;p.boing=1;p.flug=0;p.inv=Math.max(p.inv,.25);treffer(z,6,p.d,false);ton('matsch',1);break}}
 for(const k of['cool','inv','land','hurt'])p[k]=Math.max(0,p[k]-dt);p.fire+=dt;if(p.dead)p.dead+=dt;
 if(an){if(keys.f)schuss();if(keys.w){keys.w=0;flasche()}if(p.mag<8){p.rel-=dt;if(p.rel<=0){p.mag++;p.rel=p.mag<3?.10:.17;ton('laden',.8)}}}}

// ---------- Zombies ----------
function zombie(k,x,wie,opt={}){const t=ZT[k],arten=L.arten[k]||L.arten.a,m=opt.m||pick(arten),v=t.v*rnd(.85,1.2)*(1+nr*.035),z={k,m,x,y:grund(x),vy:0,d:x>p.x?-1:1,st:'geh',t:0,ph:rnd(0,1),hp:t.hp,v,gr:(t.gr||1)*rnd(.95,1.05),hurt:0,kx:0,rise:0,snd:rnd(.3,2),fl:0,auf:1,vx0:0,cd:rnd(.8,1.8),...opt};
 if(z.y>9e3&&k!='h'){let b=null,bd=1e9;for(const q of L.T){const c=clamp(x,q.x0+40,q.x1-40),e=Math.abs(c-x)+(c<p.x-60&&x>p.x?4e3:0);if(e<bd){bd=e;b=q;z.x=c}}z.y=b.top}if(z.y>9e3)z.y=GY;if(k!='h')for(const d of D){const b=DING[d.k].b[0];if(b&&b[2]>2.2&&!DING[d.k].ew&&z.x>d.x+b[0]*U-40&&z.x<d.x+b[1]*U+40&&x>p.x)z.x=d.x+b[1]*U+rnd(60,160)}
 if(wie=='g'){z.rise=1;ton('erde',.5,1.3,x);rauch(z.x,z.y,7,'8a7050',0,1.2)}if(wie=='f'){z.y-=3.3*U;z.vy=-120;z.auf=0;ton('glas',.8,1,x);for(let i=0;i<14;i++)tl({k:'f',x:z.x,y:z.y-120,vx:rnd(-260,260),vy:rnd(-300,60),r:6,t:rnd(.4,.9),c:'d8f0ff'})}if(k=='h')z.fl=rnd(50,110);Z.push(z);return z}
function welle(w){for(const s of w.slice(1)){const m=/^([a-z])(-?[\d.]+)([rlgfo])$/.exec(s);if(!m)continue;const d=+m[2],wie=m[3],r=wie=='r';let x=p.x+d*U;if(r)x=Math.max(cam+VW+90,x)+rnd(0,70);if(wie=='l')x=cam-90;if(wie=='o'){const k=kaesten(x,600).filter(b=>b.ew&&b.top<GY-3*U&&b.x0<x+U&&b.x1>x-U).sort((a,b)=>b.top-a.top)[0];if(k){const z=zombie(m[1],clamp(x,k.x0+60,k.x1-60),'r');z.y=k.top;z.oben=k}continue}zombie(m[1],x,wie)}if(wave>2){let n=(Math.random()<.75)+(Math.random()<.30+nr*.09)+(wave>12&&Math.random()<.35);while(n--)zombie(pick(nr>2?['a','a','b','k']:['a','a','b']),cam+VW+rnd(200,620),'r')}}
function kopfFrei(z,dx){const x=z.x+dx;if(z.oben&&z.y<z.oben.top+40)return x>z.oben.x0+20&&x<z.oben.x1-20;if(grund(x)>9e3)return false;for(const d of D){const b=DING[d.k].b[0];if(b&&b[2]>2.2&&!DING[d.k].ew&&d.y<=z.y+40&&x>d.x+b[0]*U-20&&x<d.x+b[1]*U+20&&!(z.x>d.x+b[0]*U-15&&z.x<d.x+b[1]*U+15))return false}return true}
function zSchritt(z,dt){const t=ZT[z.k];z.t+=dt;z.hurt=Math.max(0,z.hurt-dt);z.un=(z.un||0)-dt;z.lft=(z.lft||0)-dt;if(z.kp)return;
 const kx=z.kx*dt;if(z.tot||z.k=='h'||kopfFrei(z,kx+sgn(kx)*24)||z.y<grundY(z.x)-30)z.x+=kx;z.kx*=Math.exp(-dt*(z.lft>0?1.5:6));
 let boden=grund(z.x);if(!z.tot||z.t<.3)for(const b of kaesten(z.x,120))if(!b.fest&&!b.last&&z.x>b.x0-10&&z.x<b.x1+10&&b.top<boden&&(!b.ew||z.y<=b.top+8))boden=b.top;
 const q=brueckeY(z.x);if(q&&q.y<boden)boden=q.y;
 if(z.y>boden+2&&z.y<boden+2.2*U){z.y=Math.max(boden,z.y-260*dt);z.kl=1;z.vy=0;z.auf=1}else{z.kl=0;if(z.y<boden){z.vy+=2400*dt;z.y=Math.min(boden,z.y+z.vy*dt);z.auf=z.y>=boden;if(z.auf&&z.vy>500)rauch(z.x,z.y,4,'8a7a60',0,.9)}else{z.vy=0;z.auf=1}}
 if(z.y>GY+430&&!z.tot){z.tot=1;z.t=9;kills++;if(z.b)sieg();return}
 if(z.tot)return;if(z.rise>0){z.rise-=dt*1.05;return}if(z.b)return bossSchritt(z,dt);
 const dx=p.x-z.x,ad=Math.abs(dx);z.snd-=dt;if(z.snd<0&&ad<VW*.7){z.snd=rnd(2.5,7);ton(z.k=='h'||z.k=='k'?'kreisch':'stoehn',clamp(.5-ad/2600,.06,.42),z.k=='c'?.7:1,z.x)}
 let v=0;if(z.st=='geh'){z.d=dx>0?1:-1;v=z.v*(z.kl?.5:1)*(z.hurt>0?.15:1);
  if(z.k=='s'&&ad<640&&ad>210){v*=.12;z.cd-=dt;if(z.cd<0&&z.x>cam-30&&z.x<cam+VW+30){z.cd=rnd(1.9,2.9);z.st='spuck';z.t=0;z.hat=0}}
  if(z.k=='h'){z.cd-=dt;z.fl=lerp(z.fl,(ad<330?0:70)+Math.sin(T*2.2+z.ph*9)*16,1-Math.exp(-dt*3));if(z.cd<0&&ad<700){z.cd=rnd(2,3.4);z.sch=.5;ton('kreisch',.5,1,z.x)}if((z.sch=(z.sch||0)-dt)>0)v*=4.2;z.y=lerp(z.y,Math.min(boden<9e3?boden:1e9,p.y+20),1-Math.exp(-dt*3))}
  if((z.k=='k'||z.k=='b')&&z.auf){const wand=!kopfFrei(z,z.d*70);if(z.k=='k'&&ad<330&&ad>140&&(z.cd-=dt)<0){z.vy=-720;z.y-=4;z.auf=0;z.hop=z.d*430;z.cd=rnd(1,2)}else if(wand&&grund(z.x+z.d*430)<9e3){z.vy=-900;z.y-=4;z.auf=0;z.hop=z.d*560}}
  if(!z.auf&&z.hop){z.x+=z.hop*dt;v=0}else{if(z.auf)z.hop=0;if(!p.dead||ad>140){const s=z.d*v*dt;if(z.k=='h'||kopfFrei(z,s+z.d*26)||brueckeY(z.x+s+z.d*26))z.x+=s;else v=0}}z.ph+=Math.max(v,z.hop?160:0)*dt/(z.k=='c'?265*z.gr:z.k=='k'?170:220);z.vx0=z.d*v;
  if(ad<t.rad*z.gr&&Math.abs(p.y-(z.y-z.fl))<150&&!p.dead){z.st='att';z.t=0;z.hat=0}}
 else if(z.st=='spuck'){if(z.t>.45&&!z.hat){z.hat=1;gift(z.x+z.d*50,z.y-hoch(z)*.84,p.x+p.vx*.35,p.y-90);ton('spuck',.8,1,z.x)}if(z.t>.95)z.st='geh'}
 else{const q=z.t/t.at;if(q>.34&&!z.hat){z.hat=1;if((p.x-z.x)*z.d<t.rad*1.28*z.gr&&(p.x-z.x)*z.d>-36&&Math.abs(p.y-(z.y-z.fl))<125)aua(t.dmg,z.d)}if(q>.85)z.st='geh'}
 for(const o of Z)if(o!==z&&!o.tot&&Math.abs(o.x-z.x)<44&&o.k!='h'){const s=(z.x-o.x||rnd(-1,1))>0?1:-1;if(kopfFrei(z,s*12))z.x+=s*26*dt}}
function gift(x,y,zx,zy,hoch_=.9){const t=hoch_+Math.abs(zx-x)/2200,g=1500;X.push({k:'gift',x,y,vx:(zx-x)/t,vy:(zy-y-g*t*t/2)/t,g,t:4})}

// ---------- Endgegner ----------
function bossStart(){arena=L.len*U-VW*.5+20;if(arena-VW/2>p.x-60)arena=p.x+VW*.5-90;const[art,m,name,hp]=L.boss,B={schlachter:{k:'c',gr:1.42,v:95},witwe:{k:'h',gr:1.2,v:130},giftmischer:{k:'s',gr:1.5,v:90},furie:{k:'b',gr:1.42,v:150},brueder:{k:'a',gr:1.34,v:120},erste:{k:'h',gr:1.62,v:120}}[art],n=art=='brueder'?2:1;
 for(let i=0;i<n;i++){const z=zombie(B.k,cam+VW+130+i*240,'r',{m,b:1,art,hp:hp/n,max:hp/n,gr:B.gr,v:B.v,st:'komm',cd:1.6+i*1.3,ruf:3,ix:i});z.y=grundY(arena);z.fl=B.k=='h'?90:0;if(!i)boss=z}boss.n=n;
 $('bossN').textContent=name;$('bossB').firstChild.style.transform='';$('boss').classList.remove('hide');gsap.fromTo('#boss',{y:-60,opacity:0},{y:0,opacity:1,duration:.6,ease:'back.out(1.6)'});gross(name,'Endgegner');Ton.musik('boss');ton('bruell',1);shake=18}
function schockwelle(x,y,d,c){X.push({k:'welle',x,y,vx:d*560,t:1.7,c:c||L.glut})}
function brocken(x){const y=grundY(x);X.push({k:'regen',x,y:y-1000,ziel:y,vy:0,warn:.95,t:5})}
function bossSchritt(z,dt){const dx=p.x-z.x,ad=Math.abs(dx),h=hoch(z),wut=1-z.hp/z.max,F=(a,b)=>lerp(a,b,wut);z.snd-=dt;if(z.snd<0){z.snd=rnd(3,6);ton('stoehn',.55,.6,z.x)}
 const l=arena-VW*.5+70,r=arena+VW*.5-70;const geh=(v,d=z.d)=>{const nx=clamp(z.x+d*v*dt,l,r);z.ph+=Math.abs(v)*dt/(265*z.gr*.8);z.x=nx};const hieb=()=>{if(ad<138*z.gr&&Math.abs(p.y-(z.y-z.fl))<170&&!p.dead){z.st='hieb';z.t=0;z.hat=0;return true}};
 if(z.ruf>0&&wut>(4-z.ruf)*.25){z.ruf--;const s=z.art;if(s=='brueder'){zombie('k',l,'l');zombie('k',r,'r')}else if(s=='witwe'||s=='erste'){for(const q of[-420,0,420])zombie(pick(['a','k']),clamp(p.x+q+rnd(-60,60),l,r),'g')}else{zombie('a',l-60,'l');zombie('b',r+60,'r');zombie('a',clamp(p.x+rnd(-300,300),l,r),'g')}ton('bruell',.9);shake=12}
 const neuSt=(s)=>{z.st=s;z.t=0;z.hat=0;z.n=0;z.hx=p.x};
 switch(z.st){
 case'komm':z.d=-1;geh(z.v*1.8,-1);if(z.x<arena+VW*.3){neuSt('geh')}break;
 case'geh':z.d=sgn(dx);geh(z.v*(z.hurt>0?.5:1)*F(1,1.35)*(z.art=='giftmischer'&&ad<420?-.7:1));if(z.k=='h')z.fl=lerp(z.fl,80+Math.sin(T*2)*22,1-Math.exp(-dt*3));if(z.art!='giftmischer'&&hieb())break;if((z.cd-=dt)<0){z.cd=F(2.3,1.2);const W={schlachter:['ramm','stampf'],witwe:['flug','ruf','flug'],giftmischer:['fass','salve','fass'],furie:['satz','satz','schrei'],brueder:z.ix?['stampf','ramm']:['fass','ramm'],erste:['flug','regen','stampf','ruf','salve']}[z.art];z.fol=((z.fol??-1)+1)%W.length;neuSt(W[z.fol]);ton('kreisch',.6,z.k=='h'?1:.5,z.x)}break;
 case'hieb':{if(z.t>.42&&!z.hat){z.hat=1;if((p.x-z.x)*z.d<175*z.gr&&(p.x-z.x)*z.d>-50&&Math.abs(p.y-(z.y-z.fl))<170)aua(18,z.d)}if(z.t>1)neuSt('geh');break}
 case'ramm':if(z.t<.6){z.d=sgn(dx);if(Math.random()<dt*20)rauch(z.x-z.d*40,z.y,1,'9a8668',0,1)}else if(z.t<F(1.7,2.0)){geh(F(640,820));if(Math.random()<dt*24)rauch(z.x-z.d*40,z.y,1,'9a8668',0,1.1);if(ad<95*z.gr&&p.y>z.y-h*.72)aua(18,z.d);if(z.x<=l+2||z.x>=r-2){shake=20;ton('wumm',.9);neuSt('benommen')}}else neuSt('geh');break;
 case'benommen':if(z.t>1.1)neuSt('geh');break;
 case'stampf':if(z.k=='h')z.fl=lerp(z.fl,z.t<.6?190:0,1-Math.exp(-dt*(z.t<.6?6:16)));if(z.t>.75&&!z.hat){z.hat=1;shake=24;ton('wumm',1);for(const d of[-1,1])schockwelle(z.x+d*60,z.y,d);rauch(z.x,z.y,8,'8a7860',0,1.8);stoss(z.x,z.y,700,40)}if(z.t>1.25){if(wut>.5&&!z.n&&z.art!='furie'){z.n=1;z.t=.25;z.hat=0}else neuSt('geh')}break;
 case'flug':if(z.t<.6){z.d=sgn(dx);z.fl=lerp(z.fl,20,1-Math.exp(-dt*7));z.un=.05}else if(z.t<1.7){geh(F(880,1120));if(ad<85*z.gr&&p.y>z.y-z.fl-h*.8)aua(16,z.d);if(Math.random()<dt*40)tl({k:'s',x:z.x-z.d*40,y:z.y-z.fl-h*rnd(.2,.8),vx:-z.d*60,vy:0,r:50,t:.5,l:.5,c:'2a3040',f:3,a:0,va:1});if(z.x<=l+2||z.x>=r-2)neuSt('geh')}else neuSt('geh');break;
 case'ruf':z.fl=lerp(z.fl,160,1-Math.exp(-dt*4));if(z.t>.8&&!z.hat){z.hat=1;const n=Z.filter(q=>!q.tot&&!q.b).length;for(let i=0;i<3-Math.min(n,3);i++)zombie(pick(['a','k']),clamp(p.x+(i-1)*300+rnd(-50,50),l,r),'g')}if(z.t>1.3)neuSt('geh');break;
 case'fass':z.d=sgn(dx);if(z.t>.5+z.n*.45&&z.n<(wut>.5?3:2)){z.n++;rolle(z.x+z.d*80,z.y-h*.7,z.d*rnd(5.5,8),-rnd(4,9),z.art=='giftmischer');ton('wurf',1)}if(z.t>1.7)neuSt('geh');break;
 case'salve':z.d=sgn(dx);if(z.t>.45+z.n*.2&&z.n<(wut>.5?6:4)){z.n++;gift(z.x+z.d*60,z.y-z.fl-h*.8,p.x+(z.n-2.5)*150,p.y-60,.8);ton('spuck',.7)}if(z.t>1.9)neuSt('geh');break;
 case'satz':if(z.t<.5)z.d=sgn(dx);else if(!z.hat){z.hat=1;z.vy=-1250;z.y-=5;z.sx=(clamp(p.x+p.vx*.3,l,r)-z.x)/1.04}else if(z.hat==1){z.x=clamp(z.x+z.sx*dt,l,r);if(z.t>.7&&z.auf){z.hat=2;z.t=1.6;shake=22;ton('wumm',1);schockwelle(z.x-50,z.y,-1);schockwelle(z.x+50,z.y,1);if(ad<130&&p.on)aua(18,sgn(p.x-z.x))}}else if(z.t>F(2.2,1.9))neuSt('geh');break;
 case'schrei':z.d=sgn(dx);if(z.t>.5&&!z.hat){z.hat=1;ton('kreisch',1,.8);ton('bruell',.8,1.5);shake=16;tl({k:'r',x:z.x,y:z.y-h*.8,t:.7,l:.7,r:800,c:'ffc0e0'});p.vx=sgn(p.x-z.x)*760;p.ziel=0;zombie('k',l,'l');zombie('k',r,'r')}if(z.t>1.3)neuSt('geh');break;
 case'regen':z.fl=lerp(z.fl,210,1-Math.exp(-dt*4));if(z.t>.5+z.n*.28&&z.n<(wut>.5?9:6)){z.n++;brocken(clamp(p.x+rnd(-380,380)*(z.n%3?1:0),l,r))}if(z.t>3)neuSt('geh');break}}
function rolle(x,y,vx,vy,g){const b=MB.circle(x,y,46,{restitution:.35,friction:.25,frictionAir:.001,density:.003,collisionFilter:{group:-2,category:2,mask:1}});M.Body.setVelocity(b,{x:vx,y:vy});b.gift=g;b.t=7;MC.add(eng.world,b);rollen.push(b)}
function sieg(){slow=.3;hitstop=.1;shake=28;for(const z of[...Z])if(!z.tot)tod(z,1,true,2);X=[];for(const r of rollen)MC.remove(eng.world,r);rollen=[];blitz=1.5;Ton.musik(null);gsap.to('#boss',{opacity:0,duration:.5,onComplete(){$('boss').classList.add('hide');$('boss').style.opacity=1}});nach(1.1,()=>{slow=1;ton('sieg',1);gross('Geschafft',L.name)});nach(4.2,levelEnde)}

// ---------- Ablauf ----------
let rest=0,uhr=[];const nach=(t,f)=>uhr.push({t,f}); // Zeitschalter in Spielzeit, damit Pause nichts verschluckt

function schritt(dt){T+=dt;zeit+=dt;if(uhr.length){const e=dt/Math.max(slow,.1);for(const u of[...uhr])if((u.t-=e)<=0){uhr.splice(uhr.indexOf(u),1);u.f();if(state!='play')return}}const an=!p.dead;halle=Math.max(0,halle-dt);
 // Matter in festen Schritten
 rest=Math.min(rest+dt*1000,50);while(rest>=16.6){rest-=16.666;for(const l of lasten){l.px=l.b.position.x;M.Body.applyForce(l.b,l.b.position,{x:0,y:-l.b.mass*eng.gravity.scale*.80})}M.Engine.update(eng,16.666);for(const l of lasten){const th=Math.atan2(l.b.position.x-l.a.x,l.b.position.y-l.a.y);if(Math.abs(th)<.1&&Math.abs(l.b.velocity.x)>.5){const ve=Math.sqrt(2*eng.gravity.scale*.2*277.7*l.l*(1-Math.cos(l.w))),v=l.b.velocity.x;M.Body.setVelocity(l.b,{x:lerp(v,sgn(v)*ve,.2),y:l.b.velocity.y})}M.Body.setAngle(l.b,0);l.ddx=(l.ddx||0)+l.b.position.x-l.px}}
 for(const l of lasten){l.dx=l.ddx||0;l.ddx=0}for(const l of leitern)if(l.ab>0&&(l.ab-=dt)<=0)leiterBricht(l);
 robSchritt(dt,an);comboT-=dt;if(comboT<=0)combo=0;
 const LW=L.wellen;while(wave<LW.length&&p.x>LW[wave][0]*U){welle(LW[wave]);wave++}
 if(!boss&&p.x>L.arena*U&&an)bossStart();
 for(const r of L.rolle){if(p.x>r[0]*U&&!r.an)r.an={n:r[1],t:.2};if(r.an&&r.an.n>0&&(r.an.t-=dt)<0){r.an.t=rnd(1.3,1.9);r.an.n--;rolle(cam+VW+80,GY-160,-rnd(6,7.5),0)}}
 // Zug fährt an
 if(L.zug){const z=L.zug*U,ziel=p.x>z+200?1500:0;bgv=lerp(bgv,ziel,1-Math.exp(-dt*.7));bgx+=bgv*dt;if(ziel&&!L.huped){L.huped=1;ton('hupe',.9);sag('Der Zug fährt an. Oben bleiben!')}if(bgv>300&&Math.random()<dt*.16)ton('zug',.35)}
 if(L.regen&&Math.random()<dt*.07){blitz=.9;setTimeout(()=>ton('donner',.7),rnd(200,900))}
 if(L.regen&&!boss&&Math.random()<dt*.05)ton('glocke',.22,.9);
 for(const z of Z)zSchritt(z,dt);for(const z of Z)if(z.tot&&z.t>(z.b?9:5.5)&&z.kp)MC.remove(eng.world,z.kp);Z=Z.filter(z=>!(z.tot&&z.t>(z.b?9:5.5))&&z.x>cam-2600);
 // Geschosse und Gefahren
 for(const q of X){q.t-=dt;if(q.k=='gift'){q.vy+=q.g*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;if(Math.random()<dt*30)tl({k:'f',x:q.x,y:q.y,vx:0,vy:0,r:5,t:.3,c:'b4ff3a'});const g=grund(q.x);let tr=q.y>g;if(Math.abs(q.x-p.x)<46&&q.y>p.y-250&&q.y<p.y&&!p.dead){aua(11,sgn(q.vx));tr=true}if(tr){q.t=0;ton('matsch',.5,1.4,q.x);rauch(q.x,Math.min(q.y,g),5,'7a9a2a',0,1);funken(q.x,Math.min(q.y,g),8,0,.7,'c8ff5a')}}
  else if(q.k=='welle'){q.x+=q.vx*dt;const g=grund(q.x);if(g>9e3||q.x<cam-100||q.x>cam+VW+100)q.t=0;else{q.y=g;if(Math.random()<dt*50)flammen(q.x,q.y,1,1.1,L.glut=='5aa0ff'?2:0);if(Math.abs(q.x-p.x)<42&&p.y>q.y-70)aua(14,sgn(q.vx))}}
  else if(q.k=='regen'){q.warn-=dt;if(q.warn<0){q.vy+=2600*dt;q.y+=q.vy*dt;if(Math.random()<dt*40)flammen(q.x,q.y,1,1);if(q.y>q.ziel){q.t=0;knallKlein(q.x,q.ziel)}}}}X=X.filter(q=>q.t>0);
 for(const r of[...rollen]){r.t-=dt;const x=r.position.x,y=r.position.y;if(Math.abs(x-p.x)<74&&y>p.y-240&&y<p.y+20&&!p.dead){if(r.gift)rollKnall(r);else{aua(14,sgn(r.velocity.x));}}else if(r.t<0||y>GY+500||x<cam-300){if(r.gift&&r.t<0)rollKnall(r);else{rollen.splice(rollen.indexOf(r),1);MC.remove(eng.world,r)}}}
 // Dinge
 for(const d of D){if(d.fall){d.vy=(d.vy||0)+2200*dt;d.y+=d.vy*dt;let g=grundY(d.x+40);for(const e of D)if(e!==d&&DING[e.k].b.length&&!DING[e.k].ew&&Math.abs(e.x-d.x)<130&&e.y>d.y-20){const t=e.y-DING[e.k].b[0][2]*U;if(t<g&&t>=d.y-40)g=t}if(d.y>=g){d.y=g;d.fall=0;d.vy=0;ton('holz',.4);if(d.mb)d.mb.forEach(b=>M.Body.setPosition(b,{x:b.position.x,y:d.y-.45*U}))}}
  if(d.k=='kreuzstein'){if(!d.an&&p.x>d.x-10&&!p.dead){d.an=1;if(d.x>(cp||0)){cp=d.x;ton('speicher',.9);sag('Gespeichert');p.hp=Math.min(100,p.hp+25);p.mag=8;funken(d.x+70,d.y-190,22,0);tl({k:'e',x:d.x+70,y:d.y-180,t:.5,l:.5,r:240,c:'ffd890'})}}if(d.an&&Math.abs(d.x-p.x)<VW&&Math.random()<dt*14)flammen(d.x+pick([11,30,111,130]),d.y-28,1,.42)}}
 for(const i of items){i.t+=dt;const mag=i.k=='kreuz'?74:64;if(!p.dead&&Math.abs(i.x-p.x)<mag&&i.y-30<p.y+40&&i.y-30>p.y-290){i.weg=1;if(i.k=='kreuz'){kreuze++;score+=10;ton('kreuz',.8,1+Math.min(kreuze%50,40)*.006);funken(i.x,i.y-30,4,0,.5,'ffffff');if(kreuze%50==0){lives++;ton('leben');gross('Extraleben','50 Silberkreuze')}}else{ton('beute');score+=25;if(i.k=='med'){p.hp=Math.min(100,p.hp+40);sag('Verbandskasten')}else if(i.k=='patronen'){p.brand=10;p.mag=8;sag('Brandmunition')}else{p.wasser=Math.min(5,p.wasser+2);sag('Weihwasser')}}}}items=items.filter(i=>!i.weg);
 for(const q of P){q.t-=dt;q.x+=(q.vx||0)*dt;q.y+=(q.vy||0)*dt;if(q.va)q.a+=q.va*dt;if(q.k=='b'){q.vy+=1500*dt;if(q.vy>0&&q.y>grund(q.x)+10){if(Math.random()<.14)fleck(q.x,rnd(10,26));q.t=0}}else if(q.k=='f')q.vy+=800*dt;else if(q.k=='s'||q.k=='n')q.vx*=Math.exp(-dt*2.5)}P=P.filter(q=>q.t>0);
 for(const b of[...bod]){b.t-=dt;const fl=b.art=='flasche';if(fl){const x=b.position.x,y=b.position.y;let tr=b.t<0||y>grund(x)-18||y>GY+400;for(const z of Z)if(!z.tot&&!(z.rise>.5)&&Math.abs(z.x-x)<55&&y>z.y-z.fl-hoch(z)&&y<z.y)tr=true;for(const k of kaesten(x,100))if(x>k.x0&&x<k.x1&&y>k.top-10&&y<k.bot)tr=true;if(tr){b.t=-1;segen(x,Math.min(y+10,grundY(x)))}}if(b.t<0||b.position.y>GY+520){MC.remove(eng.world,b);bod.splice(bod.indexOf(b),1)}}
 // Kamera
 const cx=arena?arena-VW*.5:clamp(p.x-VW*(p.d>0?.36:.52),0,L.len*U-VW);cam=lerp(cam,cx,1-Math.exp(-dt*(arena?2.4:3.8)));if(p.lt)p.sy=p.y;const sy=p.on||p.y>p.sy?p.y:p.sy,cy=clamp(GY-sy-1.0*U,-.35*U,6.4*U);camY=lerp(camY,p.loch?camY:cy>0?cy:Math.min(0,GY-sy),1-Math.exp(-dt*3.2));
 shake*=Math.exp(-dt*8);kick*=Math.exp(-dt*11);p.kick*=Math.exp(-dt*9);p.neig=lerp(p.neig,clamp((p.vx-(p.vxA||0))/dt/5200,-1,1)*p.d,1-Math.exp(-dt*10));p.vxA=p.vx;blitz*=Math.exp(-dt*13);hud()}
function knallKlein(x,y){ton('bumm',.6,1.3,x);shake=Math.max(shake,14);tl({k:'e',x,y:y-20,t:.3,l:.3,r:210,c:'ffb060'});flammen(x,y-10,9,1.5);funken(x,y-10,12,0,1);rauch(x,y-20,4,'2a2320',0,1.5);if(Math.abs(p.x-x)<95&&p.y>y-130)aua(15,sgn(p.x-x))}

// ---------- Anzeige ----------
let hudAlt='';function hud(){const s=[p.hp|0,p.mag,p.brand,score,lives,kreuze,p.wasser,halle>0].join();if(s===hudAlt)return;hudAlt=s;$('leben').firstElementChild.style.transform=`scaleX(${clamp(p.hp/100,0,1)})`;const a=$('mun');if(a.children.length!=8)a.innerHTML='<b></b>'.repeat(8);for(let i=0;i<8;i++)a.children[i].className=i<p.mag?(p.brand>0?'p':''):'x';$('punkte').textContent=score.toLocaleString('de-DE');$('zahl').innerHTML=`<i class="kz"></i>${kreuze}<i class="hz"></i>${lives}`;$('nW').textContent=p.wasser;$('bW').classList.toggle('leer',p.wasser<=0)}
function sag(t){const m=$('msg');m.textContent=t;gsap.killTweensOf(m);gsap.fromTo(m,{opacity:0,y:14},{opacity:1,y:0,duration:.24,ease:'power2.out'});gsap.to(m,{opacity:0,duration:.5,delay:1.7})}
function gross(t,u){const m=$('gross');m.innerHTML='';const a=document.createElement('small'),b=document.createElement('div');a.textContent=u||'';b.textContent=t;m.append(a,b);gsap.killTweensOf([m,a,b]);gsap.set(m,{opacity:1});gsap.fromTo(b,{scale:2.2,opacity:0},{scale:1,opacity:1,duration:.38,ease:'power4.out'});gsap.fromTo(a,{x:-40,opacity:0},{x:0,opacity:1,duration:.4,delay:.2});gsap.to(m,{opacity:0,duration:.5,delay:2})}

// ---------- Zeichnen ----------
const uvT=f=>[(f%4)*.25+.002,(f>>2)*.25+.002,(f%4)*.25+.248,(f>>2)*.25+.248],UV=[...Array(16)].map((_,i)=>uvT(i));
const te=(f,x,y,w,h,r,c,a)=>{const u=UV[f];GL.dreh(tp,x,y,w,h,r,c,a,u[0],u[1],u[2],u[3])},glueh=(x,y,r,c,a=1)=>te(0,x,y,r*2,r*2,0,typeof c=='string'?hx(c,a):c,ADD);
const voll=(x0,y0,x1,y1,x2,y2,x3,y3,c,c2)=>{const u=(UV[1][0]+UV[1][2])/2,v=(UV[1][1]+UV[1][3])/2;GL.ecke(tp,x0,y0,x1,y1,x2,y2,x3,y3,u,v,u,v,c,0,c2??c,0)};
const px=(s,x)=>VW/2+(x-cam-VW/2)*s,py=(s,y)=>HOR+s*(y-HOR+camY);
let TON=GL.WEISS,tonF=[1,1,1];
function ding(n,x,y,c=TON,s=1,a=0){n=DING[n]&&DING[n].im||n;const J=BI[n],t=cache[n];if(!t||!J)return;GL.bild(t,x+J.x*U*s,y-(J.h+J.u)*U*s,J.b*U*s,J.h*U*s,c,a)}
function fig(g,k,x,y,d,s=1,c=TON,a=0,r=0){const G=FIG[g],f=G&&G.f[k],t=cache['z_'+g];if(!f||!t)return;const[W,H]=G.b,q=K*s,l=f[4]*q,o=f[5]*q,w=f[6]*q,h=f[7]*q,u0=f[0]/W,v0=f[1]/H,u1=(f[0]+f[2])/W,v1=(f[1]+f[3])/H;
 if(!r){const x0=x+(d>0?l:-l),x1=x+(d>0?l+w:-l-w);GL.ecke(t,x0,y+o,x1,y+o,x1,y+o+h,x0,y+o+h,u0,v0,u1,v1,c,a)}
 else{const C=Math.cos(r),S=Math.sin(r),e=(X_,Y_)=>[x+X_*C-Y_*S,y+X_*S+Y_*C],L0=d>0?l:-l,L1=d>0?l+w:-l-w,A=e(L0,o),B=e(L1,o),E=e(L1,o+h),F=e(L0,o+h);GL.ecke(t,...A,...B,...E,...F,u0,v0,u1,v1,c,a)}}
const schat=(x,y,w,a=.5)=>te(0,x,y+5,w*2.6,w*.5,0,pk(0,0,0,a),0);
function lochMal(a,b,offen){const x0=a*U,x1=b*U,far=L.nahS?.62:.47,ns=1.72;if(px(1,x1)<-VW*.4||px(1,x0)>VW*1.4)return;const N=9,R=zuf((a*997|0)+3),l=[],r=[];for(let i=0;i<=N;i++){const s=lerp(far,ns,(i/N)**1.3);l.push([px(s,x0+(offen?0:(R()-.5)*26)),py(s,GY)]);r.push([px(s,x1+(R()-.5)*26),py(s,GY)])}
 const gl=L.glut,G=[parseInt(gl.slice(0,2),16)/255,parseInt(gl.slice(2,4),16)/255,parseInt(gl.slice(4,6),16)/255],F=(u,k)=>pk(.02+G[0]*k*u,.015+G[1]*k*u,.02+G[2]*k*u,1),st=L.wasser?.34:L.zug&&offen?.03:.5;for(let i=0;i<N;i++)voll(...l[i],...r[i],...r[i+1],...l[i+1],F(i/N,st),F((i+1)/N,st));
 const e=cache.erde,T1=pk(tonF[0]*.9,tonF[1]*.9,tonF[2]*.9,1),T0=pk(.0,.0,.0,0);
 {const[xa,ya]=l[0],[xb,yb]=r[0],w=(x1-x0)/U/3.4,an=(E,y)=>{let i=0;while(i<N-1&&E[i+1][1]<y)i++;return lerp(E[i][0],E[i+1][0],clamp((y-E[i][1])/(E[i+1][1]-E[i][1]),0,1))};let La=xa,Ra=xb,ho=150*far;for(let j=0;j<4;j++){const y0=ya+ho*j/4,y1=ya+ho*(j+1)/4,Lb=Math.max(xa,an(l,y1)),Rb=Math.min(xb,an(r,y1));if(Lb>=Rb)break;const q=pk(tonF[0]*.9,tonF[1]*.9,tonF[2]*.9,1-j/4),q2=pk(tonF[0]*.9,tonF[1]*.9,tonF[2]*.9,1-(j+1)/4);GL.ecke(e,La,y0,Ra,y0,Rb,y1,Lb,y1,0,j/4,w,(j+1)/4,q,0,q2,0);La=Lb;Ra=Rb}}
 const wand=(E,nach)=>{for(let i=0;i<N;i++){const[xa,ya]=E[i],[xb,yb]=E[i+1],ha=(ya-HOR)*.78,hb=(yb-HOR)*.78;GL.ecke(e,xa,ya,xb,yb,xb,yb+hb,xa,ya+ha,i*.22,0,i*.22+.22,1,T1,0,T0,0)}};
 const m=cam+VW/2;if(x0<m&&!offen)wandK(l,r,1,e,T1,T0,N);if(x1>m)wandK(r,l,-1,e,T1,T0,N);
 if(L.wasser){const yw=py(1,GY+118);for(let i=0;i<9;i++){const s=.6+i*.12,y=HOR+(yw-HOR)*s,xa=px(s,x0+30),xb=px(s,x1-30);if(y>VH+20)break;voll(xa,y,xb,y,xb,y+9*s,xa,y+9*s,pk(.30,.55,.50,.16+.12*Math.sin(T*1.7+i*2)))}}
 else if(!offen){glueh((l[5][0]+r[5][0])/2,py(1,GY+120),(r[5][0]-l[5][0])*.75,gl,.35+.08*Math.sin(T*3+a))}
 // helle Bruchkante
 if(!offen)for(const E of[l,r])for(let i=0;i<N;i++){const[xa,ya]=E[i],[xb,yb]=E[i+1];voll(xa-2,ya,xa+2,ya,xb+3,yb,xb-3,yb,pk(tonF[0]*.75,tonF[1]*.68,tonF[2]*.6,.55))}}
// Innenwand eines Lochs, auf den Ausschnitt des Lochs begrenzt
function wandK(E,O,d,e,T1,T0,N){for(let i=0;i<N;i++){const[xa,ya]=E[i],[xb,yb]=E[i+1],g=(x,o)=>d>0?Math.min(x,o):Math.max(x,o),h=(yb-HOR)*.9,w=(ya-HOR)*.34;const xc=g(xa+d*w,O[i][0]),xd=g(xb+d*(yb-HOR)*.34,O[i+1][0]);GL.ecke(e,xa,ya,xc,ya,xd,yb,xb,yb,0,i*.3,.5,i*.3+.3,T1,0,T1,0);voll(xa,ya,xc,ya,xd,yb,xb,yb,pk(0,0,0,.28+.03*i))}}
function dachMal([a,b,h],i){const x0=a*U,x1=b*U,y=GY-h*U,zug=L.dach=='zugwagen',hi=zug?.86:.80,vo=1.12;if(px(1.1,x1)<-200||px(1.1,x0)>VW+200)return;const c=TON,A=[px(hi,x0),py(hi,y)],B=[px(hi,x1),py(hi,y)],C=[px(vo,x1),py(vo,y)],E=[px(vo,x0),py(vo,y)],u=(b-a)/6.8,n=cache[L.dach],J=BI[L.dach];
 // Stirnseiten in den Lücken
 const tiefe=VH+200,dk=pk(tonF[0]*.20,tonF[1]*.17,tonF[2]*.20,1),sw=pk(.01,.01,.02,1);if(E[0]>A[0])voll(A[0],A[1],E[0],E[1],E[0],tiefe,A[0],tiefe,dk,sw);if(C[0]<B[0])voll(C[0],C[1],B[0],B[1],B[0],tiefe,C[0],tiefe,dk,sw);
 GL.ecke(cache.dachflaeche,...A,...B,...C,...E,0,0,u,1,zug?pk(tonF[0]*.95,tonF[1]*.9,tonF[2]*.72,1):c,0);
 const br=C[0]-E[0],hh=J.h*U*vo,w=zug?1:(b-a)/6;GL.ecke(n,E[0],E[1],C[0],C[1],C[0],C[1]+hh,E[0],E[1]+hh,0,zug?.10:0,w,1,zug?c:GL.WEISS,zug?0:pk(.03,.02,.05,0));if(!zug)voll(E[0],C[1]+180,C[0],C[1]+180,C[0],C[1]+hh,E[0],C[1]+hh,pk(0,0,0,0),pk(.02,.01,.05,.9))}
function malRob(){const x=p.x-cam,y=p.y+camY;let c=TON;if(!p.loch)schat(x,(p.on?p.y:bodenUnter(p.x,p.y))+camY,p.on?66:46,.6);if(p.inv>0&&!p.dead&&!p.hurt&&(T*16|0)%2)c=pk(tonF[0],tonF[1],tonF[2],.45);const fl=p.hurt>0?pk(.5,0,0,0):halle>0?pk(.16+.1*Math.sin(T*14),.10,.02,0):0;
 if(p.dead&&!p.loch){fig('rob','d'+clamp(p.dead/.13|0,0,4),x+p.d*40,y,p.d,1,c);return}
 if(p.lt){const k=p.kt||0,i=[2,3,4,5,4,3][(k*1.5|0)%6],s=Math.sin(k*3.14)*4,sch=p.fire>=.025&&p.fire<.46;fig('rob','Lr'+i,x+s*.6,y+4,(k|0)%2?1:-1,1,c);fig('rob',sch?(p.fire<.15?'F1':p.fire<.3?'F2':'F4'):'Ut',x+s,y-4+Math.abs(s),p.d,1,c,fl,-p.d*.06);return}
 const v=Math.abs(p.vx),lauf=v>38,rueck=p.vx*p.d<-30,f=p.fire;let n,ein=0;if(p.hocke)n='c1';else if(!p.on)n=p.imLauf&&p.flug<.03&&p.vy<0?'c0':p.vy<-800?'t':p.vy<-250?'j1':p.vy<260?'ja':'j2';else if(p.land>.15&&p.hart>.55&&!lauf)n='c1';else if(p.land>(lauf?.15:.05))n='c0';else if(lauf){let i=(p.ph*16)|0;i=((rueck?15-i%16:i)%16+16)%16;n='r'+i}else{n=f<.30?'brace':'stand';ein=(1-Math.cos(T*2.3))*2.6}
 const m=(FIG.lo['L'+n]||0)*U*.9926,sch=f>=.025&&f<.46,sq=1-ein/290;{const G=FIG.rob.f['L'+n],W=FIG.rob.b,q=K;if(G){const l=G[4]*q,o=G[5]*q*sq,w=G[6]*q,h=G[7]*q*sq,x0=x+(p.d>0?l:-l),x1=x+(p.d>0?l+w:-l-w);GL.ecke(cache.z_rob,x0,y+o,x1,y+o,x1,y+o+h,x0,y+o+h,G[0]/W[0],G[1]/W[1],(G[0]+G[2])/W[0],(G[1]+G[3])/W[1],c,fl)}}
 const hy=-148-m,st=p.kick*(f<.5?1:0),w=p.d*((lauf?Math.sin(p.ph*12.566+.5)*.016:Math.sin(T*1.15)*.022)+p.neig*.07-st*.115),o=sch?(f<.085?'F0':f<.15?'F1':f<.22?'F2':f<.34?'F3':'F4'):'U'+n,ox=x-p.d*st*9,oy=y+ein*.52+hy,ly=-hy-(sch?m:0);fig('rob',o,ox-Math.sin(w)*ly,oy+Math.cos(w)*ly,p.d,1,c,fl,w||1e-6)}
function bodenUnter(x,y){let b=grund(x);if(b>9e3)b=GY+400;const q=brueckeY(x);if(q)b=q.y;for(const k of kaesten(x,60))if(x>k.x0&&x<k.x1&&k.top>=y-4&&k.top<b)b=k.top;return b}
function malZ(z){const x=z.x-cam;if(x<-320||x>VW+320)return;const s=z.gr,y=z.y+camY,rot=z.art=='erste'||z.b&&z.hp<z.max*.3,h=z.hurt>.06,a=h?pk(.55,.35,.3,0):rot&&!z.tot?pk(.16+.08*Math.sin(T*8),0,0,0):z.k=='c'&&!z.b?pk(.03,0,0,0):0;let c=TON;
 if(z.k=='s'&&!z.b)c=pk(tonF[0]*.82,tonF[1]*1,tonF[2]*.6,1);if(z.art=='erste')c=pk(1,.62,.55,1);if(z.art=='giftmischer')c=pk(.85,1,.62,1);
 if(z.tot){const al=clamp(((z.b?8:5.5)-z.t)/1.2,0,1),q=pk(tonF[0],tonF[1],tonF[2],al);if(z.kp){const b=z.kp,k=b.angle,l=z.hh/2;fig(z.m,'d1',b.position.x-cam-Math.sin(k)*l,b.position.y+camY+Math.cos(k)*l,z.d,s,q,0,k||1e-6);return}const i=clamp(z.t/(z.k=='c'||z.b?.17:.10)|0,0,4);schat(x,y,90*s,.4*al);fig(z.m,'d'+i,x,y,z.d,s,q);return}
 if(z.rise>0){const r=z.rise*hoch(z)*1.05,f=FIG[z.m].f['w'+((T*7|0)%8)],G=FIG[z.m].b,q=K*s,o=f[5]*q+r,H=f[7]*q,vis=clamp(-o/H,0,1),l=f[4]*q,w=f[6]*q,x0=x+(z.d>0?l:-l)+rnd(-2,2),x1=x0+(z.d>0?w:-w);if(vis>0)GL.ecke(cache['z_'+z.m],x0,y+o,x1,y+o,x1,y+2,x0,y+2,f[0]/G[0],f[1]/G[1],(f[0]+f[2])/G[0],(f[1]+f[3]*vis)/G[1],c,0);te(3,x,y+4,190,44,0,pk(.16,.11,.08,.95),0);if(Math.random()<.2)rauch(z.x+rnd(-30,30),z.y,1,'8a7050',0,.7);return}
 if(z.k!='h')schat(x,y,62*s,.55);else{schat(x,bodenUnter(z.x,z.y)+camY,54*s,.35)}let f;const at=z.b?1:ZT[z.k].at,A=z.st=='att'||z.st=='hieb'||z.st=='spuck'||z.st=='stampf'||z.st=='fass'||z.st=='salve'||z.st=='ruf'||z.st=='regen'||z.st=='schrei';
 if(A){const q=(z.t%1.1)/at;f='a'+(q<.28?0:q<.44?1:q<.62?2:3)}else if(z.st=='satz'&&!z.auf)f='a0';else if(z.st=='benommen')f='a3';else f='w'+(((z.ph*12)|0)%12+12)%12;const r=z.st=='ramm'||z.st=='flug'&&z.t>.5?z.d*.16:z.k=='h'?Math.sin(T*2+z.ph*9)*.04:0;
 if(z.k=='h')glueh(x,y-z.fl-hoch(z)*.5,150*s,z.art=='erste'?'ff4a1a':'6a9aff',.20);fig(z.m,f,x+(z.hurt>0?rnd(-3,3):0),y-z.fl,z.d,s,c,a,r)}
function zahl(t,x,y,h,a){const w=h*.60,b=t.length*w;for(let i=0;i<t.length;i++){const k='0123456789+x'.indexOf(t[i]);GL.bild(ziff,x-b/2+i*w-h*.05,y-h/2,h*.66,h,pk(1,.86,.55,a),0,k*42/512,0,(k*42+42)/512,1)}}
function hintergrund(){const q=L,bx=cam+VW/2+bgx;
 if(q.himmel){const t=cache[q.himmel],w=Math.max(VW+160,VH*2.1),h=w*720/1600,o=-((cam*.012)%(w-VW));GL.bild(t,o,-Math.max(0,h-620)*.9+camY*.03,w,h);voll(0,520,VW,520,VW,VH,0,VH,pk(tonF[0]*.2,tonF[1]*.14,tonF[2]*.18,1))}else voll(0,0,VW,0,VW,VH,0,VH,pk(.02,.025,.02,1));
 const strip=(n,s,fuss,k=1,c=GL.WEISS)=>{const t=cache[n];if(!t)return;const u=(bx*s/k)/t.w,y=fuss+camY*s;GL.bild(t,0,y-t.h*k,VW,t.h*k,c,0,u,0,u+VW/k/t.w,1)};
 if(q.fern)strip(q.fern,.06,q.tief?560:512,1);if(q.nebel)voll(0,300,VW,300,VW,540,0,540,hx(q.nebel,0),hx(q.nebel,.5));if(q.mitte)strip(q.mitte,.18,q.tief?690:512,1);
 if(q.nebel)voll(0,260,VW,260,VW,540,0,540,hx(q.nebel,0),hx(q.nebel,.55));
 const S=q.nahS||.4,u=U*S,m=cam+VW/2,yb=HOR+S*(GY-HOR+camY);if(q.tief)voll(0,380,VW,380,VW,VH,0,VH,pk(.12,.05,.2,0),pk(.10,.04,.18,.85));
 const ges=q.nah.length&&q.boden=='b5'?q.H.length*10:0;
 for(const h of q.H){const J=BI[h.n],t=cache[h.n];let X0=VW/2+((h.x+J.x)*U-m)*S;if(ges){const W=ges*u,o=((bgx*S)%W);X0=((X0-o+1200)%W+W)%W-1200}const w=J.b*u,hh=J.h*u;if(X0>VW||X0+w<0||!t)continue;GL.bild(t,X0,yb-(J.h+J.u+h.h)*u,w,hh)}
 if(q.decke){voll(0,0,VW,0,VW,yb-6.2*u+4,0,yb-6.2*u+4,pk(.015,.018,.014,1));voll(0,yb-6.25*u,VW,yb-6.25*u,VW,yb-5.6*u,0,yb-5.6*u,pk(.015,.018,.014,1),pk(.015,.018,.014,0))}
 if(q.tief){voll(0,520,VW,520,VW,VH,0,VH,pk(.06,.02,.12,0),pk(.05,.02,.10,.96))}
 if(q.boden){GL.boden(cache[q.boden],VW/2,cam+VW/2,GY-HOR+camY,yb-1,q.bodenton);
  if(q.spiegel)for(const h of q.H){const J=BI[h.n],t=cache[h.n],X0=VW/2+((h.x+J.x)*U-m)*S,w=J.b*u,hh=J.h*u*.55;if(X0>VW||X0+w<0||!t)continue;GL.ecke(t,X0,yb,X0+w,yb,X0+w,yb+hh,X0,yb+hh,0,1,1,0,pk(1,1,1,q.spiegel*1.6),0,pk(1,1,1,0),0)}
  voll(0,yb-2,VW,yb-2,VW,yb+34,0,yb+34,pk(0,0,0,.55),pk(0,0,0,0));
  for(const[a,b]of q.loecher)lochMal(a,b);if(q.zug&&(q.zug*U-cam)<VW*1.4)lochMal(q.zug,q.len+60,1)}
 q.segs.forEach(dachMal)}
function male(){const q=L,sx=still?0:rnd(-1,1)*shake*.5+kick,sy=still?0:rnd(-1,1)*shake*.5;GL.start(1,0,0);GL.ansicht(1.004*(still?1:kam.zoom),sx*.12,sy);hintergrund();
 for(const f of dec){const x=f.x-cam;if(x>-130&&x<VW+130)te(f.f,x,f.y+camY,f.r*2,f.r*2*f.w,0,pk(.16,.015,.01,f.a),0)}
 // Lampen hinten, Ketten, Lasten, Brücken
 for(const d of D){if(!DING[d.k].hinten)continue;const x=d.x-cam;if(x<-400||x>VW+200)continue;ding(d.k,x,d.y+camY-14);const l=DING[d.k].licht;if(l){const g=(Math.sin(T*23+d.x)>.97?.35:1);glueh(x+l[0]*U,d.y+camY-14-l[1]*U,l[3],l[2],.5*g);te(15,x+l[0]*U,d.y+camY-14-l[1]*U*.5,330,l[1]*U,0,hx(l[2],.13*g),ADD);te(0,x+l[0]*U,d.y+camY,430,70,0,hx(l[2],.28*g),ADD)}}
 for(const d of D)if(DING[d.k].vorn){const x=d.x-cam;if(x>-2000&&x<VW+200){schat(x+DING[d.k].b[0][1]*U/2,d.y+camY-12,DING[d.k].b[0][1]*U*.5,.5);ding(d.k,x,d.y+camY-10)}}
 for(const b of bruecken){const x=b.a-cam;if(x>VW+100||b.b-cam<-100)continue;const c=pk(tonF[0]*.62,tonF[1]*.42,tonF[2]*.28,1),s=pk(tonF[0]*.30,tonF[1]*.22,tonF[2]*.16,1);for(const[xx,y]of[[b.a,b.y0],[b.b,b.y1]])voll(xx-cam-9,y+camY-112,xx-cam+9,y+camY-112,xx-cam+9,y+camY+16,xx-cam-9,y+camY+16,c);let lx=b.a-cam,ly=b.y0+camY-104;b.B.forEach((q_,i)=>{const X_=q_.position.x-cam,Y_=q_.position.y+camY,hy=Y_-92+Math.sin((i+.5)/b.n*3.14)*10;voll(lx,ly-2,X_,hy-2,X_,hy+3,lx,ly+3,s);if(i%2==0)voll(X_-2,hy,X_+2,hy,X_+2,Y_,X_-2,Y_,s);lx=X_;ly=hy});voll(lx,ly-2,b.b-cam,b.y1+camY-106,b.b-cam,b.y1+camY-101,lx,ly+3,s)}
 for(const l of lasten){const x=l.b.position.x-cam,y=l.b.position.y+camY,ax=l.a.x-cam,ay=l.a.y+camY;if(x<-500||x>VW+500)continue;const s=pk(.07,.08,.08,1),seil=(a,b,c,d,w)=>{const n=Math.hypot(c-a,d-b),u=-(d-b)/n*w,v=(c-a)/n*w;voll(a-u,b-v,a+u,b+v,c+u,d+v,c-u,d-v,s)};seil(ax,ay-200,x,y-150,2.5);seil(x,y-130,x-1.5*U,y-.2*U,2);seil(x,y-130,x+1.5*U,y-.2*U,2);ding('haken',x-.3*U,y-.62*U);ding('last',x-1.6*U,y+.21*U)}
 for(const l of lampen){const x=l.b.position.x-cam,y=l.b.position.y+camY,ax=l.a.x-cam,ay=l.a.y+camY;if(x<-300||x>VW+300)continue;const r=Math.atan2(ax-x,y-ay),J=BI.haenge;voll(ax-2,ay,ax+2,ay,x+2,y-30,x-2,y-30,pk(.06,.07,.06,1));GL.dreh(cache.haenge,x,y,J.b*U,J.h*U,-r*-1,TON,0);const g=Math.sin(T*19+l.a.x)>.96?.3:1;glueh(x,y+34,170,'ffd9a0',.55*g);te(15,x-Math.sin(r)*220,y+250,430,470,r,hx('ffd9a0',.13*g),ADD)}
 for(const d of D){const t=DING[d.k];if(t.hinten||t.vorn)continue;const x=d.x-cam;if(x<-1000||x>VW+200)continue;const w=(t.b[0]?t.b[0][1]:1)*U;if(!d.fall)schat(x+w/2,d.y+camY-4,w*.46,.55);ding(d.k,x,d.y+camY,d.k=='kreuzstein'&&d.an?pk(tonF[0]*1,tonF[1]*.96,tonF[2]*.86,1):TON,1,d.k=='kreuzstein'&&d.an?pk(.14,.09,.02,0):0);if(d.k=='kreuzstein'&&d.an)glueh(x+72,d.y+camY-185,170+Math.sin(T*9)*10,'ffb050',.42)}
 for(const l of leitern){const x=l.x-cam;if(x<-200||x>VW+200)continue;const t=cache.leiter,o=l.o+camY-.55*U,h=l.u-l.o+.55*U,wk=l.ab>0?rnd(-4,4):0,v=Math.min(1,h/(3.6*U));if(h>3.6*U){GL.bild(t,x-47+wk,o+h-3.6*U,94,3.6*U,TON,0);GL.bild(t,x-47+wk,o,94,h-3.6*U,TON,0,0,0,1,(h-3.6*U)/(3.6*U))}else GL.bild(t,x-47+wk,o,94,h,TON,0,0,0,1,v);if(l.art==1){const w=Math.sin(T*1.7+l.x)*.10+.32;GL.dreh(t,x-36,l.u+camY,94,82,w,TON,0,0,.3,.55,.45,.08,0)}if(!p.lt&&Math.abs(p.x-l.x)<330&&l.o<p.y-60&&l.u>p.y-340){const y=Math.min(l.u+camY-40,p.y+camY-120)-Math.abs(Math.sin(T*4))*16;te(15,x,y-20,52,46,3.1416,hx('ffe0a0',.85),ADD)}}
 for(const r of rollen){const x=r.position.x-cam,y=r.position.y+camY,n=r.gift?'fass_gift':'fass',J=BI[n],t=cache[n];schat(x,grundY(r.position.x)+camY,50,.5);if(t)GL.dreh(t,x,y,J.b*U*.94,J.h*U*.94,r.angle,TON,0);if(r.gift)glueh(x,y,90,'b4ff3a',.3)}
 for(const i of items){const x=i.x-cam;if(x<-80||x>VW+80)continue;const J=BI[i.k],y=i.y+camY-18-Math.sin(i.t*3)*5;if(i.k=='kreuz'){const s=.62,w=Math.cos(i.t*2.6),b=J.b*U*s*Math.max(Math.abs(w),.12);glueh(x,y-26,46,'cfe6ff',.34);GL.bild(cache.kreuz,x-b/2,y-J.h*U*s,b,J.h*U*s,GL.WEISS,pk(.12,.12,.14,0))}else{glueh(x,y-34,86,i.k=='med'?'ff6a4c':i.k=='patronen'?'ffb63c':'6ad0ff',.55);GL.bild(cache[i.k],x-J.b*U*.45,y-J.h*U*.9,J.b*U*.9,J.h*U*.9)}}
 for(const z of Z)if(z.tot)malZ(z);for(const z of Z)if(!z.tot&&!z.b)malZ(z);for(const z of Z)if(!z.tot&&z.b)malZ(z);malRob();
 if(AZ&&!AZ.tot&&!AZ.b&&keys.f){te(14,AZ.x-cam,AZ.y-AZ.fl+camY-hoch(AZ)*.62,64,64,T*2,hx('ff5a2a',.8),ADD)}
 for(const b of bod){const x=b.position.x-cam,y=b.position.y+camY,a=clamp(b.t*2,0,1);if(x<-60||x>VW+60)continue;const C={huelse:'c43a26',holz:b.s<.5?'8a5a30':'6a4220',blech:b.s<.5?'8a2a1a':'3a2c26',knochen:'d8c8a0',fleisch:b.s<.5?'6a0e08':'9a2216'}[b.art];if(b.art=='flasche'){glueh(x,y,60,'6ad0ff',.7);GL.dreh(cache.weihwasser,x,y,46,68,b.angle,GL.WEISS,0);continue}const c=hx(C,a);if(b.art=='fleisch')te(1,x,y,b.bw*1.2,b.bh*1.2,b.angle,c,0);else{const k=Math.cos(b.angle),s=Math.sin(b.angle),w=b.bw/2,h=b.bh/2;voll(x-w*k+h*s,y-w*s-h*k,x+w*k+h*s,y+w*s-h*k,x+w*k-h*s,y+w*s+h*k,x-w*k-h*s,y-w*s+h*k,c,pk(.06,.03,.02,a))}}
 for(const o of X){const x=o.x-cam,y=o.y+camY;if(o.k=='gift'){glueh(x,y,58,'a8ff3a',.6);te(5,x,y,46,46,T*9,hx('9adf2a'),0)}else if(o.k=='welle'){glueh(x,y-20,120,o.c,.6);te(10+((T*16|0)%4),x,y-52,120,150,0,hx(o.c=='ff6a1c'?'ffffff':o.c,.9),ADD)}else if(o.k=='regen'){if(o.warn>-.4)te(14,x,o.ziel+camY,170,40,0,hx('ff3a1a',.5+.4*Math.sin(T*26)),ADD);if(o.warn<0){glueh(x,y,130,'ff7a2a',.8);te(1,x,y,54,54,0,hx('3a1a10'),0);te(11,x,y-50,90,150,0,GL.WEISS,ADD)}}}
 for(const o of P){const x=o.x-cam,y=o.y+camY;if(x<-420||x>VW+420)continue;if(o.k=='b')te(1,x,y,o.r*2.6,o.r*1.3,Math.atan2(o.vy,o.vx),o.r>6?pk(.42,.03,.02,1):pk(.58,.06,.04,1),0);else if(o.k=='n'){const a=o.t/o.l;te(o.f,x,y,o.r*(3.2-a),o.r*(3.2-a),o.a,pk(.5,.05,.03,a*.75),0)}else if(o.k=='s'){const a=o.t/o.l,r=o.r*(3.4-1.6*a);te(o.f,x,y,r,r,o.a,hx(o.c,a*.5),0)}}
 for(const o of P){const x=o.x-cam,y=o.y+camY;if(x<-420||x>VW+420)continue;if(o.k=='f')te(9,x,y,Math.max(16,Math.hypot(o.vx,o.vy)*.05),o.r,Math.atan2(o.vy,o.vx),hx(o.c,clamp(o.t*5,0,1)),ADD);else if(o.k=='t'){te(9,x-o.vx*.018,y-o.vy*.018,150,9,Math.atan2(o.vy,o.vx),hx(o.c,.9),ADD)}else if(o.k=='g'){const a=clamp(o.t/o.l,0,1),r=o.r*(2.5-a*.7);te(o.f,x,y,r,r*1.25,0,o.c==1?pk(.55,1,.25,a):o.c==2?pk(.4,.7,1,a):pk(1,1,1,a),ADD)}else if(o.k=='e'){const a=o.t/o.l;glueh(x,y,o.r*(1.5-a*.6),o.c,a)}else if(o.k=='r'){const a=o.t/o.l,r=o.r*2.3*(1-a*a);te(14,x,y,r,r,0,hx(o.c,a*.8),ADD)}else if(o.k=='m'){const k=o.r;glueh(x+o.d*30,y,210*k,'ff9a3a',.9);for(const[c,s,w]of[['ff7a1c',1,.9],['ffd27a',.72,.9],['fffbe6',.46,1]]){te(0,x+o.d*58*s,y,190*s*k,64*s*k,o.a,hx(c,w),ADD);te(9,x+o.d*70*s,y,230*s*k,40*s*k,o.a,hx(c,w),ADD);te(9,x+o.d*34*s,y,120*s*k,34*s*k,o.a+1.1,hx(c,w*.7),ADD);te(9,x+o.d*34*s,y,120*s*k,34*s*k,o.a-1.1,hx(c,w*.7),ADD)}}else if(o.k=='p')zahl(o.s,x,y,38,clamp(o.t*2,0,1))}
 wetter();if(blitz>.05)voll(0,0,VW,0,VW,VH,0,VH,L.regen?hx('bcd0ff',Math.min(blitz,1)*.16):hx('ffb866',Math.min(blitz,1)*.12));
 // Randabdunklung und Gefahr
 voll(0,0,VW,0,VW,120,0,120,pk(0,0,0,.42),pk(0,0,0,0));voll(0,VH-130,VW,VH-130,VW,VH+30,0,VH+30,pk(0,0,0,0),pk(0,0,0,.62));GL.raus()}
function wetter(){const q=L;if(q.regen)for(let i=0;i<70;i++){const s=.7+i%4*.22,x=((i*173.3-T*210*s-cam*(.6+i%3*.3))%(VW+200)+VW+200)%(VW+200)-100,y=((i*97.7+T*1500*s)%(VH+160))-80;te(9,x,y,96*s,3.4,1.72,pk(.75,.85,1,.30),0)}
 const c=q.staub||(q.glut);if(!q.regen){const n=q.asche?44:22;for(let i=0;i<n;i++){const x=((i*173.3+T*(18+i%5*9)-cam*(.6+i%4*.16)-bgx*.9)%(VW+60)+VW+60)%(VW+60)-30;let y=(i*97.7-T*(12+i%7*(q.asche?14:6))+Math.sin(T+i)*18)%GY;if(y<0)y+=GY;const r=i%4?5:8;te(0,x,y,r,r,0,hx(c,.35+.35*Math.sin(T*3+i)),ADD)}}
 if(q.nebel)for(let i=0;i<5;i++){const x=((i*431-T*(14+i*5)-cam*(.5+i*.12))%(VW+900)+VW+900)%(VW+900)-450;te(2+i%3,x,540+i*44,1000,210,0,hx(q.nebel,.15),0)}}

// ---------- Schleife und Auflösung ----------
let last=0,stufe=1,mess=0,mn=0,css=[0,0],gedreht=false;
function groesse(){const w=innerWidth,h=innerHeight;gedreht=h>w*1.05;$('dreh').classList.toggle('hide',!gedreht);css=[w,h];const a=clamp(w/h,1.2,2.5);VW=Math.round(VH*a);const dpr=Math.min(devicePixelRatio||1,3);let H=Math.min(h*dpr,1080)*stufe,W=H*a;const mx=Math.sqrt(Math.min(1,2.4e6/(W*H)));GL.groesse(Math.round(W*mx),Math.round(H*mx),VW,VH);if(gedreht&&state=='play')pause()}
function bild(t){requestAnimationFrame(bild);const roh=t-last,d=Math.min(roh/1000,.05);last=t;if(GL.kaputt||!L||!p||gedreht)return;
 if(state=='play'||state=='titel'){ // Auflösung an das Handy anpassen
  if(roh<200){mess+=roh;mn++}if(mn>=45){const m=mess/mn;mess=mn=0;if(!TEST){if(m>20.5&&stufe>.5){stufe=Math.max(.5,stufe-.13);groesse()}else if(m<9&&stufe<1&&false)stufe=1}}}
 if(state=='titel'){T+=d;cam=400+T*26;camY=0;titelBild();return}if(state=='pause')return;if(state!='play')return;
 if(hitstop>0){hitstop-=d;male();return}let r=d*slow;while(r>1e-5){const q=Math.min(r,1/60);schritt(q);r-=q;if(state!='play')return}male();if(!boss)$('weg').firstElementChild.style.left=clamp(p.x/(L.arena*U)*100,0,100)+'%'}
function titelBild(){GL.start(1,0,0);hintergrund();for(const d of D)if(!DING[d.k].hinten){const x=d.x-cam;if(x>-900&&x<VW+100){schat(x+60,d.y-4,70,.5);ding(d.k,x,d.y)}}wetter();voll(0,0,VW,0,VW,VH,0,VH,pk(.03,.01,.03,.20),pk(.03,.01,.03,.72));GL.raus()}

// ---------- Ablauf zwischen den Leveln ----------
const SP='reverend-rob-2';const lesen=()=>{try{return JSON.parse(localStorage.getItem(SP))||{}}catch(e){return{}}},schreiben=o=>{try{localStorage.setItem(SP,JSON.stringify({...lesen(),...o}))}catch(e){}};
const zeig=(...a)=>{for(const i of['titel','karte','ende','hud','pad','pauseS'])$(i).classList.toggle('hide',!a.includes(i))};
let marke=0;async function karte(n){const mk=++marke;state='karte';nr=n;cp=0;p=null;zeig('karte');const q=LEVEL[n];Ton.musik(n==0?'titel':null);$('kNr').textContent=`Level ${n+1} von ${LEVEL.length}`;$('kName').textContent=q.name;$('kSub').textContent=q.sub;const t=$('kText');t.innerHTML='';for(const s of q.text){const e=document.createElement('p');e.textContent=s;t.append(e)}$('kZiel').textContent=q.ziel;const b=$('los');b.disabled=true;b.textContent='Lädt …';
 const tl_=gsap.timeline();tl_.fromTo('#kNr',{opacity:0,x:-20},{opacity:1,x:0,duration:.4}).fromTo('#kName',{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.5,ease:'power3.out'},'-=.2').fromTo('#kText p',{opacity:0,y:12},{opacity:1,y:0,duration:.5,stagger:.35},'-=.1').fromTo('#kZiel',{opacity:0},{opacity:1,duration:.5},'-=.2').fromTo('#kBild',{opacity:0,x:40},{opacity:1,x:0,duration:.9},0);
 try{const q_=await ladeLevel(n,f=>{if(mk==marke)b.textContent=`Lädt ${f*100|0} %`});if(mk!=marke||state!='karte')return;L=q_;Ton.laden(q.musik);Ton.laden('boss');setzTon();neu();b.disabled=false;b.textContent='Los';b.focus({preventScroll:true})}catch(e){console.error(e);b.textContent='Noch mal versuchen';b.disabled=false;b.onclick=()=>{b.onclick=null;karte(n)}}}
function setzTon(){tonF=L.ton;TON=pk(...tonF,1)}
function los(){if(state!='karte'||$('los').disabled||!p)return;if(gedreht)return;state='play';zeig('hud','pad');hudAlt='';hud();$('boss').classList.add('hide');$('weg').classList.remove('hide');last=performance.now();Ton.musik(L.musik);gross(L.name,`Level ${nr+1}`);if(!nr)setTimeout(()=>state=='play'&&sag('Lauf los und schieß auf alles, was wankt'),2600)}
function neuesSpiel(ab=0){score=0;lives=3;kills=shots=hits=kreuze=0;zeit=0;const s=lesen();if(ab&&s.stand)({score,kreuze}=s.stand);karte(ab)}
function levelEnde(){const n=nr+1,s=lesen();if(n<LEVEL.length){schreiben({level:n,stand:{score,kreuze}});const w=p.wasser;lives=Math.max(lives,3);karte(n).then(()=>{if(p)p.wasser=Math.min(5,w+1)})}else{schreiben({level:0,fertig:1,stand:null});abspann()}}
function rekord(){const s=lesen(),b=s.best||0;if(score>b)schreiben({best:score});return score>b?'Neuer Rekord!':'Rekord: '+b.toLocaleString('de-DE')}
const statistik=()=>`${kills} Zombies erledigt, ${shots?Math.round(hits/shots*100):0} % Treffer, ${zeit/60|0}:${String((zeit|0)%60).padStart(2,'0')} Minuten. ${score.toLocaleString('de-DE')} Punkte. ${rekord()}`;
function ende(){state='ende';zeig('ende');Ton.musik(null);ton('ende',1);$('ende').classList.remove('sieg');$('eH').textContent='Gefressen';$('eP').textContent=statistik();$('abs').innerHTML='';$('noch').textContent='Level noch mal';gsap.fromTo('#eH',{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.6,ease:'power4.out'})}
function abspann(){state='ende';zeig('ende');Ton.musik('titel');$('ende').classList.add('sieg');$('eH').textContent='Die Glocke schweigt';$('eP').textContent='Die Risse schließen sich. Über der Stadt wird es hell. Rob hängt die Pumpgun zurück ans Kreuz. Die Patronen behält er diesmal in der Tasche.';$('abs').innerHTML='';for(const[a,b]of[['Ein Spiel von','Melo Games'],['Idee und Regie','Alen Azar'],['Deine Bilanz',statistik()]]){const e=document.createElement('p'),s=document.createElement('small');s.textContent=a;e.append(s,b);$('abs').append(e)}$('noch').textContent='Von vorn';gsap.fromTo('#ende .in>*',{opacity:0,y:30},{opacity:1,y:0,duration:.8,stagger:.5})}
function pause(){if(state=='play'){state='pause';Ton.stop();$('pauseS').classList.remove('hide');for(const k in keys)keys[k]=0}else if(state=='pause'){if(gedreht)return;state='play';last=performance.now();Ton.go();$('pauseS').classList.add('hide')}}
function titel(){state='titel';zeig('titel');const s=lesen();$('weiter').classList.toggle('hide',!(s.level>0));if(s.level>0)$('weiter').textContent=`Weiterspielen: Level ${s.level+1}`;$('start').textContent=s.level>0?'Neu anfangen':'Spielen';$('start').classList.toggle('zwei',s.level>0);Ton.musik('titel');gsap.fromTo('#logo',{scale:1.18,opacity:0},{scale:1,opacity:1,duration:.9,ease:'power3.out'});gsap.fromTo('#held',{xPercent:25,opacity:0},{xPercent:0,opacity:1,duration:.9,ease:'power3.out',delay:.15});gsap.fromTo('#titel .k>*',{y:24,opacity:0},{y:0,opacity:1,duration:.5,stagger:.12,delay:.5})}
async function zumTitel(){if(nr!=0||!L){L=null;nr=0;L=await ladeLevel(0);setzTon();neu()}titel()}
function melo(){const m=$('melo');m.classList.remove('hide');const F=['#ff4d4d','#ffb020','#ffe14d','#4ddb6a','#3ac4ff','#7a7dff','#ff6ad5','#ff8a3c','#9be04a'];m.firstElementChild.innerHTML='';'Melo Games'.split('').forEach((c,i)=>{const s=document.createElement('span');s.textContent=c==' '?'\u00a0':c;s.style.color=F[i%F.length];m.firstElementChild.append(s)});return new Promise(ok=>{setTimeout(()=>Ton.play('melo',1),260);gsap.timeline({onComplete(){m.classList.add('hide');ok()}}).fromTo('#melo span',{y:-90,opacity:0,rotation:-20},{y:0,opacity:1,rotation:0,duration:.5,ease:'bounce.out',stagger:.05}).to('#melo',{opacity:0,duration:.4,delay:.8})})}

// ---------- Bedienung ----------
function dr(k,v){if(k=='j'&&v&&!keys.j&&p)p.buf=.16;if(k=='w'){if(v)keys.w=1;return}keys[k]=v}
const KM={ArrowLeft:'l',KeyA:'l',ArrowRight:'r',KeyD:'r',ArrowUp:'j',KeyW:'j',Space:'j',KeyX:'f',KeyF:'f',Enter:'f',ControlLeft:'f',KeyC:'w',KeyE:'w',KeyG:'w'};
addEventListener('keydown',e=>{if(e.code=='KeyP'||e.code=='Escape'){pause();return}const k=KM[e.code];if(!k)return;if(state=='play'){e.preventDefault();if(!e.repeat)dr(k,1)}else if(state=='karte'&&(e.code=='Enter'||e.code=='Space')){e.preventDefault();los()}});addEventListener('keyup',e=>{const k=KM[e.code];if(k&&k!='w')dr(k,0)});
const zg=new Map(),KN={bL:'l',bR:'r',bJ:'j',bF:'f',bW:'w'};
function wo(e){const w=css[0],x=e.clientX,y=e.clientY,m=i=>{const r=$(i).getBoundingClientRect();return[(r.left+r.right)/2,(r.top+r.bottom)/2,r.width/2]};if(x<w*.42){const[a]=m('bL'),[b,by,r]=m('bR');if(y<by-r*3.2)return null;return x<(a+b)/2?'l':'r'}let b=null,bd=1e9;for(const i of['bJ','bF','bW']){const[a,c,r]=m(i),q=Math.hypot(x-a,y-c)-r;if(q<34&&q<bd){bd=q;b=KN[i]}}return b}
function tasten(){const an={};for(const v of zg.values())if(v)an[v]=1;for(const i in KN){const k=KN[i],v=an[k]?1:0;if(k=='w'){if(v&&!$(i).classList.contains('on'))keys.w=1}else if(v!=keys[k])dr(k,v);$(i).classList.toggle('on',!!v)}}
$('spielfeld').addEventListener('pointerdown',e=>{if(state!='play'||e.target.closest('#bP,#vb'))return;e.preventDefault();if(e.pointerType=='mouse'&&!e.target.closest('#pad button')){keys.f=1;return}zg.set(e.pointerId,wo(e));try{e.target.releasePointerCapture(e.pointerId)}catch(_){}tasten()},{passive:false});
addEventListener('pointermove',e=>{if(zg.has(e.pointerId)){const a=zg.get(e.pointerId),n=wo(e);if(n!==a&&!(a=='w'||n=='w')){zg.set(e.pointerId,n||(a=='l'||a=='r'?a:null));tasten()}}});for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(zg.delete(e.pointerId))tasten();else if(e.pointerType=='mouse')keys.f=0});
addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('touchmove',e=>{if(state=='play')e.preventDefault()},{passive:false});
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(state=='play')pause();else Ton.stop()}else if(state!='pause')Ton.go()});
async function vollbild(){const e=document.documentElement;try{if(!document.fullscreenElement&&!document.webkitFullscreenElement)await(e.requestFullscreen?e.requestFullscreen({navigationUI:'hide'}):e.webkitRequestFullscreen&&e.webkitRequestFullscreen())}catch(_){}try{await screen.orientation.lock('landscape')}catch(_){}}
$('vb').addEventListener('click',()=>{if(document.fullscreenElement||document.webkitFullscreenElement)(document.exitFullscreen||document.webkitExitFullscreen).call(document);else vollbild()});
if(!document.documentElement.requestFullscreen&&!document.documentElement.webkitRequestFullscreen)$('vb').classList.add('hide');
const touch=matchMedia('(pointer:coarse)').matches;const klick=(i,f)=>$(i).addEventListener('click',e=>{Ton.init();Ton.play('klick');f(e)});
klick('start',()=>{if(touch)vollbild();neuesSpiel(0)});klick('weiter',()=>{if(touch)vollbild();neuesSpiel(lesen().level||0)});klick('los',los);klick('bP',pause);klick('pW',pause);klick('pN',()=>{Ton.go();state='x';lives=Math.max(lives,1);karte(nr)});klick('pM',()=>{Ton.go();state='x';zumTitel()});
klick('noch',()=>{if($('ende').classList.contains('sieg'))return neuesSpiel(0);score=0;lives=3;karte(nr)});klick('menu',zumTitel);
$('auf').addEventListener('click',async()=>{Ton.init();if(touch)vollbild();$('auf').classList.add('hide');await melo();titel()});
addEventListener('resize',groesse);addEventListener('orientationchange',()=>setTimeout(groesse,250));document.addEventListener('fullscreenchange',()=>setTimeout(groesse,120));

// ---------- Start ----------
(async()=>{if(!GL.init(cv)){$('auf').textContent='Dein Browser kann leider kein WebGL 2. Bitte aktualisiere ihn.';return}groesse();const b=$('aufB');
 try{[FIG,BI]=await Promise.all([fetch('bilder/figuren.json').then(r=>r.json()),fetch('bilder/bilder.json').then(r=>r.json())]);try{await document.fonts.load('40px Staatliches')}catch(e){}L=await ladeLevel(0,f=>b.textContent=`Lädt ${f*100|0} %`);zahlenTex();setzTon();score=kreuze=kills=0;lives=3;zeit=0;neu();b.textContent='Tippen zum Start';$('auf').classList.add('bereit');state='auf';requestAnimationFrame(bild)}catch(e){console.error(e);b.textContent='Laden fehlgeschlagen. Bitte Seite neu öffnen.'}
 if('serviceWorker'in navigator&&/^https/.test(location.protocol)&&!/claude/.test(location.hostname))navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(r=>setTimeout(()=>r.active&&r.active.postMessage('alles'),6000)).catch(()=>{})})();
if(TEST)window.RR={get s(){return{state,nr,x:p&&p.x/U,y:p&&p.y,vx:p&&p.vx,on:p&&p.on,hp:p&&p.hp,lives,Z,boss,D,X,rollen,L,p,cam,VW,bruecken,lasten,kills,score,stufe,rufe:GL.rufe,camY,items,P,bod}},keys,karte,los,dr,kaesten,grund,brueckeY,schritt,male,neuesSpiel,setz(x){p.x=x*U;p.y=grundY(p.x)-5;cam=p.x-VW*.35;wave=L.wellen.findIndex(w=>w[0]>x);if(wave<0)wave=L.wellen.length},stand:s=>state=s,U,GY,titel,abspann,levelEnde};
}
