import {readFileSync,writeFileSync} from 'node:fs';
import {brand} from './catalog.mjs';
import {esc} from './layout.mjs';

export function makeBrand(){
  const write=(path,data)=>writeFileSync(new URL('../'+path,import.meta.url),data+'\n');
  const dark='#311f19', light='#fffdf9';
  const loop=`<path d="M12 43C7 20 52 3 47 20S15 53 18 42 55 15 52 31C49 47 24 58 16 50" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/>`;
  const svg=(side,content)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${side}" height="${side}" viewBox="0 0 64 64" color="${light}"><title>${esc(brand)}</title><rect width="64" height="64" rx="${side===64?14:0}" fill="${dark}"/>${content}</svg>`;
  write('public/assets/mark.svg',svg(64,loop));
  write('branding/social.svg',svg(1080,loop));
  const font=readFileSync(new URL('../public/assets/baskervville-latin-400-normal.woff2',import.meta.url)).toString('base64');
  for(const [name,ink,paper] of [['light',dark,light],['dark',light,dark]]){
    const width=210+brand.length*74;
    write(`branding/logo-${name}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="156" viewBox="0 0 ${width} 156" color="${ink}">
<title>${esc(brand)}</title><style>@font-face{font-family:Bask;src:url(data:font/woff2;base64,${font})}</style>
<rect width="100%" height="100%" fill="${paper}"/><g transform="translate(24 20) scale(1.8)">${loop}</g>
<text x="160" y="106" font-family="Bask,Georgia,serif" font-size="80" letter-spacing="7" fill="${ink}">${esc(brand.toUpperCase())}</text></svg>`);
  }
}
