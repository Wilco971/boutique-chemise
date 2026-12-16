import {makeMail} from './src/mail.mjs';
import {makeBrand} from './src/brand.mjs';
import {writeFileSync} from 'node:fs';
import {products,sizes,shades} from './src/catalog.mjs';
import {keys,page} from './src/layout.mjs';
import {home} from './src/home.mjs';
import {product} from './src/product.mjs';
import {pages} from './src/pages.mjs';

pages.index = {
  title:'Seamless bodysuits in XS–5XL',
  description:'Explore backless and high-back shapewear in three shades. See your measurements in inches or centimeters and build a two-piece set.',
  content:home
};
for(const key of keys) {
  pages[key]={title:products[key].name+' · XS–5XL', description:products[key].description, product:key,content:product(key)};
}
for (const [slug,info] of Object.entries(pages)) {
  const html=page({...info,slug}).replaceAll('&amp;amp;','&amp;').replace(/[ \t]+$/gm,'');
  writeFileSync(new URL('./public/'+slug+'.html',import.meta.url),html);
}
console.log('Built '+Object.keys(pages).length+' static pages.');

makeBrand();
makeMail();
// Empty inventory template. This is separate from any live stock ledger.
const variants=keys.flatMap(k=>Object.keys(shades).flatMap(shade=>Object.keys(sizes).map(size=>
  [k.toUpperCase()+'-'+shade.toUpperCase()+'-'+size,products[k].name,shade,size,''].join(',')
)));
writeFileSync(new URL('./commercial/variantes.csv',import.meta.url),
  ['sku,style,shade,size,verified_quantity',...variants].join('\n')+'\n');
