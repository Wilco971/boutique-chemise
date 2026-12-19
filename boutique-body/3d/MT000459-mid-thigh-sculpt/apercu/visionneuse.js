// Visionneuse 3D CurveSonnet : studio beige, lumière avant-gauche solidaire de la vue, 4 coloris
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';

const FOND = 0xE7DFD5, DEG = Math.PI / 180;
const VUES = {            // azimut, hauteur (degrés), distance, cible
  face: [0, 3, 3.3, [0, .075, 0]], troisquarts: [-36, 4, 3.3, [0, .075, 0]], profil: [-90, 3, 3.3, [0, .075, 0]], dos: [180, 3, 3.3, [0, .075, 0]],
  encolure: [-10, 6, .98, [0, .37, .12]], bretelle: [166, 12, .72, [.125, .43, -.07]], galbe: [168, 6, 1.45, [0, .0, -.10]], ourlet: [-28, 2, .95, [-.085, -.19, .06]]
};
const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

export async function creer(boite, {url, taille = 0, couleur = 'Cocoa', decalage = () => 0, calme = false, draco = '', progres = () => {}} = {}) {
  const gl = new THREE.WebGLRenderer({antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__test});
  gl.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); gl.setClearColor(FOND, 1);
  gl.toneMapping = THREE.NoToneMapping;
  gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.VSMShadowMap; gl.shadowMap.autoUpdate = false;
  boite.append(gl.domElement);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(20, 1, .05, 20);

  // --- studio : grandes boîtes à lumière douces, transformées en reflets
  const st = new THREE.Scene(), panneau = (w, h, x, y, z, i, c = 0xffffff) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({color: new THREE.Color(c).multiplyScalar(i), side: THREE.DoubleSide})); m.position.set(x, y, z); m.lookAt(0, 0, 0); st.add(m);
  };
  st.add(new THREE.Mesh(new THREE.SphereGeometry(8, 32, 16), new THREE.MeshBasicMaterial({color: new THREE.Color(0xE7E1DA).multiplyScalar(.47), side: THREE.BackSide})));
  panneau(3.4, 4.2, -3.6, 2.7, 4.2, 5.2, 0xfffaf3); panneau(3.6, 3.6, 4.6, .8, 3.0, .85, 0xfffaf6);
  panneau(1.6, 3.6, 3.4, 1.8, -4.0, 2.6, 0xfffaf4); panneau(1.4, 3.4, -4.0, 1.0, -3.2, 1.3); panneau(3, 3, 0, 5.2, .6, 1.5, 0xfffaf2);
  const pm = new THREE.PMREMGenerator(gl); scene.environment = pm.fromScene(st, .02).texture; scene.environmentIntensity = 1.04;
  const rig = new THREE.Group(); scene.add(rig);
  const cle = new THREE.DirectionalLight(0xfff9f3, 1.22); cle.position.set(-1.75, 1.75, 2.35); cle.castShadow = true;
  cle.shadow.mapSize.set(1024, 1024); cle.shadow.radius = 26; cle.shadow.blurSamples = 25; cle.shadow.bias = -.0006; cle.shadow.normalBias = .004;
  Object.assign(cle.shadow.camera, {left: -.62, right: .62, top: .72, bottom: -.72, near: 1, far: 6}); rig.add(cle, cle.target);

  // --- chargement avec progression réelle
  const rep = await fetch(url); if (!rep.ok) throw new Error('modèle introuvable'); const lect = rep.body.getReader(), morceaux = []; let recu = 0;
  for (;;) { const {done, value} = await lect.read(); if (done) break; morceaux.push(value); recu += value.length; progres(taille ? Math.min(1, recu / taille) : 0, recu); }
  let buf = await new Blob(morceaux).arrayBuffer(); const lecteur = new GLTFLoader();
  if (url.endsWith('.json')) buf = Uint8Array.from(atob(JSON.parse(new TextDecoder().decode(buf)).glb), c => c.charCodeAt(0)).buffer;   // modèle transporté en texte
  if (draco) { const {DRACOLoader} = await import('three/addons/loaders/DRACOLoader.js'); lecteur.setDRACOLoader(new DRACOLoader().setDecoderPath(draco)); }   // fichier compressé : décodeur fourni par la page
  const g = await lecteur.parseAsync(buf, ''), P = g.parser;
  const noms = g.userData.gltfExtensions.KHR_materials_variants.variants.map(v => v.name), aniso = Math.min(8, gl.capabilities.getMaxAnisotropy());
  const vives = []; let maille = null, fine = null; const partage = {uS: {value: 1}, uY: {value: new THREE.Vector2(-.40, .56)}};

  // --- matière vivante : fondu de couleur qui descend le long du body
  const vivre = (m, mats, estMaille) => {
    const L = m.clone(), u = {uMapB: {value: null}, uCA: {value: new THREE.Color(1, 1, 1)}, uCB: {value: new THREE.Color(1, 1, 1)}, uS: partage.uS, uY: partage.uY, uFine: {value: null}, uAmp: {value: .44}};
    L.onBeforeCompile = s => {
      Object.assign(s.uniforms, u);
      s.vertexShader = 'varying float vHaut;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvHaut=(modelMatrix*vec4(transformed,1.)).y;');
      s.fragmentShader = 'varying float vHaut;uniform sampler2D uMapB,uFine;uniform vec3 uCA,uCB;uniform float uS,uAmp;uniform vec2 uY;\n' + s.fragmentShader
        .replace('#include <map_fragment>', `float kk=1.-smoothstep(-.035,.035,vHaut-mix(uY.y+.04,uY.x-.04,1.-uS)); kk=uS>=1.?1.:1.-smoothstep(-.035,.035,mix(uY.y+.04,uY.x-.04,uS)-vHaut);
          ${estMaille ? 'diffuseColor.rgb=mix(texture2D(map,vMapUv).rgb,texture2D(uMapB,vMapUv).rgb,kk);' : (m.map ? 'diffuseColor.rgb=mix(uCA,uCB,kk)*texture2D(map,vMapUv).rgb;' : 'diffuseColor.rgb=mix(uCA,uCB,kk);')}`)
        .replace('#include <color_fragment>', L.vertexColors ? 'float occ=vColor.r; diffuseColor.rgb*=mix(1.,occ,.45);' : '')
        .replace('#include <aomap_fragment>', L.vertexColors ? 'reflectedLight.indirectDiffuse*=occ; reflectedLight.indirectSpecular*=mix(occ,1.,.2); #ifdef USE_SHEEN\nsheenSpecularIndirect*=occ;\n#endif\n'.replace(' #ifdef','\n#ifdef') : '#include <aomap_fragment>')
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (estMaille ? 'vec2 uk=vNormalMapUv*vec2(150.,130.8); vec3 dn=texture2D(uFine,uk).xyz*2.-1.; normal=normalize(normal+tbn*vec3(dn.xy*uAmp,0.));' : ''));
    };
    L.customProgramCacheKey = () => (estMaille ? 'maille' : 'fin') + (m.map ? 'm' : '') + (m.normalMap ? 'n' : '') + (L.vertexColors ? 'v' : '');
    vives.push({L, u, mats, estMaille}); return L;
  };
  const boites = [];
  for (const [i, me] of P.json.meshes.entries()) {
    const pr = me.primitives[0], v = pr.extensions?.KHR_materials_variants; let o = null; g.scene.traverse(x => { if (x.isMesh && x.name === P.json.nodes.find(n => n.mesh === i).name) o = x; }); if (!o) continue;
    if (v) {
      const mats = []; for (const mp of v.mappings) { const mt = await P.getDependency('material', mp.material); for (const k of mp.variants) mats[k] = mt; }
      o.material = vivre(mats[1], mats, o.name === 'Body_maille'); o.material.vertexColors = !!o.geometry.attributes.color; if (o.name === 'Body_ourlets') fine = mats[1].normalMap;
    } else {
      // peau : la lumière pénètre un peu, terminateur doux et chaud
      const m = o.material, fondu = o.name.startsWith('Corps_'); if (fondu) { m.vertexColors = false; m.depthWrite = true; } m.onBeforeCompile = s => { if (fondu) { s.vertexShader = 'varying float vHaut;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvHaut=(modelMatrix*vec4(transformed,1.)).y;'); s.fragmentShader = 'varying float vHaut;\n' + s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\nfloat fz=min(smoothstep(.617,.560,vHaut),smoothstep(-.572,-.440,vHaut)); diffuseColor.a=fz;'); } s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'float nl0=dot(geometryNormal,directLight.direction); vec3 w0=vec3(.34,.12,.07); vec3 irradiance=clamp((nl0+w0)/(1.+w0),0.,1.)*directLight.color;')); }; m.customProgramCacheKey = () => 'peau' + fondu;
    }
    o.castShadow = !o.name.startsWith('Corps_'); o.receiveShadow = true; boites.push(o);
    for (const k of ['map', 'normalMap', 'roughnessMap', 'aoMap']) if (o.material[k]) o.material[k].anisotropy = aniso;
  }
  for (const v of vives) if (v.estMaille) { const t = fine.clone(); t.repeat.set(1, 1); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso; t.needsUpdate = true; v.u.uFine.value = t; v.mats.forEach(m => { m.map.anisotropy = aniso; }); }
  scene.add(g.scene);

  // --- couleurs
  let actuel = Math.max(0, noms.indexOf(couleur)), bal = null;
  const poser = (a, b) => { for (const v of vives) { const A = v.mats[a], B = v.mats[b]; if (v.estMaille) { v.L.map = A.map; v.u.uMapB.value = B.map; } v.u.uCA.value.copy(A.color); v.u.uCB.value.copy(B.color); v.A = A; v.B = B; } };
  const meler = k => { for (const v of vives) { if (v.L.sheenColor && v.A.sheenColor) v.L.sheenColor.copy(v.A.sheenColor).lerp(v.B.sheenColor, k); if (v.A.specularIntensity !== undefined) v.L.specularIntensity = v.A.specularIntensity + (v.B.specularIntensity - v.A.specularIntensity) * k; } };
  poser(actuel, actuel); meler(1);
  const api = {noms, calme, get couleur() { return noms[actuel]; }};
  api.changer = (n, d = 1100) => { const j = noms.indexOf(n); if (j < 0 || j === actuel) return; poser(actuel, j); actuel = j; partage.uS.value = 0; bal = {t: performance.now(), d: api.calme ? 1 : d}; demande(); };

  // --- caméra
  const co = new OrbitControls(cam, gl.domElement); Object.assign(co, {enableDamping: true, dampingFactor: .07, enablePan: false, minDistance: .55, maxDistance: 4.1, minPolarAngle: 62 * DEG, maxPolarAngle: 104 * DEG, rotateSpeed: .75, zoomSpeed: .8, autoRotateSpeed: 1.1});
  let vol = null; const cad = () => cam.aspect < 1 ? Math.max(1.2, .74 / cam.aspect) : 1.05;
  const place = v => { const [a, e, d, t] = VUES[v], k = d > 3 ? cad() : Math.max(1, .8 * cad()); const T = new THREE.Vector3(...t), az = a * DEG, el = e * DEG; return {T, az, el, d: d * k}; };
  const poserCam = p => { cam.position.set(Math.sin(p.az) * Math.cos(p.el), Math.sin(p.el), Math.cos(p.az) * Math.cos(p.el)).multiplyScalar(p.d).add(p.T); co.target.copy(p.T); };
  const etat = () => { const v = cam.position.clone().sub(co.target), d = v.length(); return {T: co.target.clone(), az: Math.atan2(v.x, v.z), el: Math.asin(v.y / d), d}; };
  api.vue = (n, d = 1500) => { const b = place(n), a = etat(); let q = b.az - a.az; q -= Math.round(q / (2 * Math.PI)) * 2 * Math.PI; b.az = a.az + q; co.maxDistance = Math.max(4.1, 4.1 * cad()); if (api.calme || !d) { poserCam(b); co.update(); demande(); return; } co.autoRotate = false; vol = {a, b, t: performance.now(), d}; demande(); };
  api.tourner = on => { co.autoRotate = on && !api.calme; demande(); };
  co.addEventListener('start', () => { vol = null; co.autoRotate = false; boite.dispatchEvent(new Event('manipule')); }); co.addEventListener('change', () => demande());

  // --- dessin à la demande
  let prevu = false, azOmbre = 99; const demande = () => { if (!prevu) { prevu = true; requestAnimationFrame(image); } };
  const image = () => {
    prevu = false; const t = performance.now(); let encore = false;
    if (vol) { const k = Math.min(1, (t - vol.t) / vol.d), e = ease(k), {a, b} = vol; poserCam({T: a.T.clone().lerp(b.T, e), az: a.az + (b.az - a.az) * e, el: a.el + (b.el - a.el) * e, d: a.d + (b.d - a.d) * e}); if (k < 1) encore = true; else vol = null; }
    if (bal) { const k = Math.min(1, (t - bal.t) / bal.d); partage.uS.value = k >= 1 ? 1 : ease(k) * .999; meler(ease(k)); if (k < 1) encore = true; else bal = null; }
    if (co.update() || co.autoRotate) encore = true;
    const az = Math.atan2(cam.position.x - co.target.x, cam.position.z - co.target.z); rig.rotation.y = az; scene.environmentRotation.set(0, az, 0);
    if (Math.abs(az - azOmbre) > .004) { azOmbre = az; gl.shadowMap.needsUpdate = true; }
    gl.render(scene, cam); if (encore) demande();
  };
  const dim = () => { const w = boite.clientWidth, h = boite.clientHeight; if (!w || !h) return; const tete = cam.aspect; cam.aspect = w / h; cam.setViewOffset(w, h, 0, decalage() * h, w, h); cam.updateProjectionMatrix(); gl.setSize(w, h); if (Math.abs(tete - cam.aspect) > .2 && !vol) { const e = etat(); if (e.d > 2.6) { co.maxDistance = Math.max(4.1, 4.1 * cad()); } } demande(); };
  new ResizeObserver(dim).observe(boite); dim(); poserCam(calme ? place('troisquarts') : {...place('troisquarts'), az: -80 * DEG}); co.maxDistance = Math.max(4.1, 4.1 * cad()); co.update();
  Object.assign(api, {gl, scene, cam, co, image, dim, demande}); demande(); return api;
}
