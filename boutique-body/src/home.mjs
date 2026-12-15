import {products,prices,usd,shades} from './catalog.mjs';
import {keys,link,photo,cta} from './layout.mjs';
import {icon} from './icons.mjs';
export const saveButton=k=>`<button type="button" class="tool save" aria-label="Save ${products[k].name}" data-save="${k}" aria-pressed="false">${icon('heart')}</button>`;
export const card=k=>`<article class="card">
  ${saveButton(k)}<a href="${k}.html"><div class="card-img">${photo(k,products[k].cut+' silhouette in black, AI illustration')}<span>AI illustration</span></div>
  <div class="row"><h3>${products[k].name}</h3>${icon('arrow')}</div></a>
  <div class="row"><div>${usd(prices.single)} <del>${usd(prices.compare)}</del></div><div class="minis">${Object.entries(shades).map(([name,value])=>`<a href="${k}.html?shade=${name}" aria-label="${products[k].name} in ${name}"><i style="--swatch:${value}"></i></a>`).join('')}</div></div>
</article>`;
export const trust=`<div class="trust">
${link('size-guide.html',icon('ruler')+'<span>Sizes XL–4XL</span>')}
${link('shipping.html',icon('truck')+`<span>Free U.S. shipping ${usd(prices.freeShipping)}+</span>`)}
${link('shipping.html#returns',icon('guarantee')+'<span>60-Day Fit Guarantee</span>')}
</div>`;
export const home = `<section class="hero">
  <picture><source media="(max-width:799px)" srcset="assets/mobile.webp" width="941" height="1672">${photo('campaign','AI campaign illustration of two women in espresso and black bodysuits',true,'100vw')}</picture>
  <div class="hero-copy"><p class="eyebrow">Seamless shapewear &nbsp; / &nbsp; XL–4XL</p>
  <h1>Made for<br><em>your curves.</em></h1>
  <p>Smooth support. Three shades. Two ways to wear it.</p>
  <div class="actions">${cta('#collection','Shop bodysuits','light')}${link('size-guide.html','Find my size','under')}</div></div>
  <small class="credit">AI campaign illustration</small>
</section>
${trust}
<section id="collection" class="wrap block"><p class="eyebrow">The collection</p><h2>Choose your <em>cut.</em></h2>
<div class="grid">${keys.map(card).join('')}</div></section>
<section class="split"><div class="visual">${photo('dress','AI styling illustration of a low-back satin evening dress')}<small class="credit">AI styling illustration</small></div>
<div class="copy"><p class="eyebrow">The backless edit</p><h2>Let the dress<br><em>do the talking.</em></h2><p>When the neckline dips, your first layer should follow. Slim straps, a low back and a thong cut leave room for satin to drape.</p>${cta('backless.html','Shop the backless')}</div></section>
<section class="wrap block center"><p class="eyebrow">The fit guide</p><h2>What’s <em>your size?</em></h2>
<p>Have a tape measure handy? Check your waist and hips in inches or centimeters.</p>${link('size-guide.html',icon('ruler')+' Find my size','under')}</section>`;
