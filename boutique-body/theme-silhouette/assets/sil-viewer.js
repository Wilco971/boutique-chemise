// CurveSonnet 3D studio: beige backdrop, soft light from the front left that follows the camera, live shade changes
import * as THREE from 'sil-three';
const DEG = Math.PI / 180, ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
// camera positions: azimuth, height (degrees), distance, target
const BASE = {front: [0, 3, 3.3, [0, .075, 0]], angle: [-36, 4, 3.3, [0, .075, 0]], side: [-90, 3, 3.3, [0, .075, 0]], back: [180, 3, 3.3, [0, .075, 0]], backangle: [146, 4, 3.3, [0, .075, 0]],
  neckline: [-10, 6, .98, [0, .37, .12]], strap: [166, 12, .72, [.125, .43, -.07]], seat: [168, 6, 1.45, [0, 0, -.10]], hem: [-28, 2, .95, [-.085, -.19, .06]], waist: [-34, 4, 1.15, [-.02, .19, .06]], hip: [-48, 4, 1.05, [-.07, .07, .05]], upperback: [172, 6, 1.1, [0, .30, -.06]], closure: [-14, 4, .82, [0, .17, .10]], lace: [-22, 2, .74, [-.09, -.235, .05]], arches: [-16, 4, 1.0, [0, .12, .10]], cup: [-26, 8, .86, [-.03, .35, .10]]};
export async function studio(box, {draco, calm = false, clear = false, offset = () => 0, zoom = true} = {}) {
  const gl = new THREE.WebGLRenderer({antialias: true, alpha: clear, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__test});
  gl.setPixelRatio(Math.min(devicePixelRatio || 1, innerWidth < 750 ? 2 : 1.75)); gl.setClearColor(0xE7DFD5, clear ? 0 : 1); gl.toneMapping = THREE.NoToneMapping;
  gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.VSMShadowMap; gl.shadowMap.autoUpdate = false; box.append(gl.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(20, 1, .05, 20), st = new THREE.Scene();
  const softbox = (w, h, x, y, z, i, c = 0xffffff) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide})); m.position.set(x, y, z); m.lookAt(0, 0, 0); st.add(m); };
  st.add(new THREE.Mesh(new THREE.SphereGeometry(8, 32, 16), new THREE.MeshBasicMaterial({color: new THREE.Color(0xE7E1DA).multiplyScalar(.47), side: THREE.BackSide})));
  softbox(3.4, 4.2, -3.6, 2.7, 4.2, 5.2, 0xfffaf3); softbox(3.6, 3.6, 4.6, .8, 3, .85, 0xfffaf6); softbox(1.6, 3.6, 3.4, 1.8, -4, 2.6, 0xfffaf4); softbox(1.4, 3.4, -4, 1, -3.2, 1.3); softbox(3, 3, 0, 5.2, .6, 1.5, 0xfffaf2);
  const pm = new THREE.PMREMGenerator(gl); scene.environment = pm.fromScene(st, .02).texture; scene.environmentIntensity = 1.04; pm.dispose();
  const rig = new THREE.Group(), key = new THREE.DirectionalLight(0xfff9f3, 1.22); scene.add(rig); key.position.set(-1.75, 1.75, 2.35); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 26; key.shadow.blurSamples = 25; key.shadow.bias = -.0006; key.shadow.normalBias = .004; Object.assign(key.shadow.camera, {left: -.62, right: .62, top: .72, bottom: -.72, near: 1, far: 6}); rig.add(key, key.target);
  const loader = new THREE.GLTFLoader(); if (draco) { const d = new THREE.DRACOLoader(); d.setDecoderConfig({type: 'js'}); d.decoderPaths.dep_js = draco; d.setWorkerLimit(2); loader.setDRACOLoader(d); }
  const aniso = Math.min(8, gl.capabilities.getMaxAnisotropy()), sweep = {uS: {value: 1}, uY: {value: new THREE.Vector2(-.40, .56)}};
  let model = null, live = [], names = [], now = 0, fade = null, VIEWS = BASE; const cache = new Map();

  // living fabric: a new shade slides down the garment
  const weave = (m, mats, cloth) => {
    const L = m.clone(), print = cloth && L.userData.printed, u = {uMapB: {value: null}, uCA: {value: new THREE.Color(1, 1, 1)}, uCB: {value: new THREE.Color(1, 1, 1)}, uS: sweep.uS, uY: sweep.uY, uTone: {value: null}, uImp: {value: new THREE.Vector2()}, uGain: {value: 1}, uFine: {value: null}, uAmp: {value: m.userData.amp ?? .44}, uStep: {value: new THREE.Vector2(...(m.userData.pas ?? [150, 130.8]))}};
    L.onBeforeCompile = s => {
      Object.assign(s.uniforms, u);
      s.vertexShader = (print ? 'attribute vec2 uv1;varying vec2 vImp;' : '') + 'varying float vHi;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvHi=(modelMatrix*vec4(transformed,1.)).y;' + (print ? 'vImp=uv1;' : ''));
      s.fragmentShader = (print ? 'varying vec2 vImp;uniform sampler2D uTone;uniform vec2 uImp;uniform float uGain;\nvec3 cloth(sampler2D t,float i,vec2 uv){return i>.5?texture2D(t,vImp).rgb*texture2D(uTone,uv).rgb*uGain:texture2D(t,uv).rgb;}\n' : '') + 'varying float vHi;uniform sampler2D uMapB,uFine;uniform vec3 uCA,uCB;uniform float uS,uAmp;uniform vec2 uY,uStep;\n' + s.fragmentShader
        .replace('#include <map_fragment>', `float kk=uS>=1.?1.:1.-smoothstep(-.035,.035,mix(uY.y+.04,uY.x-.04,uS)-vHi); ${print ? 'diffuseColor.rgb=mix(uCA*cloth(map,uImp.x,vMapUv),uCB*cloth(uMapB,uImp.y,vMapUv),kk);' : cloth ? 'diffuseColor.rgb=mix(uCA*texture2D(map,vMapUv).rgb,uCB*texture2D(uMapB,vMapUv).rgb,kk);' : m.map ? 'vec4 tx=texture2D(map,vMapUv); diffuseColor.rgb=mix(uCA,uCB,kk)*tx.rgb;' + (m.transparent ? 'diffuseColor.a=tx.a;' : '') : 'diffuseColor.rgb=mix(uCA,uCB,kk);'}`)
        .replace('#include <color_fragment>', L.vertexColors ? 'float occ=vColor.r; diffuseColor.rgb*=mix(1.,occ,.45);' : '')
        .replace('#include <aomap_fragment>', L.vertexColors ? 'reflectedLight.indirectDiffuse*=occ; reflectedLight.indirectSpecular*=mix(occ,1.,.2);\n#ifdef USE_SHEEN\nsheenSpecularIndirect*=occ;\n#endif\n' : '#include <aomap_fragment>')
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (cloth ? 'vec2 uk=vNormalMapUv*uStep; vec3 dn=texture2D(uFine,uk).xyz*2.-1.; normal=normalize(normal+tbn*vec3(dn.xy*uAmp,0.));' : ''));
    };
    L.customProgramCacheKey = () => [cloth, print, !!m.map, !!m.normalMap, L.vertexColors, m.transparent].join(); live.push({L, u, mats, cloth}); return L;
  };
  // skin: light sinks in a little, warm soft terminator
  const skin = (m, o, edge) => {
    const vc = o.geometry.attributes.color; m.vertexColors = !!vc && (vc.itemSize === 3 || !edge); if (edge) m.depthWrite = true;
    m.onBeforeCompile = s => {
      if (edge) { s.vertexShader = 'varying float vHi;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvHi=(modelMatrix*vec4(transformed,1.)).y;'); s.fragmentShader = 'varying float vHi;\n' + s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.a=min(smoothstep(.617,.560,vHi),smoothstep(-.572,-.440,vHi));'); }
      s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'float nl0=dot(geometryNormal,directLight.direction); vec3 w0=vec3(.34,.12,.07); vec3 irradiance=clamp((nl0+w0)/(1.+w0),0.,1.)*directLight.color;'));
    }; m.customProgramCacheKey = () => 'skin' + edge + m.vertexColors;
  };
  const fetchModel = async (url, progress) => {
    if (cache.has(url)) { progress?.(1); return cache.get(url).slice(0); }
    const r = await fetch(url); if (!r.ok) throw new Error('model unavailable'); const size = +r.headers.get('content-length') || 850000, rd = r.body.getReader(), parts = []; let got = 0;
    for (;;) { const {done, value} = await rd.read(); if (done) break; parts.push(value); got += value.length; progress?.(Math.min(.97, got / size)); }
    let b = await new Blob(parts).arrayBuffer(); if (new Uint8Array(b, 0, 1)[0] === 123) b = Uint8Array.from(atob(JSON.parse(new TextDecoder().decode(b)).glb), c => c.charCodeAt(0)).buffer; cache.set(url, b); if (cache.size > 4) cache.delete(cache.keys().next().value); return b.slice(0);
  };
  const api = {gl, scene, cam, calm, VIEWS, get shade() { return names[now]; }, get shades() { return names; }};
  api.load = async (url, {shade, views = {}, progress} = {}) => {
    const g = await loader.parseAsync(await fetchModel(url, progress), ''), P = g.parser, J = P.json, keep = live; live = []; let fine = null, tone = null, gain = 1; const byName = n => P.getDependency('texture', J.textures.findIndex(t => t.name === n || J.images[t.source ?? t.extensions?.EXT_texture_webp?.source]?.name === n));
    const nm = g.userData.gltfExtensions.KHR_materials_variants.variants.map(v => v.name);
    for (const [i, me] of J.meshes.entries()) {
      const o = g.scene.getObjectByName(J.nodes.find(n => n.mesh === i).name), v = me.primitives[0].extensions?.KHR_materials_variants; if (!o) continue; const n = o.name;
      if (v) {
        const mats = []; for (const mp of v.mappings) { const mt = await P.getDependency('material', mp.material); for (const k of mp.variants) mats[k] = mt; }
        if (n === 'Body_maille') { const im = mats.filter(m => m.userData.ton !== undefined); if (im.length) { tone = await byName(im[0].userData.ton); gain = im[0].userData.gain; for (const m of im) { m.map.channel = 0; m.map.wrapS = m.map.wrapT = THREE.RepeatWrapping; } mats.forEach(m => { m.userData.printed = true; }); } fine = mats[0].userData.fine ? await byName(mats[0].userData.fine) : fine; }
        else if (n === 'Body_ourlets' && !fine) fine = mats[1].normalMap;
        o.material = weave(mats[0], mats, n === 'Body_maille'); o.material.vertexColors = !!o.geometry.attributes.color;
      } else if (n.startsWith('Corps')) skin(o.material, o, n.startsWith('Corps_')); else if (o.geometry.attributes.color) o.material.vertexColors = true;
      o.castShadow = !n.startsWith('Corps_') && n !== 'Body_dentelle'; o.receiveShadow = true; for (const k of ['map', 'normalMap', 'roughnessMap', 'aoMap']) if (o.material[k]) o.material[k].anisotropy = aniso;
    }
    for (const v of live) if (v.cloth) { const t = fine.clone(); t.repeat.set(1, 1); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso; t.needsUpdate = true; v.u.uFine.value = t; v.u.uTone.value = tone; v.u.uGain.value = gain; v.mats.forEach(m => { if (m.map) m.map.anisotropy = aniso; }); }
    const old = model; model = g.scene; names = nm; now = Math.max(0, nm.findIndex(x => x.toLowerCase() === String(shade ?? '').toLowerCase().replace(/-/g, ' '))); set(now, now); blend(1); sweep.uS.value = 1; fade = null; VIEWS = {...BASE, ...views}; api.VIEWS = VIEWS; if (gl.compileAsync) { scene.add(model); model.visible = !old; await gl.compileAsync(scene, cam); model.visible = true; } else scene.add(model);
    if (old) { scene.remove(old); old.traverse(x => { if (x.isMesh) { x.geometry.dispose(); for (const k of ['map', 'normalMap', 'aoMap', 'roughnessMap']) x.material[k]?.dispose(); x.material.dispose(); } }); for (const v of keep) v.mats.forEach(m => { m.map?.dispose(); m.normalMap?.dispose(); m.dispose(); }); }
    progress?.(1); gl.shadowMap.needsUpdate = true; ask(); box.classList.add('live'); return api;
  };
  const set = (a, b) => { for (const v of live) { const A = v.mats[a], B = v.mats[b]; if (v.cloth) { v.L.map = A.map; v.u.uMapB.value = B.map; v.u.uImp.value.set(A.userData.ton !== undefined ? 1 : 0, B.userData.ton !== undefined ? 1 : 0); } v.u.uCA.value.copy(A.color); v.u.uCB.value.copy(B.color); v.A = A; v.B = B; } };
  const blend = k => { for (const v of live) { if (v.L.sheenColor && v.A.sheenColor) v.L.sheenColor.copy(v.A.sheenColor).lerp(v.B.sheenColor, k); if (v.A.specularIntensity !== undefined) v.L.specularIntensity = v.A.specularIntensity + (v.B.specularIntensity - v.A.specularIntensity) * k; } };
  api.paint = (n, d = 1000) => { const j = names.findIndex(x => x.toLowerCase() === n.toLowerCase().replace(/-/g, ' ')); if (j < 0 || j === now) return; set(now, j); now = j; sweep.uS.value = 0; fade = {t: performance.now(), d: api.calm ? 1 : d}; ask(); };
  // camera
  const co = new THREE.OrbitControls(cam, gl.domElement); Object.assign(co, {enableDamping: true, dampingFactor: .07, enablePan: false, enableZoom: zoom, minDistance: .5, maxDistance: 4.1, minPolarAngle: 62 * DEG, maxPolarAngle: 104 * DEG, rotateSpeed: .75, zoomSpeed: .8, autoRotateSpeed: 1.1}); gl.domElement.style.touchAction = 'pan-y';
  let fly = null, W = 1, H = 1; const fit = () => cam.aspect < 1 ? Math.max(1.15, .74 / cam.aspect) : 1.05;
  const at = v => { const [a, e, d, t] = VIEWS[v] ?? VIEWS.angle, k = d > 3 ? fit() : Math.max(1, .8 * fit()); return {T: new THREE.Vector3(...t), az: a * DEG, el: e * DEG, d: d * k}; };
  const put = p => { cam.position.set(Math.sin(p.az) * Math.cos(p.el), Math.sin(p.el), Math.cos(p.az) * Math.cos(p.el)).multiplyScalar(p.d).add(p.T); co.target.copy(p.T); };
  const read = () => { const v = cam.position.clone().sub(co.target), d = v.length(); return {T: co.target.clone(), az: Math.atan2(v.x, v.z), el: Math.asin(v.y / d), d}; };
  const mix = (a, b, e) => ({T: a.T.clone().lerp(b.T, e), az: a.az + (b.az - a.az) * e, el: a.el + (b.el - a.el) * e, d: a.d + (b.d - a.d) * e});
  api.at = at; api.mix = mix; api.put = p => { fly = null; put(p); ask(); };
  api.view = (n, d = 1400) => { const b = at(n), a = read(); let q = b.az - a.az; q -= Math.round(q / (2 * Math.PI)) * 2 * Math.PI; b.az = a.az + q; co.maxDistance = Math.max(4.1, 4.1 * fit()); if (api.calm || !d) { put(b); co.update(); ask(); return; } co.autoRotate = false; fly = {a, b, t: performance.now(), d}; ask(); };
  api.spin = on => { co.autoRotate = on && !api.calm; ask(); }; api.controls = co;
  co.addEventListener('start', () => { fly = null; co.autoRotate = false; box.classList.add('used'); box.dispatchEvent(new Event('handled')); }); co.addEventListener('change', () => ask());
  // draw on demand only
  let due = false, lit = 99, seen = true; const ask = () => { if (!due && seen) { due = true; requestAnimationFrame(draw); } };
  const draw = () => {
    due = false; const t = performance.now(); let more = false;
    if (fly) { const k = Math.min(1, (t - fly.t) / fly.d); put(mix(fly.a, fly.b, ease(k))); if (k < 1) more = true; else fly = null; }
    if (fade) { const k = Math.min(1, (t - fade.t) / fade.d); sweep.uS.value = k >= 1 ? 1 : ease(k) * .999; blend(ease(k)); if (k < 1) more = true; else fade = null; }
    if (co.enabled && (co.update() || co.autoRotate)) more = true; else if (!co.enabled) cam.lookAt(co.target);
    const az = Math.atan2(cam.position.x - co.target.x, cam.position.z - co.target.z); rig.rotation.y = az; scene.environmentRotation.set(0, az, 0); if (Math.abs(az - lit) > .004) { lit = az; gl.shadowMap.needsUpdate = true; }
    if (model) gl.render(scene, cam); if (more) ask();
  };
  const size = () => { W = box.clientWidth; H = box.clientHeight; if (!W || !H) return; cam.aspect = W / H; const o = offset(W, H), [ox, oy] = Array.isArray(o) ? o : [0, o]; cam.setViewOffset(W, H, ox * W, oy * H, W, H); cam.updateProjectionMatrix(); gl.setSize(W, H); co.maxDistance = Math.max(4.1, 4.1 * fit()); ask(); };
  new ResizeObserver(size).observe(box); size(); put(at('angle')); co.update(); new IntersectionObserver(e => { seen = e[0].isIntersecting; if (seen) ask(); }, {rootMargin: '100px'}).observe(box);
  Object.assign(api, {draw, size, ask, read, fit}); return api;
}
// camera presets per model
export const DETAILS = {
  midthigh: ['neckline', 'strap', 'seat', 'hem'], brief: ['neckline', 'strap', 'seat', 'hip'], thong: ['neckline', 'strap', 'seat', 'hip'], boyshort: ['cup', 'upperback', 'seat', 'hip'], strong: ['cup', 'upperback', 'seat', 'hem'], plunge: ['cup', 'upperback', 'seat', 'hip'], backless: ['cup', 'upperback', 'waist', 'seat'], highback: ['arches', 'upperback', 'seat', 'hem'], firm: ['closure', 'upperback', 'seat', 'lace'], fullbody: ['closure', 'upperback', 'seat', 'lace'], cincher: ['closure', 'waist', 'upperback']};
