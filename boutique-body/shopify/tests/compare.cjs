// Compare screenshots before lossless or display compression. No Shopify credentials.
const {chromium}=require('playwright');
const {PNG}=require('pngjs');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const {execFileSync}=require('node:child_process');
const {start,styles,links}=require('./fixture.cjs');
const out=path.resolve(process.env.CS_COMPARE||'controle');
fs.mkdirSync(out,{recursive:true});
const errors=[];
async function shot(p,url){
  await p.goto(url);
  await p.evaluate(async()=>{
    await document.fonts.ready;
    await Promise.all([...document.images].filter(el=>el.offsetWidth).map(el=>{
      el.loading='eager';
      return el.decode();
    }));
    document.querySelector('#studio')?.scrollIntoView();
  });
  if(await p.locator('#studio').count()){
    await p.waitForSelector('#studio[data-mode="webgl"]',{timeout:14000});
    if(!url.includes('/static/'))assert.equal(await p.getAttribute('#studio canvas','data-renderer'),'three');
  }
  await p.evaluate(()=>{window.scrollTo(0,0);});
  await p.mouse.move(0,0);
  assert(await p.evaluate(()=>document.body.scrollWidth<=innerWidth),'Horizontal overflow '+url);
  return PNG.sync.read(await p.screenshot({fullPage:true,animations:'disabled'}));
}
function compare(a,b,name){
  assert.equal(a.width,b.width);
  const height=Math.max(a.height,b.height),width=a.width;
  const target=new PNG({width:width*2+8,height});
  target.data.fill(255);
  PNG.bitblt(a,target,0,0,width,a.height,0,0);
  PNG.bitblt(b,target,0,0,width,b.height,width+8,0);
  let pixels=0,maximum=0;
  for(let y=0;y<height;y++)for(let x=0;x<width;x++){
    const i=4*(y*width+x);
    const diff=i>=Math.min(a.data.length,b.data.length)?255:Math.max(...[0,1,2].map(n=>Math.abs(a.data[i+n]-b.data[i+n])));
    if(diff){pixels++;maximum=Math.max(maximum,diff);}
  }
  const file=name+'-'+width+'.webp';
  execFileSync('convert',['png:-','-quality','90','webp:'+path.join(out,file)],{input:PNG.sync.write(target),maxBuffer:32*1024*1024});
  console.log(name,width,a.height,b.height,pixels,maximum);
  return {name,width,staticHeight:a.height,liquidHeight:b.height,changedPixels:pixels,maxDifference:maximum,file};
}
(async()=>{
  const {server,base}=await start();
  const b=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
  try{
    const shots=[];
    for(const [width,height] of [[390,844],[1440,900]]){
      const p=await b.newPage({viewport:{width,height},isMobile:width<600,hasTouch:width<600,reducedMotion:'reduce'});
      p.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
      p.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
      p.on('console',e=>{if(e.type()==='error')console.error(e.text().slice(0,500));});
      for(const name of styles){
        const a=await shot(p,base+'/static/'+name+'.html');
        const c=await shot(p,base+links[name]);
        shots.push(compare(a,c,name));
      }
      await p.close();
    }
    fs.writeFileSync(path.join(out,'comparison.json'),JSON.stringify({platform:'Local LiquidJS fixture, not hosted Shopify',browser:b.version(),shots},null,2)+'\n');
    assert.deepEqual(errors,[]);
  }finally{await b.close();server.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
