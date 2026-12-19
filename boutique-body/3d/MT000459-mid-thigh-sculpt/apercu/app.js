import {creer} from './visionneuse.js';
const $ = i => document.getElementById(i), calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
const TEINTES = [['Black', '#1D1B1D'], ['Cocoa', '#5B3A33'], ['Jasper', '#855F50'], ['Khaki', '#C9A58C']];
const VUES = [['face', 'Face'], ['troisquarts', 'Trois-quarts'], ['profil', 'Profil'], ['dos', 'Dos'], 0, ['encolure', 'Encolure'], ['bretelle', 'Bretelle'], ['galbe', 'Galbe'], ['ourlet', 'Ourlet']];
const RENDUS = [['cocoa_trois_quarts', 'Cocoa, trois-quarts'], ['cocoa_face', 'Cocoa, face'], ['cocoa_dos', 'Cocoa, dos'], ['noir_face', 'Black, face'], ['khaki_dos', 'Khaki, dos'], ['jasper_trois_quarts', 'Jasper, trois-quarts']];

$('teintes').innerHTML = TEINTES.map(([n, c]) => `<button id="t-${n}" data-n="${n}" aria-label="${n}" aria-pressed="${n === 'Cocoa'}"><i style="--c:${c}"></i></button>`).join('') + '<span id="nom" aria-live="polite">Cocoa</span>';
$('vues').innerHTML = VUES.map(v => v ? `<button id="v-${v[0]}" data-v="${v[0]}" aria-pressed="${v[0] === 'troisquarts'}">${v[1]}</button>` : '<hr>').join('');
$('galerie').innerHTML = RENDUS.map(([f, l]) => `<figure><img src="rendus/${f}.webp" width="1200" height="1500" alt="Body Mid-Thigh Sculpt, ${l}" loading="lazy"><figcaption>${l}</figcaption></figure>`).join('');
const G = $('galerie'), pas = s => G.scrollBy({left: s * (G.firstElementChild.offsetWidth + 14), behavior: calme ? 'auto' : 'smooth'});
$('prec').onclick = () => pas(-1); $('suiv').onclick = () => pas(1); G.onkeydown = e => { if (e.key === 'ArrowRight') { pas(1); e.preventDefault(); } if (e.key === 'ArrowLeft') { pas(-1); e.preventDefault(); } };

const marque = (b, q) => b.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', q(x)));
creer($('vue3d'), {url: 'hero.glb', taille: 2650188, couleur: 'Cocoa', calme, decalage: () => innerWidth < 640 ? .045 : .035, progres: p => { $('barre').firstElementChild.style.width = Math.round(p * 100) + '%'; }})
  .then(a => {
    window.api = a; window.pret = 1; $('attente').hidden = true; $('attente').setAttribute('aria-hidden', 'true');
    $('teintes').onclick = e => { const b = e.target.closest('button'); if (!b) return; a.changer(b.dataset.n); $('nom').textContent = b.dataset.n; marque($('teintes'), x => x === b); };
    $('vues').onclick = e => { const b = e.target.closest('button'); if (!b) return; a.vue(b.dataset.v); marque($('vues'), x => x === b); b.scrollIntoView({block: 'nearest', inline: 'center', behavior: calme ? 'auto' : 'smooth'}); };
    $('vue3d').addEventListener('manipule', () => { marque($('vues'), () => false); document.querySelector('.titre').classList.add('vu'); });
    a.vue('troisquarts', 2200);
  })
  .catch(e => { window.err = String(e); $('msg').textContent = "Le modèle 3D n'a pas pu s'afficher sur cet appareil. Les rendus ci-dessous montrent le même body."; $('barre').remove(); });
