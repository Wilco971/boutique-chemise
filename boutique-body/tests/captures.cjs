// From boutique-body, with the same server and Playwright as tests/store.cjs.
const {chromium}=require('playwright');
const base=process.env.STORE_URL || 'http://127.0.0.1:3000/';
async function shot(p,name){
  await p.evaluate(async()=>{
    await document.fonts.ready;
    await Promise.all([...document.images].filter(el=>el.offsetWidth && el.getBoundingClientRect().top<innerHeight && el.getBoundingClientRect().bottom>0).map(el=>el.decode()));
  });
  // Let the browser’s native touch highlight fade.
  await p.waitForTimeout(450);
  await p.screenshot({path:'controle/'+name+'.jpg',quality:88});
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try {
    const wide=await browser.newPage({viewport:{width:1440,height:900},reducedMotion:'reduce'});
    await wide.goto(base);
    await shot(wide,'desktop');
    await wide.click('.campaign .view-3d');
    await wide.waitForSelector('#studio[data-mode]');
    await wide.click('[data-fabric="Espresso"]');
    await wide.click('[data-angle="2"]');
    await shot(wide,'studio');
    await wide.click('[data-model-choice="highback"]');
    await wide.click('[data-fabric="Cappuccino"]');
    await wide.click('[data-angle="0"]');
    await shot(wide,'studio-dos-haut');
    await wide.goto(base+'backless.html');
    await shot(wide,'dos-nu');
    const p=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,reducedMotion:'reduce'});
    await p.goto(base);
    await shot(p,'accueil');
    await p.tap('[data-move="1"]');
    await shot(p,'soiree');
    await p.tap('[data-move="1"]');
    await shot(p,'jour');
    await p.click('[data-view="compare"]');
    await p.evaluate(()=>document.querySelector('#collection').scrollIntoView());
    await shot(p,'comparer');
    await p.goto(base+'backless.html?pack=2&shade=Cappuccino&second=Espresso&size=2XL');
    await p.tap('.live [data-unit="cm"]');
    await p.evaluate(()=>window.scrollTo(0,document.querySelector('fieldset').getBoundingClientRect().top+scrollY-20));
    await shot(p,'mensurations');
    await p.tap('.add');
    await shot(p,'panier');
    await p.goto(base+'highback.html?shade=Espresso#studio');
    await p.waitForSelector('#studio[data-mode]');
    await p.tap('[data-angle="3"]');
    await shot(p,'studio-mobile');
  } finally {await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
