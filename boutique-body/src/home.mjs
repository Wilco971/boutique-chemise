import {studio,studioLaunch} from './studio.mjs';
import {products,prices,usd,shades} from './catalog.mjs';
import {keys,link,photo,cta,drawer} from './layout.mjs';
import {quickChart,configurator,orderSizes} from './fit.mjs';
import {icon} from './icons.mjs';

export const saveButton=k=>`<button type="button" class="tool save" aria-label="Save ${products[k].name}" data-save="${k}" aria-pressed="false">${icon('heart')}</button>`;
const findFit=`<button type="button" class="under" data-open="fit-guide">${icon('ruler')} Find my size</button>`;
const campaign=[
  {image:'campaign',label:'Seamless shapewear',heading:'Made for<br><em>your curves.</em>',
   alt:'The low scoop back and thin straps of the Black bodysuit',
   text:`Two cuts. Three shades. From ${usd(prices.single)}.`,cta:'Shop bodysuits',url:'#collection'},
  {image:'evening',label:'The backless edit',heading:'Go low<br><em>in the back.</em>',
   alt:'A champagne satin dress with a low, draped back',
   text:'Slim straps and a low scoop for evening dresses.',cta:'Shop the backless',url:'backless.html'},
  {image:'day',label:'The high-back edit',heading:'Under your<br><em>denim.</em>',
   alt:'A cream tank top tucked into jeans',
   text:'A higher back, a short leg and room for your own bra.',cta:'Shop the high back',url:'highback.html'}
];
const hero=`<section class="hero" aria-label="Collection highlights" aria-roledescription="carousel">
  ${campaign.map(({image,label,heading,alt,text,cta:button,url},i)=>{
    const h=i?'h2':'h1';
    return `<div class="scene ${image}" aria-label="${i+1} of ${campaign.length}" role="group" aria-roledescription="slide" ${i?'hidden':''}>
    ${i?photo(image,alt+' · AI campaign illustration',false,'(max-width:799px) 170vw, 100vw'):
    `<div class="billboard" aria-hidden="true"><img src="assets/lettering.svg" alt="" width="1014" height="110"></div>
    <picture><source media="(max-width:480px)" srcset="assets/muse-sm.webp" width="660" height="990"><img class="hero-model" width="1024" height="1536" src="assets/muse.webp" srcset="assets/muse-sm.webp 660w, assets/muse.webp 1024w" sizes="(max-width:799px) 116vw, 50vw" alt="${alt} · AI illustration" fetchpriority="high"></picture>
    ${studioLaunch('backless')}`}
    <div class="hero-copy"><p class="eyebrow">${label} <span></span> XS–5XL</p>
    <${h}>${heading}</${h}>
    <p>${text}</p>
    <div class="actions">${cta(url,button,'light')}${findFit}</div></div></div>`;
  }).join('')}
  <div class="scene-nav">
    <button class="tool" aria-label="Previous look" data-move="-1">${icon('left')}</button>
    <button class="tool" aria-label="Next look" data-move="1">${icon('arrow')}</button>
    <span id="look-count" aria-live="polite" aria-atomic="true">01</span><i></i>03
  </div>
  <small class="credit">AI campaign illustration</small>
</section>`;
const trust=`<div class="trust">
${link('size-guide.html',icon('ruler')+'<span>Measurements by size</span>')}
${link('shipping.html',icon('truck')+`<span>Free U.S. shipping ${usd(prices.freeShipping)}+</span>`)}
${link('shipping.html#returns',icon('guarantee')+'<span>60-Day Fit Guarantee</span>')}
</div>`;

function card(k) {
  const low=k==='backless',p=products[k];
  return `<article class="card" data-card="${k}">
    ${saveButton(k)}<div class="card-img">
      <a href="${k}.html" data-detail>
        <div class="portrait">${photo(k,p.cut+' silhouette in Black, AI illustration')}</div>
        <div class="styled" hidden>${photo(low?'dress':'day',low?'Styling with a low-back satin dress':'Styling with denim and a tank top')}</div>
      </a>
      <label class="compare-handle" hidden>
        <input type="range" min="0" max="100" value="50" aria-label="Reveal ${p.name} under the styling illustration">
        <span aria-hidden="true">${icon('left')}${icon('arrow')}</span>
      </label>
      <button class="shop-fast" data-quick="${k}" aria-label="Quick shop ${p.name}">${icon('plus')} Quick shop</button>
    </div>
    <div class="row"><a href="${k}.html" data-detail><h3>${p.name}</h3></a><b>${usd(prices.single)}</b></div>
    <p>${low?'Low back · Slim straps · Thong':'High back · Open bust · Short leg'}</p>
    <div class="minis" role="group" aria-label="Preview shades for ${p.name}">
      ${Object.entries(shades).map(([name,value],i)=>`<button type="button" data-color="${name}" aria-label="${name}" aria-pressed="${i===0}" style="--swatch:${value}"><i></i></button>`).join('')}
      <span aria-live="polite">Black</span>${studioLaunch(k,true)}
    </div>
  </article>`;
}
const compare=`<section id="collection" class="wrap block">
  <div class="row"><div><p class="eyebrow">The collection</p><h2>Choose your <em>cut.</em></h2></div>
    <div class="switch" role="group" aria-label="Collection view">
      <button data-view="cut" aria-pressed="true">Bodysuits</button><button data-view="look" aria-pressed="false">Styled</button><button data-view="compare" aria-pressed="false">Compare</button>
    </div>
  </div>
  <div class="grid">${keys.map(card).join('')}</div>
  <p class="fine">AI illustrations for styling and shade preview. Actual colors and fit may vary.</p>
</section>`;

const shadeEdit=`<section class="split palette">
  <div class="visual">${photo('fabric','Black, Espresso and Cappuccino fabric folds')}<small class="credit">AI fabric illustration</small></div>
  <div class="copy">
    <p class="eyebrow">The shade edit</p>
    <h2>Make it <em>a pair.</em></h2>
    <p>One cut, two shades of your choice. Build your set for ${usd(prices.pair)} with free U.S. shipping.</p>
    <div class="pick-pair" role="group" aria-label="Choose a cut for your pair">
      <button data-pair="backless" aria-pressed="true">Backless</button>
      <button data-pair="highback" aria-pressed="false">High back</button>
    </div>
    <button class="btn" id="build-set">Choose my shades ${icon('arrow')}</button>
  </div>
</section>`;

const how=`<section class="wrap block size-intro">
  <div><p class="eyebrow">The fit guide</p><h2>Find your fit<br><em>by the inch.</em></h2>
  <p>Check all three measurements for your size. If your waist and hips fall into different sizes, try the larger one first.</p>
  ${findFit}</div>
  <div class="measuring">
    <div class="preview-sizes" role="group" aria-label="Preview measurements by size">
      ${orderSizes.map(s=>`<button data-preview="${s}" aria-pressed="${s==='2XL'}">${s}</button>`).join('')}
    </div>
    <div id="preview-ranges" aria-live="polite"></div>
    <div class="row"><small>Preliminary body measurements</small>
      <div class="units" role="group" aria-label="Measurement units">
        <button data-unit="in" aria-pressed="true" aria-label="in (inches)">in</button>
        <button data-unit="cm" aria-pressed="false" aria-label="cm (centimeters)">cm</button>
      </div>
    </div>
  </div>
</section>`;

const quick=drawer('quick','Quick shop',`<div class="buy">
  <div class="quick-summary"><div class="mini-photos"></div><div>
    <h3 id="quick-name"></h3><a class="under" id="quick-link" href="backless.html">View product details</a>
    <small class="fine">AI illustration · Final fit may vary</small>
  </div></div>
  ${configurator(true)}</div>`);
const guide=drawer('fit-guide','Find my size',quickChart);
export const home=hero+trust+studio()+compare+shadeEdit+how+quick+guide;
