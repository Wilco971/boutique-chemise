const {chromium}=require('playwright');
const {start,links,styles,render}=require('./fixture.cjs');
const assert=require('node:assert/strict');
const sizes=require('../catalogue/measurements-us.json');
(async()=>{
  const {server,base}=await start();
  const b=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
  const errors=[],calls=[];
  try {
    const p=await b.newPage({viewport:{width:390,height:844},reducedMotion:'reduce',isMobile:true,hasTouch:true});
    p.setDefaultTimeout(11500);
    p.on('pageerror',err=>{errors.push(err.message);console.error(err.message);});
    p.on('response',r=>{if(r.status()>=400)errors.push(r.url())});
    await p.route('**/cart/add.js',route=>{
      calls.push(route.request().postDataJSON());
      return route.fulfill({status:200,json:{items:[]}});
    });
    for(const slug of styles){
      const page=await render(slug,'draft');
      assert(!page.includes('.html?')&&!page.includes('.html"'));
      assert(page.includes('name="robots" content="noindex,nofollow"'));
      assert(page.includes('<h1>'),slug);
      assert(!/(?:MHW|MT)\d{6}|SY11|@gmail\.com|843[ .]?539[ .]?115/.test(page));
    }
    await p.goto(base+'/?view=backless');
    assert.match(await p.getAttribute('#studio-shop','href'),/#buy/);
    await p.tap('.stage .view-3d');
    await p.waitForSelector('#studio canvas[data-renderer="three"]');
    await p.tap('[data-model-choice=highback]');
    await p.tap('[data-fabric=Espresso]');
    assert.equal(await p.getAttribute('#studio-shop','href'),'/?view=highback&shade=Espresso');
    await p.tap('#studio-shop');
    await p.waitForURL(/view=highback&shade=Espresso/);
    assert.equal(await p.textContent('.swatch-name'),'Espresso');
    for(const slug of ['backless','highback']){
      await p.goto(base+links[slug]);
      assert.equal(await p.getAttribute('#studio','data-model'),slug);
      assert((await p.textContent('[type="application/ld+json"]')).includes('OutOfStock'));
      for(const size of Object.keys(sizes)){
        await p.tap('[data-size="'+size+'"]');
        for(const unit of ['in','cm']){
          await p.tap('.live [data-unit="'+unit+'"]');
          const a=await p.locator('#ranges b').allTextContents();
          const cells=await p.locator('[data-row="'+size+'"] td').allTextContents();
          assert.deepEqual(a,cells.map(v=>v+' '+unit));
          assert.deepEqual(cells,['bust','waist','hip'].map(k=>sizes[size][k].map(x=>unit==='cm'?Number((x*2.54).toFixed(1)):x).join('–')));
        }
      }
      await p.tap('.add');
      assert(await p.isVisible('#cart[open]'));
      assert((await p.textContent('#items')).includes('Checkout is closed'));
      assert.equal(calls.length,0);
    }
    console.log('11 previews · both styles · 9 sizes × inches/cm · no order transmitted');
    await p.goto(base+'/products/backless?mode=sold&size=S');
    assert(await p.isDisabled('.add'));
    assert.match(await p.textContent('[data-stock]'),/Out of stock/);
    await p.goto(base+'/products/backless?mode=live&shade=Cappuccino&pack=2&size=M&second=Cappuccino');
    assert(await p.isVisible('.offer-breakdown'));
    assert.equal(await p.textContent('#amount'),'$69.99');
    await p.tap('[data-bump]');
    await p.selectOption('[data-bump-color]','Espresso');
    assert.equal(await p.textContent('#amount'),'$109.98');
    await p.tap('.add');
    await p.waitForURL(base+'/cart');
    assert.deepEqual(calls,[{items:[{id:1022,quantity:2},{id:1112,quantity:1}]}]);
    await p.goto(base+'/?mode=live');
    await p.tap('[data-quick="highback"]');
    await p.tap('[data-size="5XL"]');
    await p.tap('.add');
    await p.waitForURL(base+'/cart');
    assert.deepEqual(calls[1],{items:[{id:1108,quantity:1}]});
    console.log('Local mocked Ajax Cart API · unavailable stock, duplicate shades, extra style, quick add');
    await p.addInitScript(()=>{
      const previous=HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext=function(t,...opts){return t.includes('webgl')?null:previous.call(this,t,...opts)};
    });
    await p.goto(base+'/#studio');
    await p.waitForSelector('#studio[data-mode=still]');
    for(const style of ['backless','highback']){
      await p.tap('[data-model-choice="'+style+'"]');
      for(const shade of ['Black','Cappuccino','Espresso']){
        await p.tap('[data-fabric="'+shade+'"]');
        for(let angle=0;angle<4;angle++){
          await p.tap('[data-angle="'+angle+'"]');
          await p.locator('.poster').evaluate(img=>img.decode());
          assert((await p.getAttribute('.poster','src')).endsWith((style==='highback'?'highback-':'form-')+shade.toLowerCase()+'-'+angle+'.webp'));
        }
      }
    }
    console.log('All 24 alternative views available when WebGL is disabled');
    assert.deepEqual(errors,[]);
  }finally{await b.close();server.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
