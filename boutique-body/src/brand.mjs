import {titleArt} from './lettering.mjs';
import {writeFileSync} from 'node:fs';
import {brand} from './catalog.mjs';
import {esc} from './layout.mjs';

export function makeBrand(){
  const write=(path,data)=>writeFileSync(new URL('../'+path,import.meta.url),data+'\n');
  const dark='#311f19', light='#fffdf9';
  // The two interlocking strokes are drawn in a 64 by 64 square.
  const loop=`<g fill="currentColor">
  <path d="M47.7 16.3C49.7 6.6 31.7 6.4 20.7 18.3 7 33.2 12.8 49.5 25.9 49.2 36.3 49 46.5 42.6 52.3 34.8L53.8 36C47 46.4 35.6 52.3 24.7 52.3 7.1 52.3 2 32.2 17.4 16.6 29.6 4.2 51.1 4.1 51.1 15.9L47.7 16.3Z"/>
  <path d="M54.7 19.5C54.5 25.9 44.6 31.6 41.1 30.2L41.5 28.7C51.1 26.1 56.9 15.5 46.7 15.7 40 15.8 33.6 19.9 34.3 25.8 35.1 32.9 50.2 36.3 49.1 45.7 48.5 52.7 40.2 58.2 30.9 57.8 12.2 57.1 21.3 37.2 32 37.3L32 39C22.7 40.8 18.6 55.8 31.2 55.7 37.8 55.6 44.7 51.5 44.2 45.9 43.6 39.5 29.9 35.7 29.6 26.6 29.2 15.6 54.9 7.1 54.7 19.5Z"/>
  </g>`;
  const svg=(side,content)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${side}" height="${side}" viewBox="0 0 64 64" color="${light}"><title>${esc(brand)}</title><rect width="64" height="64" rx="${side===64?14:0}" fill="${dark}"/>${content}</svg>`;
  write('public/assets/mark.svg',svg(64,loop));
  write('branding/social.svg',svg(1080,`<g transform="translate(9 4) scale(.71)">${loop}</g>
  <g transform="translate(8 47) scale(.047)" fill="currentColor">${titleArt}</g>`));
  const title=`<title>${esc(brand)}</title>`;
  write('public/assets/lettering.svg',`<svg xmlns="http://www.w3.org/2000/svg" width="1014" height="110" viewBox="0 -3 1014 110" fill="${light}">${title}${titleArt}</svg>`);
  for(const [name,ink,paper] of [['light',dark,light],['dark',light,dark]]){
    const paths=`<g color="${ink}" fill="${ink}"><g transform="translate(-19 -8) scale(3.2)">${loop}</g>
    <g transform="translate(190 45)">${titleArt}</g></g>`;
    const start=`<svg xmlns="http://www.w3.org/2000/svg" width="1210" height="190" viewBox="0 0 1210 190">${title}`;
    write(`public/assets/logo-${name}.svg`,start+paths+'</svg>');
    write(`branding/logo-${name}.svg`,start+`<rect width="100%" height="100%" fill="${paper}"/>`+paths+'</svg>');
  }
}
