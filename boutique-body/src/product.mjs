import {products,prices,usd,shop,sizes,shades} from './catalog.mjs';
import {keys,link,photo,esc,cta} from './layout.mjs';
import {saveButton} from './home.mjs';
import {icon} from './icons.mjs';
const orderSizes=Object.keys(sizes).filter(s=>!sizes[s].guideOnly);
const dims=['bust','waist','hip'];
const units=`<div role="group" aria-label="Measurement units" class="units"><button type="button" data-unit="in" aria-pressed="true" aria-label="in (inches)">in</button><button type="button" data-unit="cm" aria-pressed="false" aria-label="cm (centimeters)">cm</button></div>`;
const useDress=Object.values(sizes).some(s=>s.dress);
const interval=(pair,cm=false)=>pair.map(x=>cm?Number((x*2.54).toFixed(1)):x).join('–');
const tableRows=Object.entries(sizes).map(([k,s])=>`<tr data-row="${k}"><th scope="row">${k}${s.guideOnly?'*':''}</th>${dims.map(d=>`<td data-in="${interval(s[d])}" data-cm="${interval(s[d],true)}">${interval(s[d])}</td>`).join('')}${useDress?`<td>${s.dress||'—'}</td>`:''}</tr>`).join('');
export const chart=`<section class="block narrow" id="size-guide">
<div class="row"><h2>Size <em>guide</em></h2>${units}</div>
<p>Keep the tape level and relaxed. Measure around the fullest part of your bust and hips, and the narrowest part of your waist.</p>
<div class="table-wrap"><table><caption>Body measurements in <span data-label>inches</span></caption>
<thead><tr><th>Size</th><th>Bust</th><th>Waist</th><th>Hip</th>${useDress?'<th>US dress</th>':''}</tr></thead><tbody>${tableRows}</tbody></table></div>
<p class="fine">* L is for reference only. ${shop.provisional?'Preliminary size guide. Final fit testing is pending.':''} Between sizes? Size up.</p>
<form id="finder"><h3>Find my size</h3><div class="inputs">
${['Waist','Hip'].map(d=>`<label>${d} (<span data-label>inches</span>)<input type="number" name="${d.toLowerCase()}" inputmode="decimal" min="1" step="any" required></label>`).join('')}
<button class="btn" type="submit">Check fit ${icon('arrow')}</button></div>
<p role="status" id="advice"></p><button type="button" class="under" id="apply" hidden></button></form></section>`;
const faqs=[
 ['Which size should I choose?',`Check your waist and hips in the ${link('#size-guide','size guide')}, then compare your bust. If you’re between sizes, go up. Sizing down can make the straps dig in.`],
 ['Can I open the bodysuit for bathroom breaks?','We’re checking the closure on each style. If you need a specific fastening, wait for the confirmed detail photos before choosing.'],
 ['How should I wash it?','Follow the care label on your garment. For a gentle wash, use cool water and mild detergent, then lay flat to dry away from heat.'],
 ['How long does U.S. shipping take?',`Orders will ship from the U.S. Delivery estimates will be available before orders open. Standard U.S. shipping is free from ${usd(prices.freeShipping)}. ${link('shipping.html','Shipping details')}`],
 ['Can I exchange my size?','Yes. Request a free size exchange within 60 days of delivery. Try your bodysuit on over underwear and keep the tags and hygiene seal intact.'],
 ['Can I get a refund instead?',`Yes. Request a refund within 60 days of delivery for an eligible return. Read the ${link('shipping.html#returns','full return policy')} for the steps and conditions.`]
];
const faq=`<section id="faq" class="block narrow"><h2>Fit &amp; <em>care</em></h2>${faqs.map(([q,a])=>`<details><summary>${q}${icon('down')}</summary><p>${a}</p></details>`).join('')}</section>`;
const benefits=[['waist','Tummy control'],['lift','Gentle lift'],['smooth','Invisible edges'],['feather','All-day comfort'],['air','Breathable feel'],['edges','No-roll fit']];
const aims=`<section class="benefits block"><p class="eyebrow">Design goals · wear testing pending</p>
<div class="wrap">${benefits.map(([i,t])=>`<div>${icon(i)}${t}</div>`).join('')}</div></section>`;

const caption=m=>`Model wears size ${esc(m.size)} · ${esc(m.height)} · Bust / waist / hip ${esc(m.measurements)} in`;
const modelPhoto=m=>`<img src="assets/${esc(m.file)}" width="1000" height="1250" alt="${esc(m.alt)}" loading="lazy">`;
function gallery(k,p) {
 const low=k==='backless';
 const model=p.models.Black;
 const images=[
  [p.cut,model?caption(model):'AI illustration · Final fit may vary',model?modelPhoto(model).replace('loading="lazy"','fetchpriority="high"'):photo(k,p.name+' in Black',true),'main-shot'],
  ...(p.comparison?[['Before & after','Same outfit, with and without the bodysuit',`<img loading="lazy" src="assets/${p.comparison}" alt="With and without the bodysuit" width="1000" height="1250">`,'']]:[]),
  [low?'Under a dress':'Product photo',low?'AI styling idea · Low-back satin':'Style reference · Shown with a bra',low?photo('dress','Low-back satin styling idea'):'<img loading="lazy" width="800" height="800" src="assets/highback-reference.webp" alt="Open bust and short leg in two shades">',low?'':'reference'],
  ['01 · Fabric','01 / Seamless knit · AI detail illustration',photo(k,'Detail of the seamless fabric'),'detail fabric '+k],
  [low?'02 · Low back':'02 · Open bust',low?'02 / Slim straps and low back · AI illustration':'02 / Wear your own bra · AI illustration',photo(k,p.cut+' construction'),'detail cut '+k],
  p.closure?['03 · Closure','03 / Closure',modelPhoto(p.closure),'']:['03 · Closure','03 / Closure · Sample photo pending',`<div class="pending">${icon('ruler')}<h3>Closure detail</h3><p>We’ll show the fastening here after sample review.</p></div>`,'']
 ];
 return `<section class="gallery" aria-label="Product images">
 <div class="stage">${images.map(([,label,img,cls],i)=>`<figure class="frame ${cls}" ${i?'hidden':''}>${img}<figcaption>${label}</figcaption></figure>`).join('')}
 ${saveButton(k)}<div class="arrows"><button type="button" data-step="-1" class="tool" aria-label="Previous image">${icon('left')}</button><button type="button" data-step="1" class="tool" aria-label="Next image">${icon('arrow')}</button></div></div>
 <div class="thumbs">${images.map(([t],i)=>`<button type="button" data-slide="${i}" aria-pressed="${i===0}">${t}</button>`).join('')}</div></section>`;
}
const colorGroup=(second=false)=>`<div class="color-group" ${second?'id="other" hidden':''}>
 <p><b>${second?'Second shade':'Shade'}</b> &nbsp; <span class="swatch-name">${second?'Espresso':'Black'}</span></p>
 <div role="group" aria-label="${second?'Second shade':'Shade'}" class="swatches">
 ${Object.entries(shades).map(([name,value],i)=>`<button type="button" title="${name}" aria-label="${name}" aria-pressed="${i===(second?1:0)}" data-shade="${name}" style="--swatch:${value}"><i></i></button>`).join('')}
 </div></div>`;
function buying(k,p) {
 const count=p.reviews.length;
 const avg=count?p.reviews.reduce((sum,r)=>sum+r.stars,0)/count:0;
 const saving=2*prices.single-prices.pair;
 return `<section class="buy" id="buy">
 <h1>${p.name}</h1>
 <a class="rating" href="#reviews"><span aria-hidden="true">${'★'.repeat(Math.round(avg))}${'☆'.repeat(5-Math.round(avg))}</span>${count?avg.toFixed(1)+' / 5 · ':''}${count} ${count===1?'review':'reviews'}</a>
 <div class="price">${usd(prices.single)} <del>${usd(prices.compare)}</del> <span>Save ${usd(prices.compare-prices.single).replace('.00','')}</span></div>
 <p class="desc">${p.description}</p>
 <fieldset><legend>Choose your offer</legend>
 <label class="offer"><input type="radio" name="pack" value="1" checked><b>1 bodysuit</b><strong>${usd(prices.single)}</strong></label>
 <label class="offer"><input type="radio" name="pack" value="2"><span><b>2 bodysuits</b> <span class="tag">${shop.popularPair?'Most Popular':'Our pick'}</span><small>Save ${usd(Math.round(saving/100)*100).replace('.00','')}* + free U.S. shipping</small></span><strong>${usd(prices.pair)}</strong></label>
 <small class="fine">* Exact savings of ${usd(saving)} compared with two singles.</small></fieldset>
 <div class="colors">${colorGroup()}${colorGroup(true)}</div>
 <div class="row"><b id="size-label">Select size</b>${link('#size-guide',icon('ruler')+' Size guide','under')}</div>
 <div class="sizes" role="group" aria-labelledby="size-label">${orderSizes.map(s=>`<button type="button" data-size="${s}" aria-pressed="false">${s}</button>`).join('')}</div>
 <div class="live"><div class="row"><b id="fit-title">Your measurements</b>${units}</div><div id="ranges" aria-live="polite">Select a size to see bust, waist and hip ranges.</div></div>
 <small class="fine">Between sizes? Size up. ${shop.provisional?'Measurements are preliminary.':''}</small>
 <p role="alert" id="error"></p>
 <button type="button" class="btn add">${icon('bag')} Add to bag <span id="amount">${usd(prices.single)}</span></button>
 <a class="protection" href="shipping.html#returns">${icon('guarantee')}<span><b>60-Day Fit Guarantee</b> — free size exchange or refund</span></a>
 <div class="protection">${icon('truck')} Ships from the USA</div>
 <div class="meter"><div class="row"><strong>Compression</strong><small>${p.compression||'Fit test pending'}</small></div>
 <div class="levels">${['Light','Medium','Firm','Max'].map(level=>`<span class="${level===p.compression?'on':''}">${level}</span>`).join('')}</div></div>
 </section>`;
}
function reviews(p) {
 const body=p.reviews.map(r=>`<article data-review="${r.size}" data-fit="${r.fit}"><b>${r.size} · ${r.stars}/5</b>
 <p>${esc(r.text)}</p>${r.photo?`<img src="assets/${r.photo}" loading="lazy" width="200" height="250" alt="Customer fit photo">`:''}${r.video?video(r.video):''}</article>`).join('');
 return `<section class="block narrow" id="reviews"><div class="row"><h2>Reviews <em>(${p.reviews.length})</em></h2>
 <select aria-label="Filter reviews by size" id="filter"><option value="">All sizes</option>${orderSizes.map(s=>`<option>${s}</option>`).join('')}</select></div>
 <p id="feedback" role="status">No reviews yet.</p>${body}</section>`;
}
const video=v=>`<video controls preload="none" width="360" height="540" poster="assets/${v.poster}" src="assets/${v.src}"><track kind="captions" src="assets/${v.captions}" srclang="en" label="English"></video>`;
export function product(k) {
 const p=products[k],other=keys.find(id=>id!==k);
 return `<div class="wrap"><nav class="crumb" aria-label="Breadcrumb">${link('index.html','Home')} / ${link('index.html#collection','Bodysuits')} / ${p.cut}</nav>
 <div class="product">${gallery(k,p)}${buying(k,p)}</div></div>
 ${aims}
 <section class="block wrap fit-videos"><div><p class="eyebrow">How it fits</p><h2>Real women,<br><em>real fits.</em></h2><p>${p.line}</p>${link('creators.html','Join our creator program '+icon('arrow'),'under')}</div>
 <div class="screen">${p.videos.length?p.videos.map(video).join(''):'<p>Creator try-ons and before &amp; after videos are coming after wear testing.</p>'}</div></section>
${p.fitPhotos.length?`<div class="wrap grid">${p.fitPhotos.map(m=>`<figure>${modelPhoto(m)}<figcaption>${caption(m)}</figcaption></figure>`).join('')}</div>`:''}
 ${chart}
 <div class="why"><h2>Why shop with us?</h2><div class="wrap"><p>XL–4XL with measurements by size</p><p>Black, Espresso &amp; Cappuccino</p><p>60 days to exchange or return</p></div></div>
 ${reviews(p)}${faq}
 <section class="wrap rotation block">${photo(other,products[other].name+' AI illustration')}
 <div><p class="eyebrow">Complete your rotation</p><h2>Try a different <em>cut.</em></h2>${cta(other+'.html','Shop '+products[other].name.replace('The ','the '))}<br>${link('?pack=2#buy','Or add a second shade to this style','under')}</div></section>`;
}
