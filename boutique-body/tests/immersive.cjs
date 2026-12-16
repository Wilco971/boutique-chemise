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
  assert.equal(await p.isVisible('.spin-toggle'),mode==='webgl');
  const studio=p.locator('#studio');
  const preview=p.locator('.viewport');
  const backs=[];
  for(const model of ['backless','highback']){
    await p.tap('[data-model-choice="'+model+'"]');
    assert.equal(await studio.getAttribute('data-model'),model);
    assert.equal(await p.getAttribute('[data-model-choice="'+model+'"]','aria-pressed'),'true');
    assert.equal(await p.textContent('[data-angle="3"]'),model==='backless'?'Thong':'Shorts');
    if(model==='highback'){
      assert.equal(await p.textContent('.tone-label'),'Cappuccino');
      assert.equal(await p.getAttribute('[data-angle="3"]','aria-pressed'),'true');
    }
    for(const tone of ['Espresso','Black','Cappuccino']){
      await p.tap('[data-fabric="'+tone+'"]');
      assert.equal(await p.textContent('.tone-label'),tone);
      for(let i=0;i<4;i++){
        await p.tap('[data-angle="'+i+'"]');
        assert.equal(await p.getAttribute('[data-angle="'+i+'"]','aria-pressed'),'true');
        if(mode==='still'){
          const poster=p.locator('.poster');
          await poster.evaluate(img=>img.decode());
          const prefix=model==='backless'?'form-':'form-highback-';
          assert.equal(await poster.getAttribute('src'),'assets/'+prefix+tone.toLowerCase()+'-'+i+'.webp');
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
    await p.tap('[data-angle="3"]');
    backs.push(await preview.screenshot());
    if(mode==='webgl'){
      // Stop on the next front view, even on a slow software GL device where
      // sending another click over the test protocol may take an entire turn.
      await p.evaluate(()=>{
        const front=document.querySelector('[data-angle="0"]');
        const watch=new MutationObserver(()=>{
          if(front.getAttribute('aria-pressed')!=='true')return;
          watch.disconnect();
          document.querySelector('.spin-toggle').click();
        });
        watch.observe(front,{attributes:true,attributeFilter:['aria-pressed']});
      });
      await p.tap('.spin-toggle');
      await p.waitForSelector('[data-angle="0"][aria-pressed=true]',{timeout:15000});
      assert.equal(await p.getAttribute('.spin-toggle','data-running'),null);
      await p.tap('[data-angle="3"]');
    }
  }
  assert(!backs[0].equals(backs[1]),'Shorts and thong must be separate shapes');
  await p.tap('[data-model-choice="backless"]');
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
  await p.tap('[data-preview="2XL"]');
  await p.tap('[data-card="highback"] [data-color="Espresso"]');
  await p.tap('[data-card="highback"] .view-3d');
  assert.equal(await studio.getAttribute('data-model'),'highback');
  assert.equal(await p.textContent('.tone-label'),'Espresso');
  await p.tap('#studio-shop');
  await p.waitForURL(/highback.html\?shade=Espresso&size=2XL/);
  assert.equal(await p.getAttribute('[data-size="2XL"]','aria-pressed'),'true');
  await p.tap('.stage .view-3d');
  await p.waitForSelector('#studio[data-model="highback"][data-mode="'+mode+'"]');
  assert.equal(await p.textContent('.tone-label'),'Espresso');
  await p.tap('[data-fabric="Cappuccino"]');
  assert.equal(await p.getAttribute('#studio-shop','href'),'#buy');
  await p.tap('#studio-shop');
  assert.equal(await p.textContent('.swatch-name'),'Cappuccino');
  await p.tap('.add');
  assert.match(await p.textContent('#items'),/Cappuccino · 2XL/);
  await p.goto(base+'highback.html?pack=2&shade=Black&second=Cappuccino&size=M#studio');
  await p.waitForSelector('#studio[data-model="highback"][data-mode="'+mode+'"]');
  await p.tap('[data-model-choice="backless"]');
  await p.tap('[data-fabric="Espresso"]');
  assert.equal(await p.textContent('.swatch-name'),'Black','Previewing another style leaves the current product intact');
  await p.tap('#studio-shop');
  await p.waitForURL(/backless.html\?shade=Espresso&size=M&pack=2&second=Cappuccino/);
  assert.deepEqual(await p.locator('.swatch-name').allTextContents(),['Espresso','Cappuccino']);
  console.log(mode+' · two shapes, four views, three shades, comparison, product links and bag passed');
  await p.close();
}
async function tablet(b){
  const p=await b.newPage({viewport:{width:1180,height:820},hasTouch:true,isMobile:true});
  checkPage(p);
  await p.goto(base+'highback.html?shade=Espresso#studio');
  await p.waitForSelector('#studio[data-model="highback"][data-mode="webgl"]');
  await p.evaluate(()=>{
    const angles=document.querySelector('.angles');
    const chosen=()=>angles.querySelector('[aria-pressed=true]').dataset.angle;
    const visited=new Set([chosen()]);
    window.rotationCheck=()=>[...visited];
    new MutationObserver(()=>{
      const i=chosen();
      if(visited.has(i))return;
      visited.add(i);
      if(i==='1')document.querySelector('[data-model-choice=backless]').click();
    }).observe(angles,{attributes:true,subtree:true,attributeFilter:['aria-pressed']});
  });
  await p.tap('.spin-toggle');
  await p.waitForSelector('#studio[data-model="backless"] .spin-toggle:not([data-running])',{timeout:20000});
  assert.deepEqual(await p.evaluate(()=>rotationCheck()),['0','1','2','3']);
  assert.equal(await p.getAttribute('[data-angle="0"]','aria-pressed'),'true');
  assert.equal(await p.textContent('.tone-label'),'Espresso');
  assert.equal(await p.getAttribute('#studio-shop','href'),'backless.html?shade=Espresso');
  console.log('Tablet 1180 × 820 · direct link, full spin and live switch passed');
  await p.close();
}
(async()=>{
  const b=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try{await layouts(b);await interaction(b,'webgl');await interaction(b,'still');await tablet(b);assert.deepEqual(errors,[]);}
  finally{await b.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
