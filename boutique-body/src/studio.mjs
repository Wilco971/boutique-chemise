import {products,shades} from './catalog.mjs';
import {icon} from './icons.mjs';

export const orbit=`<svg viewBox="0 0 42 32" width="38" height="30" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<path d="M21 27C10 27 2 24 2 19s8-8 19-8 19 3 19 8c0 3-4 5-9 6M16 23l5 4-5 4"/>
<path d="M13 6 21 2l8 4v10l-8 4-8-4ZM13 6l8 4 8-4m-8 4v10" fill="none"/></svg>`;
export const studioLaunch=(model,compact=false)=>`<a href="#studio" class="view-3d" data-model-link="${model}" aria-label="Explore in 3D · ${products[model].name}">${compact?orbit+'3D':`<span>${orbit}</span>Explore in 3D`}</a>`;

const studies={
  backless:{
    label:'Backless',title:'The Backless',shop:'Shop the backless',prefix:'form-',
    views:[
      ['Front','Slim straps frame a soft scoop neckline.'],
      ['Waist','The knit follows the waist in one continuous panel.'],
      ['Low back','The back dips below the shoulder blades for low-cut dresses.'],
      ['Thong','A narrow back leaves more of the hip uncovered.']
    ]
  },
  highback:{
    label:'High back',title:'The High‑Back',shop:'Shop the high back',prefix:'form-highback-',
    views:[
      ['Front','The front curves under the bust, leaving room for your own bra.'],
      ['Waist','Curved knit lines trace the waist and sweep out toward the hips.'],
      ['Back','The higher panel extends up the back between the straps.'],
      ['Shorts','The short legs cover the upper thighs and finish with a narrow band.']
    ]
  }
};
const sketch=model=>`<svg width="20" height="26" viewBox="0 0 24 31" fill="none" stroke="currentColor" stroke-width="1.45" stroke-linejoin="round" aria-hidden="true">
  <path d="M5 9V2h2v5m10 0V2h2v7M${model==='backless'?'5 7C8 5 10 7 12 8c2-1 4-3 7-1 0 4-2 6-2 9s3 4 3 6c-3 0-5 3-6.5 7h-3C9 25 7 22 4 22c0-2 3-3 3-6S5 11 5 7Z':'5 7l2-1v4c0 2 10 2 10 0V6l2 1c0 4-2 7-2 9 0 3 4 4 3 13h-7l-1-6-1 6H4c-1-9 3-10 3-13 0-2-2-5-2-9Z'}"/></svg>`;
export function studio(page='index'){
  const model=page==='index'?'backless':page;
  const {title,views,prefix,shop}=studies[model];
  return `<section class="atelier" id="studio" data-model="${model}" aria-labelledby="study-title">
  <script type="application/json" id="study-data">${JSON.stringify(studies).replaceAll('<','\\u003c')}</script>
  <div class="studio-layout wrap">
    <div class="studio-copy">
      <p class="eyebrow">The 360° view</p>
      <h2 id="study-title"><span>${title}</span> <em>Bodysuit.</em></h2>
      <div class="model-picker" role="group" aria-label="Choose a cut">
      ${Object.entries(studies).map(([k,s])=>`<button type="button" aria-pressed="${k===model}" data-model-choice="${k}">${sketch(k)}${s.label}</button>`).join('')}
      </div>
      <div class="studio-tones" role="group" aria-label="Silhouette color">
      ${Object.entries(shades).map(([name,value],i)=>`<button aria-label="${name}" data-fabric="${name}" aria-pressed="${i===0}" style="--swatch:${value}"><i></i></button>`).join('')}
      <span class="tone-label">Black</span></div>
    </div>
    <div class="sculpt">
      <div class="viewport">
        <img class="poster" src="assets/${prefix}black-0.webp" loading="lazy" alt="${title} Bodysuit in Black, front design illustration" width="680" height="880">
        <canvas width="680" height="880" aria-label="Rotate the bodysuit with the left and right arrow keys" hidden></canvas>
      </div>
      <div class="spin-note">${orbit}<span>Choose an angle</span>
        <button type="button" class="spin-toggle" hidden>Play 360°</button>
      </div>
    </div>
    <div class="studio-notes">
      <div class="angles" role="group" aria-label="View a detail">
        ${views.map(([name],i)=>`<button data-angle="${i}" aria-pressed="${!i}">${name}</button>`).join('')}
      </div>
      <div class="angle-detail" aria-live="polite">
        <p>${views[0][1]}</p>
      </div>
      <a class="btn light" id="studio-shop" href="${page===model?'#buy':model+'.html'}"><span>${page===model?'Choose my size':shop}</span> ${icon('arrow')}</a>
      <small>Design illustration · Final fit may vary</small>
    </div>
  </div>
</section>`;
}
