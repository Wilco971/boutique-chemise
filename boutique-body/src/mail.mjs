// Static message templates only. Sending, merge fields and authenticated
// links belong to the commerce platform. The logo is attached inline by CID.
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {brand} from './catalog.mjs';
import {esc} from './layout.mjs';

export function makeMail(){
  const dir=new URL('../commercial/emails/',import.meta.url);
  mkdirSync(dir,{recursive:true});
  const messages=readFileSync(new URL('../offres-et-emails.md',dir),'utf8').split('**Subject** — ').slice(1);
  messages.forEach((section,i)=>{
    const [subject,preview,...blocks]=section.split('\n## ')[0].trim().split('\n\n');
    const paragraphs=blocks.filter(b=>!b.startsWith('![')).map(b=>{
      const line=esc(b).replaceAll('&lt;br&gt;','<br>').replace(/\*\*(.*?)\*\*/g,'<b>$1</b>')
        .replace(/\[([^\]]+)\]\((\{\{\w+\}\})\)/g,'<a href="$2" style="color:#713723;font-weight:bold">$1</a>');
      return `<p style="margin:0 0 20px">${line}</p>`;
    });
    const output=`<!doctype html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(subject)}</title></head>
<body style="margin:0;background:#f5eee7;color:#311f19;font:16px/1.6 Arial,sans-serif">
<div style="display:none;max-height:0;overflow:hidden">${esc(preview.replace('**Preview** — ',''))}</div>
<div style="background:#fffdf9;max-width:560px;margin:0 auto;padding:32px 24px">
<img src="cid:curvesonnet-logo" alt="${esc(brand)}" width="240" style="display:block;margin:0 auto 34px;max-width:100%;height:auto">
${paragraphs.join('\n')}
</div></body></html>
`;
    writeFileSync(new URL(['order','shipping','review','bag'][i]+'.html',dir),output);
  });
}
