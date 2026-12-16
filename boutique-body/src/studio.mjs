import {shades} from './catalog.mjs';
import {icon} from './icons.mjs';

export const orbit=`<svg viewBox="0 0 42 32" width="38" height="30" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<path d="M21 27C10 27 2 24 2 19s8-8 19-8 19 3 19 8c0 3-4 5-9 6M16 23l5 4-5 4"/>
<path d="M13 6 21 2l8 4v10l-8 4-8-4ZM13 6l8 4 8-4m-8 4v10" fill="none"/></svg>`;
export const studioLaunch=`<a href="#studio" class="view-3d"><span>${orbit}</span>Explore in 3D</a>`;

const areas=[
  ['Front','Slim straps frame a soft scoop neckline.'],
  ['Waist','The knit follows the waist in one continuous panel.'],
  ['Low back','The back dips below the shoulder blades for low-cut dresses.'],
  ['Thong','A narrow back leaves more of the hip uncovered.']
];

export const studio=(home=false)=>`<section class="atelier" id="studio" aria-label="The Backless Bodysuit, design study">
  <div class="studio-layout wrap">
    <div class="studio-copy">
      <p class="eyebrow">The 360° view</p>
      <h2>The Backless <em>Bodysuit.</em></h2>
      <div class="studio-tones" role="group" aria-label="Silhouette color">
      ${Object.entries(shades).map(([name,value],i)=>`<button aria-label="${name}" data-fabric="${name}" aria-pressed="${i===0}" style="--swatch:${value}"><i></i></button>`).join('')}
      <span class="tone-label">Black</span></div>
    </div>
    <div class="sculpt">
      <div class="viewport">
        <img class="poster" src="assets/form-black-0.webp" loading="lazy" alt="Black bodysuit, front design illustration" width="680" height="880">
        <canvas width="680" height="880" aria-label="Rotate the bodysuit with the left and right arrow keys" hidden></canvas>
      </div>
      <div class="spin-note">${orbit}<span>Choose an angle</span></div>
    </div>
    <div class="studio-notes">
      <div class="angles" role="group" aria-label="View a detail">
        ${areas.map(([name,desc],i)=>`<button data-angle="${i}" aria-pressed="${!i}">${name}</button>`).join('')}
      </div>
      <div class="angle-detail" aria-live="polite">
        ${areas.map(([,desc],i)=>`<p ${i?'hidden':''}>${desc}</p>`).join('')}
      </div>
      <a class="btn light" id="studio-shop" href="${home?'backless.html':'#buy'}">${home?'Shop the backless':'Choose my size'} ${icon('arrow')}</a>
      <small>Design illustration · Final fit may vary</small>
    </div>
  </div>
</section>`;
