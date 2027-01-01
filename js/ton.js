'use strict';
// Ton: Musikschleifen und ein gemeinsames Klangband mit allen Geräuschen
const Ton=(()=>{
 let ac,mus,fx,band,J,ML,akt=null,wunsch=null,laut=1,stumm=false;const puf={},lade={};
 const hol=async u=>{const r=await fetch(u);if(!r.ok)throw 0;return r.arrayBuffer()};
 let bandRoh=hol('musik/toene.mp3').catch(()=>null);Promise.all([fetch('musik/toene.json').then(r=>r.json()),fetch('musik/musik.json').then(r=>r.json())]).then(([a,b])=>{J=a;ML=b;if(wunsch)musik(wunsch)}).catch(()=>{});
 function init(){if(ac){if(ac.state!='running')ac.resume();return}const A=window.AudioContext||window.webkitAudioContext;if(!A)return;ac=new A({latencyHint:'interactive'});const k=ac.createDynamicsCompressor();k.threshold.value=-10;k.ratio.value=4;k.release.value=.16;k.connect(ac.destination);mus=ac.createGain();mus.gain.value=.5;mus.connect(k);fx=ac.createGain();fx.gain.value=.95;fx.connect(k);bandRoh.then(b=>b&&ac.decodeAudioData(b)).then(b=>band=b).catch(()=>{});if(ac.state!='running')ac.resume();if(wunsch)musik(wunsch)}
 let zuletzt={};
 function play(n,v=1,rate=1,pan=0){if(!ac||!band||!J||!J[n]||ac.state!='running')return;const t=ac.currentTime;if(zuletzt[n]&&t-zuletzt[n]<.035)return;zuletzt[n]=t;const q=J[n][Math.random()*J[n].length|0],s=ac.createBufferSource(),g=ac.createGain();s.buffer=band;s.playbackRate.value=rate*(.96+Math.random()*.08);g.gain.value=v;s.connect(g);if(pan&&ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=Math.max(-.8,Math.min(.8,pan));g.connect(p).connect(fx)}else g.connect(fx);s.start(t,q[0]-.005,q[1]+.06)}
 function laden(n){if(!ac||puf[n])return Promise.resolve(puf[n]);return lade[n]||(lade[n]=hol('musik/'+n+'.mp3').then(b=>ac.decodeAudioData(b)).then(b=>{puf[n]=b;delete lade[n];return b}).catch(()=>{delete lade[n]}))}
 async function musik(n){wunsch=n;if(!ac||!ML)return;if(akt&&akt.n===n)return;if(n)await laden(n);if(wunsch!==n||akt&&akt.n===n)return;const t=ac.currentTime;if(akt){const a=akt;a.g.gain.cancelScheduledValues(t);a.g.gain.setValueAtTime(a.g.gain.value,t);a.g.gain.linearRampToValueAtTime(0,t+.5);a.s.stop(t+.55);akt=null}
  for(const k in puf)if(k!==n&&k!=='boss')delete puf[k];if(!n||!puf[n])return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=puf[n];s.loop=true;s.loopStart=.15;s.loopEnd=.15+ML[n];g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+.25);s.connect(g).connect(mus);s.start(t,.15);akt={n,s,g}}
 function leise(v,d=.3){if(ac)mus.gain.setTargetAtTime(.5*v,ac.currentTime,d)}
 return{init,play,musik,laden,leise,stop(){ac&&ac.state=='running'&&ac.suspend()},go(){ac&&ac.resume()},get an(){return!!ac}}
})();
