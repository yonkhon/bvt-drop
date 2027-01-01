// FAST MODE renderer: simple look, about a second a picture. Everything it draws comes from Python (geometry once, matrices every frame).
import * as THREE from 'three';
const W = +(new URLSearchParams(location.search).get('w') || 1080), H = Math.round(W * 16 / 9);
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H); document.body.appendChild(R.domElement);
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.toneMapping = THREE.NeutralToneMapping; R.outputColorSpace = THREE.SRGBColorSpace;
const S = new THREE.Scene(), C = new THREE.PerspectiveCamera(45, W / H, .08, 900); C.matrixAutoUpdate = true; C.up.set(0, 0, 1);
const sun = new THREE.DirectionalLight(0xffffff, 3); sun.castShadow = true; sun.shadow.mapSize.set(3072, 3072); sun.shadow.bias = -.0006; sun.shadow.normalBias = .035; S.add(sun, sun.target);
const hemi = new THREE.HemisphereLight(0xffffff, 0x887766, 1); hemi.position.set(0, 0, 1); S.add(hemi);
const rim = new THREE.DirectionalLight(0xffffff, .5); S.add(rim, rim.target);
const PL = Array.from({ length: 6 }, () => { const l = new THREE.PointLight(0xffffff, 0, 14, 1.6); S.add(l); return l; });
S.fog = new THREE.Fog(0xffffff, 60, 400);
const sky = new THREE.Mesh(new THREE.SphereGeometry(800, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, c: { value: new THREE.Color() }, sd: { value: new THREE.Vector3(0, 0, 1) }, sc: { value: new THREE.Color() }, st: { value: 0 }, sr: { value: .05 } }, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 d;uniform vec3 a,b,c,sd,sc;uniform float st,sr;float h1(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}void main(){float h=normalize(d).z;vec3 k=h<.12?mix(a,b,smoothstep(-.06,.12,h)):mix(b,c,smoothstep(.12,.75,h));vec3 n=normalize(d);float q=distance(n,normalize(sd));k+=sc*(smoothstep(sr,sr*.86,q)+.30*exp(-q*q/(sr*sr*9.)));if(st>0.){vec3 g=n*95.;vec3 i=floor(g);vec3 f=fract(g)-.5;float r=h1(i);k+=st*step(.988,r)*smoothstep(.34,.05,length(f))*smoothstep(.02,.25,n.z);}gl_FragColor=vec4(k,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' }));
S.add(sky);
const UT = { value: 0 }, UL = { value: 0 };
// one material for everything: vertex colour + a pattern number (pt: type, a, b, c) + second colour + glow
function patch(m, basic) {
  m.onBeforeCompile = s => {
    s.uniforms.UT = UT; s.uniforms.UL = UL;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pt;attribute vec4 c2;varying vec4 vP;varying vec4 vC;varying vec3 vO;varying vec2 vQ;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=pt;vC=c2;vO=position;vQ=uv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec4 vP;varying vec4 vC;varying vec3 vO;varying vec2 vQ;uniform float UT;uniform float UL;float GL=0.;
float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float nn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}
float ln(float x,float w){float a=fwidth(x)*1.2;return smoothstep(w-a,w+a,x)*smoothstep(w-a,w+a,1.-x);}
vec3 pat(vec3 c){int k=int(vP.x+.5);vec2 q=vQ;
 if(k==1){float s=fract(vO.z*vP.y+vP.z);float a=fwidth(vO.z*vP.y);c=mix(c,vC.rgb,smoothstep(vP.w-a,vP.w+a,s)*(1.-smoothstep(1.-a,1.,s)));}
 if(k==2||k==4||k==5){vec2 g=vec2(vP.y,vP.z);vec2 r=q*g;float row=floor(r.y);r.x+=mod(row,2.)*.5;vec2 i=floor(r),f=fract(r);float fade=clamp(1.-fwidth(r.y)*1.1,0.,1.);float m=ln(f.x,k==5?.03:.05)*ln(f.y,k==5?.05:.08);c*=mix(1.,.80+.40*hh(i+7.),fade);c=mix(c,mix(vC.rgb,c,m),fade);if(k==5)c*=mix(1.,.82+.30*f.y,fade);}
 if(k==3){float r=q.x*vP.y;float i=floor(r);float fade=clamp(1.-fwidth(r)*1.1,0.,1.);c*=mix(1.,.86+.26*hh(vec2(i,3.)),fade);c=mix(c,mix(vC.rgb,c,ln(fract(r),.045)),fade);}
 if(k==6){float n=nn(q*.35)*.6+nn(q*2.3)*.4;c=mix(c,vC.rgb,smoothstep(.35,.65,n));c*=.94+.12*nn(q*9.);}
 if(k==7){float t=UT*.6;float w=nn(q*vec2(.5,1.1)+vec2(t*.5,t*.3))+nn(q*vec2(1.1,2.3)-vec2(t*.4,-t*.6));float fd=clamp(1.2-fwidth(q.y)*.9,.15,1.);c=mix(c,vC.rgb,smoothstep(1.18,1.26,w)*.8*fd);c*=.90+.2*nn(q*.05);}
 if(k==8){vec2 f=floor(q*vP.y);c=mix(c,vC.rgb,mod(f.x+f.y,2.));}
 if(k==9){vec2 f=fract(q*vP.y)-.5;c=mix(c,vC.rgb,1.-smoothstep(.20,.23,length(f)));}
 if(k==10){float on=step(1.-vP.z,hh(vec2(vP.y,vP.y*1.7)+3.));float l=UL*on;c=mix(c*(1.-.72*UL),vC.rgb,l);GL=l*1.15;}
 if(k==11){GL=UL*1.6+.15;c=mix(c,vC.rgb,UL);}
 if(k==12){float w=sin(q.x*vP.y+3.*nn(q*.8))*.5+.5;c=mix(c,vC.rgb,w*vP.z);c*=.93+.14*nn(vec2(q.x*vP.y*.5,q.y*1.5));}
 if(k==13){GL=mix(.75,.10,UL);c=mix(c,vC.rgb,UL);}
 return c;}`).replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb=pat(diffuseColor.rgb);').replace('#include <emissivemap_fragment>', basic ? '' : '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*(vC.a+GL);');
  }; return m;
}
const MAT = patch(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, shadowSide: THREE.DoubleSide }));
const f32 = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new Float32Array(u.buffer); };
const u32 = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new Uint32Array(u.buffer); };
const G = {}, O = {}, TEX = {}, CH = {};
const arr = d => ({ p: f32(d.p), n: f32(d.n), u: f32(d.u), c: d.c && f32(d.c), t: d.c && f32(d.t), k: d.c && f32(d.k), i: u32(d.i) });
window.geoFile = (n, url, L) => new Promise((ok, no) => { const x = new XMLHttpRequest(); x.open('GET', url); x.responseType = 'arraybuffer'; x.onerror = () => no('cannot read ' + url); x.onload = () => { let o = 0; const d = {}; for (const [k, m] of L) { d[k] = k === 'i' ? new Uint32Array(x.response, o, m) : new Float32Array(x.response, o, m); o += 4 * m; } ok(put(n, d)); }; x.send(); });
window.geo = (n, d) => put(n, arr(d));
const put = (n, d) => {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(d.p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(d.n, 3)); g.setAttribute('uv', new THREE.BufferAttribute(d.u, 2));
  if (d.c) { g.setAttribute('color', new THREE.BufferAttribute(d.c, 3)); g.setAttribute('pt', new THREE.BufferAttribute(d.t, 4)); g.setAttribute('c2', new THREE.BufferAttribute(d.k, 4)); }
  if (d.i.length > 200000) return split(n, g, d);
  g.setIndex(new THREE.BufferAttribute(d.i, 1)); g.computeBoundingSphere(); if (G[n]) G[n].dispose(); G[n] = g; for (const k in O) if (O[k].userData.g === n) O[k].geometry = g; return g.index.count / 3;
};
// a whole town in one piece is slow: cut it into 24 m tiles, only the ones in view are drawn
const split = (n, g, d) => {
  const m = new Map(), p = d.p, I = d.i, W = 24; for (let q = 0; q < I.length; q += 3) { const a = I[q] * 3, k = Math.floor(p[a] / W) + ',' + Math.floor(p[a + 1] / W); let l = m.get(k); if (!l) m.set(k, l = []); l.push(I[q], I[q + 1], I[q + 2]); }
  let j = 0; for (const l of m.values()) {
    const h = new THREE.BufferGeometry(); for (const k in g.attributes) h.setAttribute(k, g.attributes[k]); h.setIndex(new THREE.BufferAttribute(new Uint32Array(l), 1)); const b = new THREE.Box3(), v = new THREE.Vector3(); for (const i of l) b.expandByPoint(v.set(p[3 * i], p[3 * i + 1], p[3 * i + 2])); h.boundingSphere = b.getBoundingSphere(new THREE.Sphere()); G[n + '~' + j++] = h;
  }
  CH[n] = j; return j;
};
window.tex = (n, url) => new Promise(r => new THREE.TextureLoader().load(url, t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; TEX[n] = t; r(1); }));
window.frame = o => {
  for (const k in O) O[k].visible = false;
  const list = []; for (const q of o.obj) if (CH[q[0]]) for (let j = 0; j < CH[q[0]]; j++) list.push([q[0] + '~' + j, ...q.slice(1)]); else list.push(q);
  let i = 0; for (const [g, m, fx, sh, al, add] of list) {
    const kind = fx ? 'f' : al < 1 || add ? (add ? 'g' : 't') : 's', k = g + '#' + kind + (i++); let x = O[k];
    if (!x) { const mt = kind === 'f' ? new THREE.MeshLambertMaterial({ transparent: true, alphaTest: .02, polygonOffset: true, polygonOffsetFactor: -2 }) : kind === 's' ? MAT : patch(new (add ? THREE.MeshBasicMaterial : THREE.MeshLambertMaterial)({ vertexColors: true, side: THREE.DoubleSide, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, fog: !add }), add); x = new THREE.Mesh(G[g], mt); x.matrixAutoUpdate = false; x.userData.g = g; x.userData.k = kind; O[k] = x; S.add(x); }
    x.visible = true; x.matrix.fromArray(m); x.matrixWorldNeedsUpdate = true; x.castShadow = kind === 's' && sh !== 0; x.receiveShadow = kind !== 'g'; if (fx) { x.material.map = TEX[fx]; x.material.needsUpdate = !x.material.userData.ok; x.material.userData.ok = 1; } if (kind === 't' || kind === 'g') x.material.opacity = al;
  }
  for (const k in O) if (!O[k].visible && O[k].userData.k !== 's' && ++O[k].userData.idle > 400) { S.remove(O[k]); O[k].material.dispose(); delete O[k]; }
  const c = o.cam; C.fov = c.fov; C.position.set(...c.eye); C.up.set(...c.up); C.lookAt(...c.tgt); C.updateProjectionMatrix(); sky.position.copy(C.position);
  const e = o.env; UT.value = o.t || 0; UL.value = e.lit || 0; { const u = sky.material.uniforms; u.sd.value.set(...(e.disc || e.L)); u.sc.value.set(e.dc || '#000000'); u.st.value = e.stars || 0; u.sr.value = e.dr || .05; } const np = (o.pl || []).length; PL.forEach((l, j) => { l.visible = np > 0 && j < (np > 2 ? 6 : 2); const q = (o.pl || [])[j]; l.intensity = q ? q[4] : 0; if (q) { l.position.set(q[0], q[1], q[2]); l.color.set(q[3]); l.distance = q[5]; } }); sun.color.set(e.sun); sun.intensity = e.si; hemi.color.set(e.sky); hemi.groundColor.set(e.gnd); hemi.intensity = e.hi; S.fog.color.set(e.fog); S.fog.near = e.fn; S.fog.far = e.ff; sky.material.uniforms.a.value.set(e.s0); sky.material.uniforms.b.value.set(e.s1); sky.material.uniforms.c.value.set(e.s2);
  sun.target.position.set(...c.sh); sun.position.set(c.sh[0] + e.L[0] * 120, c.sh[1] + e.L[1] * 120, c.sh[2] + e.L[2] * 120); const r = c.sr, q = sun.shadow.camera; q.left = -r; q.right = r; q.top = r; q.bottom = -r; q.near = 1; q.far = 260; q.updateProjectionMatrix(); sun.target.updateMatrixWorld();
  rim.color.set(e.rim); rim.intensity = e.ri; rim.position.set(c.tgt[0] * 2 - c.eye[0], c.tgt[1] * 2 - c.eye[1], c.tgt[2] + 6); rim.target.position.set(...c.tgt); rim.target.updateMatrixWorld();
  R.toneMappingExposure = e.ex; R.render(S, C); return R.domElement.toDataURL('image/jpeg', .95);
};
window.ready = true;
