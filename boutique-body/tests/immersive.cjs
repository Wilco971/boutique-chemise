// Check the campaign with and without motion and the real GPU fallback.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const base=process.env.STORE_URL || 'http://127.0.0.1:3000/';
const errors=[];
function checkPage(p){
  p.setDefaultTimeout(10000);
  p.on('pageerror',err=>errors.push(err.message));
  p.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
}
async function layouts(b){
  const p=await b.newPage({reducedMotion:'reduce'});
  checkPage(p);
  await p.goto(base);
  await p.evaluate(()=>document.fonts.ready);
  for(const [width,height] of [[320,568],[375,667],[390,844],[412,915],[540,720],[768,1024],[800,600],[820,1180],[900,600],[1024,1366],[1180,820],[1280,640],[1366,668],[1440,900],[1536,704],[1680,720],[1920,760],[1920,1080],[2560,1080],[2560,1440]]){
    await p.setViewportSize({width,height});
    const errors=await p.evaluate(()=>{
      const box=q=>document.querySelector(q).getBoundingClientRect();
      const names=['.top nav','.mobile-tools','.top .wordmark','.tools','.hero .billboard','.campaign .hero-copy .eyebrow','.hero h1','.campaign .actions','.campaign .view-3d','.scene-nav','.hero .credit'];
      const issues=[];
      for(let i=0;i<names.length;i++){
        const a=box(names[i]);
        if(!a.width)continue;
        if(a.x<-.5||a.right>innerWidth+.5)issues.push('clipped '+names[i]);
        for(let j=i+1;j<names.length;j++){
          const b=box(names[j]);
          if(b.width&&Math.min(a.right,b.right)-Math.max(a.left,b.left)>1&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>1)
            issues.push(names[i]+' overlaps '+names[j]);
        }
      }
      return issues;
    });
    assert.deepEqual(errors,[],width+'px '+errors.join(', '));
  }
  await p.close();
  console.log('20 campaign layouts passed');
}
async function interaction(b,mode){
  const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,reducedMotion:'reduce'});
  checkPage(p);
  if(mode==='still')await p.addInitScript(()=>{
    const get=HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext=function(t,...opts){return t.includes('webgl')?null:get.call(this,t,...opts)};
  });
  await p.goto(base);
  await p.tap('.campaign .view-3d');
  await p.waitForSelector('#studio[data-mode="'+mode+'"]');
  assert.equal(await p.isVisible('.viewport canvas'),mode==='webgl');
  for(const tone of ['Espresso','Black','Cappuccino']){
    await p.tap('[data-fabric="'+tone+'"]');
    assert.equal(await p.textContent('.tone-label'),tone);
    for(let i=0;i<4;i++){
      await p.tap('[data-angle="'+i+'"]');
      assert.equal(await p.getAttribute('[data-angle="'+i+'"]','aria-pressed'),'true');
      if(mode==='still'){
        const poster=p.locator('.poster');
        await poster.evaluate(img=>img.decode());
        assert((await poster.getAttribute('src')).endsWith(tone.toLowerCase()+'-'+i+'.webp'));
      }
    }
  }
  if(mode==='webgl'){
    const c=p.locator('.viewport canvas');
    await c.focus();
    await p.keyboard.press('Home');
    assert.equal(await c.getAttribute('aria-valuenow'),'0');
    const before=await c.screenshot();
    const box=await c.boundingBox();
    const x=box.x+box.width*.3,y=box.y+box.height*.5;
    await p.mouse.move(x,y);
    await p.mouse.down();
    await p.mouse.move(x+box.width*.47,y,{steps:5});
    await p.mouse.up();
    assert.equal(await c.getAttribute('aria-valuenow'),'2');
    assert(!before.equals(await c.screenshot()),'The rendered image must change after a drag.');
    await p.keyboard.press('ArrowRight');
    assert.equal(await c.getAttribute('aria-valuenow'),'3');
  }
  await p.tap('#studio-shop');
  await p.waitForURL(/backless.html\?shade=Cappuccino/);
  assert.equal(await p.textContent('.swatch-name'),'Cappuccino');
  await p.tap('.stage .view-3d');
  await p.tap('[data-fabric="Espresso"]');
  await p.tap('#studio-shop');
  assert.equal(await p.textContent('.swatch-name'),'Espresso');
  await p.tap('[data-size="5XL"]');
  await p.tap('.add');
  assert.match(await p.textContent('#items'),/Espresso · 5XL/);
  await p.goto(base);
  await p.tap('[data-view="compare"]');
  const range=p.locator('.compare-handle input').first();
  assert(await range.isVisible());
  for(const name of ['backless','highback']){
    const card=p.locator('[data-card="'+name+'"]');
    const cut=card.locator('.portrait img'),styled=card.locator('.styled img');
    assert(await cut.isVisible() && await styled.isVisible());
    assert.notEqual(await cut.getAttribute('src'),await styled.getAttribute('src'));
    await styled.evaluate(el=>el.decode());
    const split=await card.locator('.styled').boundingBox();
    const area=await card.locator('.card-img').boundingBox();
    assert(Math.abs(split.width/area.width-.5)<.01,'both images must share the frame');
  }
  await range.focus();
  await p.keyboard.press('End');
  assert.equal(await range.inputValue(),'100');
  assert.equal(await p.locator('.card').first().evaluate(e=>e.style.getPropertyValue('--divide')),'100%');
  await p.tap('[data-view="cut"]');
  assert(!await range.isVisible());
  console.log(mode+' · four views, three shades, comparison and checkout preview passed');
  await p.close();
}
(async()=>{
  const b=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try{await layouts(b);await interaction(b,'webgl');await interaction(b,'still');assert.deepEqual(errors,[]);}
  finally{await b.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
