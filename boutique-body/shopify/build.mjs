// Build the Shopify container from the verified storefront, never from a base theme.
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname} from 'node:path';
import assert from 'node:assert/strict';
import {scripts} from './src/scripts.mjs';
process.chdir(dirname(fileURLToPath(import.meta.url)));
const read=f=>fs.readFileSync(f,'utf8');
const write=(name,body)=>{
  const path='theme/'+name;
  fs.mkdirSync(dirname(path),{recursive:true});
  fs.writeFileSync(path,typeof body==='object'?JSON.stringify(body,null,2)+'\n':body.trimEnd()+'\n');
};
const html=slug=>read('../public/'+slug+'.html');
const skus=['backless','highback'];
const handles={'size-guide':'size-guide',story:'story',creators:'creators',contact:'contact',privacy:'privacy-policy',terms:'terms-of-service',shipping:'shipping-and-returns',cookies:'cookie-policy','legal-notice':'legal-notice'};
const legal=['privacy','terms','shipping','cookies','legal-notice'];
const links=['index',...skus,...Object.keys(handles)];
const bundleFiles=fs.readdirSync('../public/assets').filter(name=>/\.(webp|svg|woff2|txt)$/.test(name));
fs.mkdirSync('theme/assets',{recursive:true});
for(const f of bundleFiles)fs.copyFileSync('../public/assets/'+f,'theme/assets/'+f);
write('assets/store.css',read('../public/store.css').replaceAll('url(assets/','url(')+'\n'+read('src/extras.css'));
await scripts(read,write);
const config=[
  {name:'theme_info',theme_name:'CurveSonnet',theme_version:'1.0.0',theme_author:'CurveSonnet',
   theme_documentation_url:'https://github.com/Wilco971/boutique-chemise/tree/site-body-astra/boutique-body/shopify',
   theme_support_url:'https://github.com/Wilco971/boutique-chemise/issues'},
  {name:'CurveSonnet',settings:[
    ['prelaunch','Private preview and local bag',true,'Leave on until stock, policies, taxes and payments are verified. Enable Shopify password protection separately.'],
    ['pair_ready','Pair discount verified',false,'Activate only after verifying the $69.99 pair in Shopify checkout.'],
    ['show_offer','Show price breakdown and extra style',false,'Optional purchase section on the product page.'],
    ['pair_popular','Label the pair Most Popular',false,'Requires supporting sales data.'],
    ['tints','Adjust background to shade',false,'Optional additional page tones. The original storefront keeps the background fixed.'],
    ['use_three','Three.js 3D studio',true,'Uses the original garment geometry. WebGL 1 and static views remain available.']
  ].map(([id,label,def,info])=>({type:'checkbox',id,label,default:def,info}))}
];
write('config/settings_schema.json',config);
write('config/settings_data.json',{current:Object.fromEntries(config[1].settings.map(x=>[x.id,x.default])),presets:{}});
write('locales/en.default.json',{general:{title:'CurveSonnet',closed:'Private preview'}});
const filename=id=>'cs_'+id.replaceAll('-','_');
const asset=name=>`{{ '${name}' | asset_url }}`;
const routes=links.map(id=>{
  if(id==='index')return '{% assign cs_index = routes.root_url %}';
  const record=skus.includes(id)?`all_products['${id}']`:`pages['${handles[id]}']`;
  return `{% capture ${filename(id)} %}{% if ${record}.url != blank %}{{ ${record}.url }}{% else %}{{ routes.root_url }}?view=${id}{% endif %}{% endcapture %}`;
}).join('\n');
const needed=body=>routes.split('\n').filter((_,i)=>body.includes('{{ '+filename(links[i])+' }}')).join('\n');
const path=(id,query='')=>{
  assert(links.includes(id),id);
  const v=filename(id);
  return `{{ ${v} }}`+(query?`{% if ${v} contains '?' %}&amp;{% else %}?{% endif %}${query}`:'');
};
function convert(s){
  return s.replace(/assets\/([\w.-]+\.(?:svg|webp|woff2))/g,(_,name)=>asset(name))
    .replace(/href="([\w-]+)\.html(?:\?([^"#]+))?/g,(_,id,q)=>'href="'+path(id,q))
    .replaceAll('href="?pack=2#buy"','href="'+path('backless','pack=2')+'#buy"');
}
const data=html('index').match(/<script type="application\/json" id="catalog">.*?<\/script>/)[0];
const head=html('index').split('<body data-page="index">')[1].split('<main id="main">')[0];
let foot=html('index').split('</main>')[1].split('</body>')[0];
foot=foot.replace('<a class="" href="cookies.html">Cookies</a>','<a class="" href="cookies.html">Cookies</a>{% if pages["legal-notice"] != blank %}<a href="legal-notice.html">Legal notice</a>{% endif %}')
 .replace(/<div class="payment">.*?<\/div>/,m=>`{% if settings.prelaunch %}${m}{% else %}<div class="payment">Secure payment <span>{% for method in shop.enabled_payment_types %}{{ method | payment_type_svg_tag }}{% endfor %}</span></div>{% endif %}`)
 .replace('Private store preview · No orders accepted.','{% if settings.prelaunch %}Private store preview · No orders accepted.{% endif %}')
 .replace(/© \d{4}/,"© {{ 'now' | date: '%Y' }}");
const cfg=`<script type="application/json" id="cs-config">
{"assets":{${[...bundleFiles.filter(f=>f.endsWith('.webp')),'cs-shapes.js','cs-three.js'].map(f=>`"${f}":{{ '${f}' | asset_url | json }}`).join(',\n')}},
"links":{${links.map(id=>`"${id}":{{ ${filename(id)} | json }}`).join(',\n')}},
"live":{% if settings.prelaunch == false %}true{% else %}false{% endif %},
"currency":{{ cart.currency.iso_code | json }},"cart":{{ routes.cart_url | json }},"add":{{ routes.cart_add_url | append: '.js' | json }},
"pair":{{ settings.pair_ready | json }},"three":{{ settings.use_three | json }},"tints":{{ settings.tints | json }},
"variants":{${skus.map(k=>`"${k}":[{% for v in all_products['${k}'].variants %}{"id":{{ v.id | json }},"size":{{ v.option2 | escape | json }},"color":{{ v.option1 | escape | json }},"available":{{ v.available | json }},"price":{{ v.price | json }}}{% unless forloop.last %},{% endunless %}{% endfor %}]`).join(',')}}}
</script>
<script>window.Curve=JSON.parse(document.getElementById('cs-config').textContent);</script>`;
const identify=`{% assign cs_slug = template.name %}
{% if template.name == 'index' and template.suffix != blank %}{% assign cs_slug = template.suffix %}
{% elsif template.name == 'product' %}{% assign cs_slug = product.handle %}
{% elsif template.name == 'page' %}{% assign cs_slug = page.handle %}{% endif %}`;
write('layout/theme.liquid',`<!doctype html>
<html lang="en-US"><head>
${identify}
${routes}
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ page_title | escape }} · CurveSonnet</title><meta name="description" content="{{ page_description | escape }}">
<link rel="canonical" href="{{ canonical_url }}"><meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#fffaf5">
<meta property="og:title" content="{{ page_title | escape }}"><meta property="og:url" content="{{ canonical_url }}">
<meta property="og:description" content="{{ page_description | escape }}">
<meta property="og:type" content="{% if product %}product{% else %}website{% endif %}">
<meta property="og:image" content="{% if cs_slug == 'backless' %}${asset('backless.webp')}{% elsif cs_slug == 'highback' %}${asset('highback.webp')}{% else %}${asset('campaign.webp')}{% endif %}">
<link rel="icon" href="${asset('mark.svg')}" type="image/svg+xml">
{{ 'baskervville-latin-400-normal.woff2' | asset_url | preload_tag: as: 'font', type: 'font/woff2', crossorigin: 'anonymous' }}
{{ 'store.css' | asset_url | stylesheet_tag }}
{{ content_for_header }}
${data}
${cfg}
<script src="${asset('store.js')}" defer></script>
{% if cs_slug == 'index' or cs_slug == 'highback' or cs_slug == 'backless' %}<script src="${asset('studio.js')}" defer></script>{% endif %}
</head><body data-page="{{ cs_slug | escape }}">${convert(head).replace('id="count">0','id="count">{% if settings.prelaunch %}0{% else %}{{ cart.item_count }}{% endif %}')}<main id="main">{{ content_for_layout }}</main>${convert(foot)}</body></html>`);
const template=(name,type)=>write('templates/'+name+'.json',{sections:{main:{type}},order:['main']});
const section=(name,title,content)=>{
  write('sections/'+name+'.liquid',content+'\n{% schema %}\n'+JSON.stringify({name:title,settings:[]})+'\n{% endschema %}');
};
function content(id){
  const text=html(id).split('<main id="main">')[1].split('</main>')[0];
  return convert(text.replaceAll('>Our pick</span>',`>{% if settings.pair_popular %}Most Popular{% else %}Our pick{% endif %}</span>`)
    .replace('href="?pack=2#buy"',`href="${id}.html?pack=2#buy"`)
    .replace(' <div class="colors">',skus.includes(id)?read('src/offer.liquid')+' <div class="colors">':' <div class="colors">')
    .replace('<p role="alert" id="error">',(skus.includes(id)?read('src/bump.liquid'):'')+'<p data-stock role="status"></p><p role="alert" id="error">')
    .replace('class="btn add"','class="btn add" disabled')
    .replace('<h1>The Backless Bodysuit</h1>',"<h1>{{ product.title | default: 'The Backless Bodysuit' | escape }}</h1>")
    .replace('<h1>The High-Back Bodysuit</h1>',"<h1>{{ product.title | default: 'The High-Back Bodysuit' | escape }}</h1>"));
}
for(const id of ['index',...skus,...Object.keys(handles)]){
  let body=id==='legal-notice'?'<article class="block narrow prose"><h1>Legal notice</h1><p>Legal information is pending review. Orders are closed.</p></article>':content(id);
  if(skus.includes(id)){
    body=`{% assign cs_handle = '${id}' %}\n`+body+
      `\n{% if settings.prelaunch %}<script type="application/ld+json">{"@context":"https://schema.org","@type":"Product","name":{{ product.title | default: '${id==='backless'?'The Backless Bodysuit':'The High-Back Bodysuit'}' | json }},"offers":{"@type":"Offer","price":"39.99","priceCurrency":"USD","availability":"https://schema.org/OutOfStock"}}</script>{% elsif product %}<script type="application/ld+json">{{ product | structured_data }}</script>{% endif %}`;
  }
  write('snippets/cs-'+id+'.liquid',needed(body)+'\n'+body);
  template(id==='index'?'index':'index.'+id,'cs-store');
}
write('snippets/cs-generic.liquid',`<article class="block narrow prose"><h1>{{ product.title | escape }}</h1>
{% if product.featured_image %}{{ product.featured_image | image_url: width: 900 | image_tag }}{% endif %}
{{ product.description }}<p>Out of stock</p></article>`);
section('cs-store','CurveSonnet',`${identify}
{% case cs_slug %}
${links.map(id=>`{% when '${id}' %}{% render 'cs-${id}' %}`).join('\n')}
{% else %}{% render 'cs-generic' %}
{% endcase %}`);
template('product','cs-store');
const normalPage=`<article class="block narrow prose"><h1>{{ page.title | escape }}</h1>{{ page.content }}</article>`;
section('cs-page','Page',`{% case page.handle %}
${Object.entries(handles).map(([id,handle])=>`{% when '${handle}' %}${legal.includes(id)?`{% if page.content != blank %}${normalPage}{% else %}{% render 'cs-${id}' %}{% endif %}`:`{% render 'cs-${id}' %}`}`).join('\n')}
{% else %}${normalPage}
{% endcase %}`);
template('page','cs-page');
section('cs-cart','Shopping bag',read('src/cart.liquid'));
template('cart','cs-cart');
write('layout/password.liquid',read('src/password.liquid'));
write('templates/password.liquid',`{% layout 'password' %}
{% form 'storefront_password' %}
  {{ form.errors | default_errors }}
  <label for="entry">Store password</label>
  <input id="entry" type="password" name="password" autocomplete="current-password" required>
  <button type="submit" class="btn">Enter</button>
{% endform %}`);
write('templates/404.liquid',`<div class="block narrow"><h1>Page not found.</h1><a class="btn" href="{{ routes.root_url }}">Return home</a></div>`);
for(const type of ['collection','search','list-collections']){
  const list=type==='search'?'search.results':type==='collection'?'collection.products':'collections';
  write('templates/'+type+'.liquid',`<div class="block wrap"><h1>${type==='search'?'Search':type==='collection'?'{{ collection.title | escape }}':'Collections'}</h1>
${type==='search'?'<form action="{{ routes.search_url }}"><input type="search" name="q" aria-label="Search" value="{{ search.terms | escape }}"><button class="btn">Search</button></form>':''}
  {% paginate ${list} by 24 %}<div class="grid">{% for entry in ${list} %}<a href="{{ entry.url }}">
  {% if entry.featured_image %}{{ entry.featured_image | image_url: width: 600 | image_tag }}{% endif %}<h2>{{ entry.title | escape }}</h2></a>
  {% else %}<a class="under" href="{{ routes.root_url }}#collection">See both styles</a>{% endfor %}</div>
  {{ paginate | default_pagination }}{% endpaginate %}</div>`);
}
console.log('CurveSonnet theme generated');
