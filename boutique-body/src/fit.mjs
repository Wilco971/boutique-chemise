import {prices,usd,shop,sizes,shades} from './catalog.mjs';
import {link} from './layout.mjs';
import {icon} from './icons.mjs';
export const orderSizes=Object.keys(sizes).filter(s=>!sizes[s].guideOnly);
const dims=['bust','waist','hip'];
const units=`<div role="group" aria-label="Measurement units" class="units"><button type="button" data-unit="in" aria-pressed="true" aria-label="in (inches)">in</button><button type="button" data-unit="cm" aria-pressed="false" aria-label="cm (centimeters)">cm</button></div>`;
const useDress=Object.values(sizes).some(s=>s.dress);
const interval=(pair,cm=false)=>pair.map(x=>cm?Number((x*2.54).toFixed(1)):x).join('–');
const tableRows=Object.entries(sizes).map(([k,s])=>`<tr data-row="${k}"><th scope="row">${k}${s.guideOnly?'*':''}</th>${dims.map(d=>`<td data-in="${interval(s[d])}" data-cm="${interval(s[d],true)}">${interval(s[d])}</td>`).join('')}${useDress?`<td>${s.dress||'—'}</td>`:''}</tr>`).join('');
const finder=`<form id="finder"><h3>Find my size</h3><div class="inputs">
${['Waist','Hip'].map(d=>`<label>${d} (<span data-label>inches</span>)<input type="number" name="${d.toLowerCase()}" inputmode="decimal" min="1" step="any" required></label>`).join('')}
<button class="btn" type="submit">Check fit ${icon('arrow')}</button></div>
<p role="status" id="advice"></p><button type="button" class="under" id="apply" hidden></button></form>`;
const matrix=`<div class="table-wrap"><table><caption>Body measurements in <span data-label>inches</span></caption>
<thead><tr><th>Size</th><th>Bust</th><th>Waist</th><th>Hip</th>${useDress?'<th>US dress</th>':''}</tr></thead><tbody>${tableRows}</tbody></table></div>
<p class="fine">* L is for reference only. ${shop.provisional?'Preliminary size guide. Final fit testing is pending.':''} Between sizes? Size up.</p>`;
const guide=`<section class="block narrow" id="size-guide">
<div class="row"><h2>Size <em>guide</em></h2>${units}</div>
<p>Keep the tape level and relaxed. Measure around the fullest part of your bust and hips, and the narrowest part of your waist.</p>`;
export const chart=guide+matrix+finder+'</section>';
export const quickChart=guide+finder+matrix+'</section>';

const colorGroup=(second=false)=>`<div class="color-group" ${second?'id="other" hidden':''}>
 <p><b>${second?'Second shade':'Shade'}</b> &nbsp; <span class="swatch-name">${second?'Espresso':'Black'}</span></p>
 <div role="group" aria-label="${second?'Second shade':'Shade'}" class="swatches">
 ${Object.entries(shades).map(([name,value],i)=>`<button type="button" title="${name}" aria-label="${name}" aria-pressed="${i===(second?1:0)}" data-shade="${name}" style="--swatch:${value}"><i></i></button>`).join('')}
 </div></div>`;
export function configurator(quick=false) {
 const saving=2*prices.single-prices.pair;
 return `
 <fieldset><legend>Choose your offer</legend>
 <label class="offer"><input type="radio" name="pack" value="1" checked><b>1 bodysuit</b><strong>${usd(prices.single)}</strong></label>
 <label class="offer"><input type="radio" name="pack" value="2"><span><b>2 bodysuits</b> <span class="tag">${shop.popularPair?'Most Popular':'Our pick'}</span><small>Save ${usd(Math.round(saving/100)*100).replace('.00','')}* + free U.S. shipping</small></span><strong>${usd(prices.pair)}</strong></label>
 <small class="fine">* Exact savings of ${usd(saving)} compared with two singles.</small></fieldset>
 <div class="colors">${colorGroup()}${colorGroup(true)}</div>
 <div class="row"><b id="size-label">Select size</b>${quick?`<button type="button" class="under" data-open="fit-guide">${icon('ruler')} Size guide</button>`:link('#size-guide',icon('ruler')+' Size guide','under')}</div>
 <div class="sizes" role="group" aria-labelledby="size-label">${orderSizes.map(s=>`<button type="button" data-size="${s}" aria-pressed="false">${s}</button>`).join('')}</div>
 <div class="live"><div class="row"><b id="fit-title">Your measurements</b>${units}</div><div id="ranges" aria-live="polite">Select a size to see bust, waist and hip ranges.</div></div>
 <small class="fine">Between sizes? Size up. ${shop.provisional?'Measurements are preliminary.':''}</small>
 <p role="alert" id="error"></p>
 <button type="button" class="btn add">${icon('bag')} Add to bag <span id="amount">${usd(prices.single)}</span></button>
 <a class="protection" href="shipping.html#returns">${icon('guarantee')}<span><b>60-Day Fit Guarantee</b> — free size exchange or refund</span></a>
 <div class="protection">${icon('truck')} Ships from the USA</div>
`;
}
