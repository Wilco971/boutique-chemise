// Run from boutique-body with Playwright available on NODE_PATH.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const base=process.env.STORE_URL || 'http://127.0.0.1:3000/';
const pages=fs.readdirSync('public').filter(path=>path.endsWith('.html'));
const errors=[];
async function run(browser){
  const {sizes,prices,usd,products}=await import('../src/catalog.mjs');
  const chart=fs.readFileSync('prompt-astra-site-body.md','utf8').split('\n').filter(l=>l.includes(' : Bust '));
  assert.equal(chart.length,9);
  assert.deepEqual(Object.keys(sizes),chart.map(l=>l.split(' ')[1]));
  for(const row of chart){
    const s=sizes[row.split(' ')[1]];
    assert.deepEqual([s.bust,s.waist,s.hip].flat(),row.split(' : ')[1].match(/[\d.]+/g).map(Number));
  }
  const p=await browser.newPage({reducedMotion:'reduce'});
  p.setDefaultTimeout(4500);
  p.on('pageerror',err=>errors.push(err.message));
  p.on('response',res=>{if(res.status()>=400)errors.push(res.url());});
  for(const w of [320,390,820,1440]){
    await p.setViewportSize({width:w,height:844});
    for(const file of pages){
      await p.goto(base+file);
      const issues=await p.evaluate(async()=>{
        await document.fonts.ready;
        const issues=[];
        if(document.body.scrollWidth>innerWidth)issues.push('horizontal overflow');
        if(document.querySelectorAll('h1').length!==1)issues.push('heading');
        for(const el of document.querySelectorAll('button,a.btn,summary')){
          const r=el.getBoundingClientRect();
          if(r.width && r.height<44)issues.push('target '+el.outerHTML.slice(0,55));
        }
        for(const el of document.images){
          if(!el.width||!el.hasAttribute('height')||!el.hasAttribute('alt'))issues.push('image');
        }
        for(const a of document.links){
          if(a.pathname===location.pathname && a.hash && !document.getElementById(a.hash.slice(1)))issues.push(a.href);
        }
        return issues;
      });
      assert.deepEqual(issues,[],w+' '+file+' '+issues.join());
      if(w===390){
        for(const address of await p.locator('a').evaluateAll(as=>as.map(a=>a.href))){
          const u=new URL(address);
          if(u.protocol==='mailto:')continue;
          assert.equal(u.origin,new URL(base).origin);
          const target='public/'+u.pathname.split('/').pop();
          assert(fs.existsSync(target),address);
          if(u.hash)assert(fs.readFileSync(target,'utf8').includes('id="'+u.hash.slice(1)+'"'),address);
        }
      }
    }
    console.log(w+'px · '+pages.length+' pages passed');
  }
  await p.setViewportSize({width:390,height:844});
  await p.goto(base);
  await p.click('.menu');
  await p.click('#navigation a[href="size-guide.html"]');
  await p.fill('[name=waist]','38');
  await p.fill('[name=hip]','49');
  await p.click('#finder .btn');
  await p.click('#apply');
  assert.equal(await p.getAttribute('[data-size="2XL"]','aria-pressed'),'true');
  for(const k of Object.keys(products)){
    await p.goto(base+k+'.html');
    const schema=JSON.parse(await p.locator('[type="application/ld+json"]').textContent());
    assert.deepEqual(schema.size,Object.keys(sizes));
    for (const size of Object.keys(sizes)){
      await p.click('[data-size="'+size+'"]');
      await p.click('.add');
      assert((await p.textContent('#items')).includes(' · '+size));
      await p.click('[data-op=remove]');
      await p.keyboard.press('Escape');
    }
    await p.reload();
    assert.equal(schema.offers[1].price,usd(prices.pair).slice(1));
    await p.click('.add');
    assert.match(await p.textContent('#error'),/size/);
    await p.click('.save');
    await p.click('.heart');
    assert.match(await p.textContent('#wishlist'),new RegExp(products[k].name));
    await p.click('#wishlist .under');
    await p.keyboard.press('Escape');
    for(const unit of ['in','cm','in']){
      await p.click('.live [data-unit="'+unit+'"]');
      for(const [s,v] of Object.entries(sizes)){
        const expected=['bust','waist','hip'].map(d=>v[d].map(x=>unit==='cm'?+(x*2.54).toFixed(1):x).join('–'));
        assert.deepEqual((await p.locator('[data-row="'+s+'"] td').allTextContents()).slice(0,3),expected);
        assert.equal(await p.getAttribute('[data-size="'+s+'"]','disabled'),null);
        await p.click('[data-size="'+s+'"]');
        assert.deepEqual((await p.locator('#ranges b').allTextContents()).slice(0,3),expected.map(x=>x+' '+unit));
      }
    }
    await p.click('#size-guide [data-unit="cm"]');
    assert.match(await p.textContent('#ranges'),/cm/);
    await p.fill('[name=waist]','95.3');
    await p.fill('[name=hip]','120.7');
    await p.click('#finder .btn');
    assert.match(await p.textContent('#advice'),/2XL/);
    await p.click('#apply');
    await p.click('[data-slide="2"]');
    await p.click('[data-step="-1"]');
    assert.equal(await p.getAttribute('[data-slide="1"]','aria-pressed'),'true');
    await p.selectOption('#filter','3XL');
    assert.match(await p.textContent('#feedback'),/3XL/);
    await p.click('[name=pack][value="2"]');
    await p.click('[data-shade="Cappuccino"]');
    await p.click('#other [data-shade="Espresso"]');
    await p.click('.add');
    const order=await p.textContent('#items');
    assert(order.includes(usd(prices.pair)) && order.includes('Cappuccino + Espresso · 2XL') && order.includes('qualifies'));
    await p.click('[data-op=plus]');
    assert((await p.textContent('#items')).includes(usd(prices.pair*2)));
    await p.reload();
    await p.click('.bag');
    assert.equal(await p.textContent('#count'),'4');
    await p.click('[data-op=minus]');
    await p.click('[data-op=remove]');
    await p.keyboard.press('Escape');
    await p.goto(base+k+'.html?shade=Espresso&size=XL');
    await p.click('.add');
    assert((await p.textContent('#items')).includes(usd(prices.freeShipping-prices.single)+' away'));
    await p.click('[data-op=remove]');
    console.log(k+' · gallery, favorites, fit, reviews, single and bundle passed');
  }
  for(const [width,height] of [[320,640],[390,844],[820,1180],[1280,640],[1440,900]]){
    await p.setViewportSize({width,height});
    await p.goto(base+'index.html');
    await p.evaluate(()=>document.fonts.ready);
    assert(await p.evaluate(()=>document.querySelector('.scene-nav').getBoundingClientRect().right <
      document.querySelector('.hero .credit').getBoundingClientRect().left),'campaign controls overlap');
    await p.click('[data-move="1"]');
    assert.equal(await p.textContent('#look-count'),'02');
    assert(await p.evaluate(()=>document.querySelector('.scene:not([hidden]) .actions').getBoundingClientRect().bottom <
      document.querySelector('.scene-nav').getBoundingClientRect().top),'buttons overlap campaign controls');
    await p.keyboard.press('ArrowRight');
    assert.equal(await p.textContent('#look-count'),'03');
    assert(await p.evaluate(()=>document.querySelector('.scene:not([hidden]) .actions').getBoundingClientRect().bottom <
      document.querySelector('.scene-nav').getBoundingClientRect().top),'buttons overlap campaign controls');
    await p.click('[data-move="1"]');
    assert.equal(await p.textContent('#look-count'),'01');
    assert(await p.evaluate(()=>document.querySelector('.scene:not([hidden]) .actions').getBoundingClientRect().bottom <
      document.querySelector('.scene-nav').getBoundingClientRect().top),'buttons overlap campaign controls');
    if(width<800){
      await p.click('.menu');
      await p.click('#navigation a[href$="#collection"]');
      assert(!await p.isVisible('#navigation'));
      await p.click('.menu');
      await p.click('#navigation [data-open="search-panel"]');
    }else await p.click('.tools .search');
    await p.fill('#query','espresso');
    assert.equal(await p.locator('#results .item').count(),2);
    await p.fill('#query','espresso thong');
    assert.equal(await p.getAttribute('#results .item','href'),'backless.html?shade=Espresso');
    await p.click('#search-panel [data-close]');
    await p.click('.campaign [data-open="fit-guide"]');
    await p.fill('[name=waist]','39');
    await p.fill('[name=hip]','49');
    await p.click('#finder .btn');
    await p.click('#apply');
    assert.match(await p.textContent('[data-quick="backless"]'),/2XL/);
    await p.click('[data-view="look"]');
    assert.equal(await p.locator('.styled img:visible').count(),2);
    await p.click('[data-card="backless"] [data-color="Cappuccino"]');
    assert.equal(await p.locator('.portrait:visible').count(),2);
    assert.match(await p.getAttribute('[data-detail]','href'),/shade=Cappuccino&size=2XL/);
    await p.click('[data-quick="backless"]');
    await p.click('#quick [data-open="fit-guide"]');
    await p.keyboard.press('Escape');
    assert(await p.isVisible('#quick'));
    await p.click('.add');
    assert.match(await p.textContent('#items'),/Cappuccino · 2XL/);
    await p.click('[data-op=remove]');
    await p.keyboard.press('Escape');
    await p.click('[data-preview="3XL"]');
    await p.click('.measuring [data-unit="cm"]');
    assert.match(await p.textContent('#preview-ranges'),/cm/);
    await p.click('[data-pair="highback"]');
    await p.click('#build-set');
    await p.click('#other [data-shade="Cappuccino"]');
    await p.click('#quick-link');
    await p.waitForURL(/highback.html/);
    assert.equal(await p.textContent('#amount'),usd(prices.pair));
    assert.equal(await p.getAttribute('[data-size="3XL"]','aria-pressed'),'true');
    assert.equal(await p.textContent('#other .swatch-name'),'Cappuccino');
    await p.click('[data-slide="0"]');
    await p.keyboard.press('ArrowRight');
    assert.equal(await p.getAttribute('[data-slide="1"]','aria-pressed'),'true');
    await p.click('.add');
    assert.match(await p.textContent('#items'),/Black \+ Cappuccino · 3XL/);
    await p.click('[data-op=remove]');
    console.log(width+'px · campaign, search, fit, styling, quick shop and bundle passed');
  }
  assert.deepEqual(errors,[]);
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try{await run(browser);}finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
