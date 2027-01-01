'use strict';
// Kleiner WebGL-Zeichner: alle Bilder laufen als Rechtecke in einem Stapel über die Grafikkarte, das hält das Spiel auf dem Handy flüssig.
const GL=(()=>{
 let g,cv,P,B,vb,ib,VW=1422,VH=800,n=0,cur=null,verloren=false,rufe=0;
 const MAX=4096,buf=new ArrayBuffer(MAX*4*24),F=new Float32Array(buf),C=new Uint32Array(buf);
 const mk=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)&&!g.isContextLost())throw new Error(g.getShaderInfoLog(o));return o};
 const prog=(v,f)=>{const p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,v));g.attachShader(p,mk(g.FRAGMENT_SHADER,f));g.bindAttribLocation(p,0,'p');g.bindAttribLocation(p,1,'t');g.bindAttribLocation(p,2,'c');g.bindAttribLocation(p,3,'a');g.linkProgram(p);return p};
 function bau(){
  P=prog(`#version 300 es
  in vec2 p,t;in vec4 c,a;uniform vec4 v;uniform vec2 o;out vec2 T;out vec4 K,A;void main(){T=t;K=c;A=a;vec2 q=(p-v.zw)*o.x+v.zw+vec2(0.,o.y);gl_Position=vec4(q.x*v.x-1.,1.-q.y*v.y,0.,1.);}`,`#version 300 es
  precision mediump float;in highp vec2 T;in vec4 K,A;uniform sampler2D s;out vec4 O;void main(){vec4 q=texture(s,T);O=vec4(q.rgb*K.rgb*K.a+A.rgb*q.a*K.a,q.a*K.a*(1.-A.a));}`);
  P.v=g.getUniformLocation(P,'v');P.o=g.getUniformLocation(P,'o');
  // Boden mit echter Perspektive: jede Bildzeile hat ihren eigenen Maßstab
  B=prog(`#version 300 es
  in vec2 p,t;in vec4 c,a;uniform vec4 v;uniform vec2 o;out highp vec2 Q;void main(){Q=p;vec2 q=(p-v.zw)*o.x+v.zw+vec2(0.,o.y);gl_Position=vec4(q.x*v.x-1.,1.-q.y*v.y,0.,1.);}`,`#version 300 es
  precision highp float;in highp vec2 Q;uniform sampler2D s;uniform vec4 k;uniform vec3 f;out vec4 O;void main(){float m=(Q.y-410.)/k.z;float u=((Q.x-k.x)/m/150.+k.y)/16.;vec2 t=vec2(u,(m*240.-90.)/312.);vec3 c=texture(s,t).rgb;O=vec4(c*f,1.);}`);
  for(const q of['v','o','k','f'])B[q]=g.getUniformLocation(B,q);
  vb=g.createBuffer();ib=g.createBuffer();const I=new Uint16Array(MAX*6);for(let i=0;i<MAX;i++){const q=i*4,j=i*6;I[j]=q;I[j+1]=q+1;I[j+2]=q+2;I[j+3]=q;I[j+4]=q+2;I[j+5]=q+3}
  g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,I,g.STATIC_DRAW);g.bindBuffer(g.ARRAY_BUFFER,vb);g.bufferData(g.ARRAY_BUFFER,buf.byteLength,g.DYNAMIC_DRAW);
  for(const[i,k,t,z,o]of[[0,2,g.FLOAT,false,0],[1,2,g.FLOAT,false,8],[2,4,g.UNSIGNED_BYTE,true,16],[3,4,g.UNSIGNED_BYTE,true,20]]){g.enableVertexAttribArray(i);g.vertexAttribPointer(i,k,t,z,24,o)}
  g.disable(g.DEPTH_TEST);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.clearColor(0,0,0,1);
 }
 function init(c){cv=c;g=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:false});if(!g)return false;bau();
  cv.addEventListener('webglcontextlost',e=>{e.preventDefault();verloren=true});cv.addEventListener('webglcontextrestored',()=>{verloren=false;cur=null;bau();for(const t of alle)hoch(t)});return true}
 const alle=new Set();
 function hoch(t){const q=t.q;t.t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t.t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,q);const w=t.rep?g.REPEAT:g.CLAMP_TO_EDGE;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,t.rep==2?g.REPEAT:g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);
  if(t.mip){g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);const e=g.getExtension('EXT_texture_filter_anisotropic');if(e&&t.ani)g.texParameterf(g.TEXTURE_2D,e.TEXTURE_MAX_ANISOTROPY_EXT,4)}else g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);cur=null}
 function tex(q,o={}){const t={q,w:q.width,h:q.height,rep:o.rep||0,mip:o.mip!==false,ani:o.ani};hoch(t);alle.add(t);return t}
 function frei(t){if(!t||!alle.has(t))return;g.deleteTexture(t.t);alle.delete(t);t.q=null;cur=null}
 function groesse(w,h,vw,vh){cv.width=w;cv.height=h;VW=vw;VH=vh;g.viewport(0,0,w,h)}
 let zo=1,sy=0,sx=0;
 function start(zoom,dx,dy){n=0;cur=null;rufe=0;zo=zoom;sy=dy;sx=dx;g.clear(g.COLOR_BUFFER_BIT);g.useProgram(P);g.uniform4f(P.v,2/VW,2/VH,VW/2+dx*8,VH*.62);g.uniform2f(P.o,zoom,dy)}
 function ansicht(zoom,dx,dy){if(n)raus();zo=zoom;sy=dy;sx=dx;g.uniform4f(P.v,2/VW,2/VH,VW/2+dx*8,VH*.62);g.uniform2f(P.o,zoom,dy)}
 function raus(){if(!n)return;g.bindBuffer(g.ARRAY_BUFFER,vb);g.bufferSubData(g.ARRAY_BUFFER,0,F,0,n*24);g.drawElements(g.TRIANGLES,n*6,g.UNSIGNED_SHORT,0);n=0;rufe++}
 const pk=(r,G,b,a)=>((a*255&255)<<24|(b*255&255)<<16|(G*255&255)<<8|(r*255&255))>>>0;
 function bind(t){if(t!==cur){raus();cur=t;g.bindTexture(g.TEXTURE_2D,t.t)}if(n>=MAX)raus()}
 // vier Ecken, Texturausschnitt, Farben oben/unten
 function ecke(t,x0,y0,x1,y1,x2,y2,x3,y3,u0,v0,u1,v1,c,a,c2=c,a2=a){bind(t);let i=n*24;
  F[i]=x0;F[i+1]=y0;F[i+2]=u0;F[i+3]=v0;C[i+4]=c;C[i+5]=a;F[i+6]=x1;F[i+7]=y1;F[i+8]=u1;F[i+9]=v0;C[i+10]=c;C[i+11]=a;
  F[i+12]=x2;F[i+13]=y2;F[i+14]=u1;F[i+15]=v1;C[i+16]=c2;C[i+17]=a2;F[i+18]=x3;F[i+19]=y3;F[i+20]=u0;F[i+21]=v1;C[i+22]=c2;C[i+23]=a2;n++}
 const WEISS=0xffffffff;
 function bild(t,x,y,w,h,c=WEISS,a=0,u0=0,v0=0,u1=1,v1=1){ecke(t,x,y,x+w,y,x+w,y+h,x,y+h,u0,v0,u1,v1,c,a)}
 function dreh(t,x,y,w,h,r,c=WEISS,a=0,u0=0,v0=0,u1=1,v1=1,px=.5,py=.5){const k=Math.cos(r),s=Math.sin(r),l=-w*px,o=-h*py,e=l+w,f=o+h;ecke(t,x+l*k-o*s,y+l*s+o*k,x+e*k-o*s,y+e*s+o*k,x+e*k-f*s,y+e*s+f*k,x+l*k-f*s,y+l*s+f*k,u0,v0,u1,v1,c,a)}
 function boden(t,cx,camx,hoehe,yo,f,x0=0,x1=VW){raus();g.useProgram(B);g.uniform4f(B.v,2/VW,2/VH,VW/2+sx*8,VH*.62);g.uniform2f(B.o,zo,sy);g.uniform4f(B.k,cx,((camx/150)%16+16)%16,hoehe,0);g.uniform3f(B.f,f[0],f[1],f[2]);cur=t;g.bindTexture(g.TEXTURE_2D,t.t);ecke(t,x0-60,yo,x1+60,yo,x1+60,VH+90,x0-60,VH+90,0,0,1,1,WEISS,0);raus();g.useProgram(P)}
 return{init,tex,frei,groesse,start,ansicht,raus,bild,dreh,ecke,boden,pk,get VW(){return VW},get VH(){return VH},get kaputt(){return verloren},get rufe(){return rufe},WEISS}
})();
