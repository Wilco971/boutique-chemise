import {brand,prices,usd,shop,products,sizes,shades} from './catalog.mjs';
import {icon} from './icons.mjs';
export const esc = text => String(text).replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
export const link = (href,label,cls='') => `<a class="${cls}" href="${href}">${label}</a>`;
export const cta = (href,label,cls='') => link(href,label+icon('arrow'),'btn '+cls);
export const photo = (name,alt,eager=false,span='(min-width:800px) 48vw, 100vw')=>{
  const [width,height,small]=['campaign','evening','day'].includes(name)?[1774,887,976]:name==='fabric'?[1402,1122,771]:[1122,1402,617];
  return `<img src="assets/${name}.webp" srcset="assets/${name}-sm.webp ${small}w, assets/${name}.webp ${width}w" sizes="${span}" width="${width}" height="${height}" ${eager?'fetchpriority="high"':'loading="lazy"'} alt="${esc(alt)}">`;
};
export const keys=Object.keys(products);
const productLinks=keys.map(k=>[k+'.html',products[k].name]);
const columns = {
  Shop:[["index.html#collection","All bodysuits"],...productLinks,['size-guide.html','Size guide'],['backless.html?pack=2','Build a bundle'],['index.html#studio','Explore in 3D']],
  Help:[['contact.html','Contact us'],['shipping.html','Shipping'],['shipping.html#returns','Returns &amp; exchanges'],['backless.html#faq','FAQs']],
  About:[['story.html','Our story'],['creators.html','Creators &amp; affiliates']],
  Legal:[['privacy.html','Privacy Policy'],['terms.html','Terms of Service'],['shipping.html','Shipping &amp; Returns'],['cookies.html','Cookies']]
};
const links = items=>items.map(a=>link(...a)).join('');
const logo = variant=>link('index.html',`<img width="1210" height="190" src="assets/logo-${variant}.svg" alt="${esc(brand)}">`,'wordmark');
const control = (key,title,id,extra='')=>`<button class="tool ${key}" type="button" aria-label="${title}" data-open="${id}">${icon(key)}${extra}</button>`;
const header = `<a class="skip" href="#main">Skip to content</a>
<div class="announcement">Free U.S. shipping ${usd(prices.freeShipping)}+ · 60-day free size exchanges</div>
<header><div class="top">
<div class="mobile-tools">${control('menu','Open menu','navigation')}${control('search','Search the store','search-panel')}</div>
<nav aria-label="Main"><details id="shopmenu"><summary>Shop ${icon('down')}</summary><div>${links(columns.Shop)}</div></details>
${link('size-guide.html','Size guide')}${link('story.html','Our story')}</nav>
${logo('light')}
<div class="tools">${control('search','Search the store','search-panel')}${control('heart','Saved styles','saved')}${control('bag','Shopping bag','cart','<span id="count">0</span>')}</div>
</div></header>`;
export const drawer = (id,title,body)=>`<dialog class="drawer" id="${id}" aria-labelledby="${id}-title"><div class="row"><h2 id="${id}-title">${title}</h2><button class="tool" aria-label="Close" data-close>${icon('close')}</button></div>${body}</dialog>`;
const drawers = drawer('navigation','Menu',`<button class="under" data-open="search-panel">${icon('search')} Search the store</button><nav>${links([...columns.Shop,...columns.About,...columns.Help])}</nav>`)+
  drawer('saved','Saved styles','<div id="wishlist"></div>')+
  drawer('cart','Your bag','<div id="items"></div>')+
  drawer('search-panel','Search',`<label class="search-input">${icon('search')}<input type="search" autocomplete="off" id="query" aria-label="Search styles and help" placeholder="Search styles, shades or help"></label>
  <div id="results" aria-live="polite"></div>`);
const cards = `<svg width="42" height="26" viewBox="0 0 42 26" role="img" aria-label="Visa"><rect width="42" height="26" rx="4" fill="white"/><text x="5" y="18" font-family="Arial,sans-serif" font-weight="900" font-style="italic" font-size="13" fill="#192a80">VISA</text></svg>
<svg width="42" height="26" role="img" aria-label="Mastercard"><rect width="42" height="26" rx="4" fill="white"/><circle cx="16" cy="13" r="9" fill="#ed001b"/><circle cx="26" cy="13" r="9" fill="#f79e1b"/><path d="M21 5.51a9 9 0 0 0 0 14.98 9 9 0 0 0 0-14.98" fill="#ff5f00"/></svg>
<svg width="42" height="26" role="img" aria-label="American Express"><rect width="42" height="26" rx="4" fill="#1966AD"/><text x="3" y="17" font-family="Arial,sans-serif" font-size="12" font-weight="900" fill="white">AMEX</text></svg>`;
const footer = `<aside class="callout"><div><p class="eyebrow">Your first pair</p><h2>Two shades, <em>one fit.</em></h2><p>Choose two for ${usd(prices.pair)} with free U.S. shipping.</p></div>${cta('backless.html?pack=2','Build my bundle')}</aside>
<footer><div class="wrap"><div class="footgrid"><div class="intro">${logo('dark')}<p>Seamless shapewear for your curves, in sizes XS–5XL.</p>
<small>${icon('guarantee')} 60-Day Fit Guarantee</small><small>${icon('exchange')} Free size exchange or refund</small></div>
${Object.entries(columns).map(([title,items])=>`<div><h3>${title}</h3>${links(items)}</div>`).join('')}</div>
<div class="payment">Secure payment by Stripe <span>${cards}</span> <small>Planned at launch · Checkout is closed</small></div>
<div class="legal"><span>© ${new Date().getUTCFullYear()} ${esc(brand)}. All rights reserved.</span><span>${esc(shop.company)||'Private store preview · No orders accepted.'}</span></div></div></footer>`;
const data = {prices,sizes,shades,models:Object.fromEntries(keys.map(k=>[k,products[k].models])),products:Object.fromEntries(keys.map(k=>[k,products[k].name]))};
export function page({title,description,content,slug,product}) {
  const fullTitle=esc(title+' | '+brand);
  const img=shop.origin+'assets/'+(product||'campaign')+'.webp';
  const url=shop.origin+slug+'.html';
  const schema=product?{
    '@context':'https://schema.org','@type':'Product',name:products[product].name,description,image:img,
    brand:{'@type':'Brand',name:brand},color:Object.keys(shades),
    size:Object.keys(sizes),
    offers:[prices.single,prices.pair].map((p,i)=>({'@type':'Offer',name:i?'Two bodysuits':'One bodysuit',
      url:url+(i?'?pack=2':''),price:(p/100).toFixed(2),priceCurrency:'USD',availability:'https://schema.org/OutOfStock'}))
  }:null;
  return `<!doctype html>
<html lang="en-US"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${fullTitle}</title><meta name="description" content="${esc(description)}">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#fffaf5">
<meta property="og:title" content="${fullTitle}"><meta property="og:description" content="${esc(description)}">
<meta property="og:type" content="${product?'product':'website'}"><meta property="og:image" content="${img}"><meta property="og:url" content="${url}">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="preload" href="assets/baskervville-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="store.css">
${schema?`<script type="application/ld+json">${JSON.stringify(schema).replaceAll('<','\\u003c')}</script>`:''}
<script type="application/json" id="catalog">${JSON.stringify(data).replaceAll('<','\\u003c')}</script>
<script defer src="store.js"></script>
${['index','backless'].includes(slug)?'<script defer src="studio.js"></script>':''}
</head><body data-page="${slug}">
${header}
<main id="main">${content}</main>
${footer}
${drawers}
</body></html>\n`;
}
