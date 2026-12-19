(()=>{
'use strict';
const cfg=window.Curve;
const asset=name=>cfg.assets[name];
const url=(slug,q='')=>cfg.links[slug]+(q?(cfg.links[slug].includes('?')?'&':'?')+q:'');
'use strict';
(()=>{
  const studio=document.querySelector('#studio');
  const poster=studio.querySelector('.poster');
  const canvas=studio.querySelector('canvas');
  const hint=studio.querySelector('.spin-note span');
  const tones=[...studio.querySelectorAll('[data-fabric]')];
  const angles=[...studio.querySelectorAll('[data-angle]')];
  const intro=document.querySelector('.campaign');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const clamp=x=>Math.min(1,Math.max(0,x));
  const twoPi=Math.PI*2;
  const shortest=a=>a-twoPi*Math.round(a/twoPi);
  const mix=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t);
  let frame=0,paint=null,grab=null,seen=false,ready=false;
  let tone='Black',angle=0,view,material,studioY=-1;
  let pending=false,mx=0,my=0,tx=0,ty=0;
  const label=studio.querySelector('.tone-label');
  const shop=studio.querySelector('#studio-shop');
  const page=document.body.dataset.page;
  const studies=JSON.parse(document.querySelector('#study-data').textContent);
  const choices=[...studio.querySelectorAll('[data-model-choice]')];
  let model=studio.dataset.model;
  const spin=studio.querySelector('.spin-toggle');
  let orbitFrame=0,dyeFrame=0;
  function detectAngle(){
    const distances=window.cutViews[model].map(v=>Math.abs(shortest(v[0]-view[0])));
    const index=distances.indexOf(Math.min(...distances));
    if(index!==angle)select(index);
  }
  function stopSpin(){
    if(!orbitFrame)return;
    cancelAnimationFrame(orbitFrame);
    orbitFrame=0;
    spin.removeAttribute('data-running');
    spin.textContent='Play 360°';
    studio.querySelector('.angle-detail').setAttribute('aria-live','polite');
  }
  // One complete revolution on request, with no background animation.
  spin.onclick=()=>{
    if(!paint||orbitFrame)return stopSpin();
    seen=true;
    cancelAnimationFrame(frame);
    spin.dataset.running='';
    spin.textContent='Stop';
    studio.querySelector('.angle-detail').setAttribute('aria-live','off');
    const start=performance.now(),heading=view[0];
    function rotate(now){
      const t=clamp((now-start)/8200);
      view[0]=heading+twoPi*t-Math.sin(twoPi*t)*.38;
      detectAngle();
      draw();
      if(t<1)orbitFrame=requestAnimationFrame(rotate);
      else stopSpin();
    }
    orbitFrame=requestAnimationFrame(rotate);
  };
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stopSpin();});
  function showStill(){
    const {prefix,title}=studies[model];
    poster.src=asset(prefix+tone.toLowerCase()+'-'+angle+'.webp');
    poster.alt=title+' Bodysuit in '+tone+', '+angles[angle].textContent.toLowerCase()+' design illustration';
  }
  function fallback(){
    stopSpin();
    cancelAnimationFrame(dyeFrame);
    cancelAnimationFrame(frame);
    spin.hidden=true;
    paint=null;
    canvas.hidden=true;
    canvas.removeAttribute('tabindex');
    showStill();
    poster.hidden=false;
    hint.textContent='Choose an angle';
    studio.dataset.mode='still';
  }
  function draw(){
    paint?.(...view,material,model);
  }
  function moveTo(duration=690){
    if(!paint){showStill();return;}
    cancelAnimationFrame(frame);
    const start=performance.now(),from=view.slice();
    const to=window.cutViews[model][angle].slice();
    to[0]=from[0]+shortest(to[0]-from[0]);
    function step(now){
      const t=reduced.matches?1:clamp((now-start)/duration);
      const ease=t*t*(3-2*t);
      view=mix(from,to,ease);
      draw();
      if(t<1)frame=requestAnimationFrame(step);
    }
    step(start);
  }
  function select(index){
    angle=index;
    angles.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
    studio.querySelector('.angle-detail p').textContent=studies[model].views[index][1];
    canvas.setAttribute('aria-valuetext',angles[angle].textContent);
    canvas.setAttribute('aria-valuenow',angle);
  }
  function turn(index){
    stopSpin();
    seen=true;
    select((index+angles.length)%angles.length);
    moveTo();
  }
  function updateShade(next){
    if(next===tone)return;
    tone=next;
    label.textContent=tone;
    tones.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.fabric===tone)));
    if(!paint){showStill();return;}
    cancelAnimationFrame(dyeFrame);
    const start=performance.now(),from=material.slice();
    function dye(now){
      const t=reduced.matches?1:clamp((now-start)/360);
      material=mix(from,window.cutShades[tone],t);
      draw();
      if(t<1)dyeFrame=requestAnimationFrame(dye);
    }
    dye(start);
  }
  function picker(){
    if(page==='index')return document.querySelector('[data-card="'+model+'"]');
    if(page===model)return document.querySelector('.color-group');
    return null;
  }
  function linkProduct(){
    shop.querySelector('span').textContent=page===model?'Choose my size':studies[model].shop;
    if(page===model){shop.href='#buy';return;}
    const params=new URLSearchParams({shade:tone});
    const size=document.querySelector('[data-size][aria-pressed=true]');
    if(size)params.set('size',size.dataset.size);
    if(page!=='index'&&document.querySelector('[name=pack]:checked')?.value==='2'){
      params.set('pack','2');
      params.set('second',document.querySelector('#other [data-shade][aria-pressed=true]').dataset.shade);
    }
    shop.href=url(model,params.toString());
  }
  function syncShade(){
    const b=picker()?.querySelector('[aria-pressed=true]:is([data-shade],[data-color])');
    updateShade(b?.dataset.shade||b?.dataset.color||tone);
    linkProduct();
  }
  function chooseFabric(next){
    const attr=page==='index'?'data-color':'data-shade';
    const b=picker()?.querySelector('['+attr+'="'+next+'"]');
    if(b&&b.getAttribute('aria-pressed')!=='true')b.click();
    updateShade(next);
    linkProduct();
  }
  function switchModel(next,fromGallery=false){
    if(next===model){syncShade();return;}
    cancelAnimationFrame(frame);
    grab=null;
    model=studio.dataset.model=next;
    const {title,views}=studies[model];
    choices.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.modelChoice===model)));
    studio.querySelector('#study-title span').textContent=title;
    canvas.setAttribute('aria-label','Rotate '+title+' Bodysuit with the left and right arrow keys');
    angles.forEach((b,i)=>b.textContent=views[i][0]);
    select(angle);
    // Compare at the exact same orientation, including a freely dragged angle.
    // A gallery shortcut instead opens that product in its chosen color.
    if(fromGallery)syncShade();
    else chooseFabric(tone);
    if(paint){
      cancelAnimationFrame(dyeFrame);
      material=window.cutShades[tone].slice();
      try{draw();}catch{fallback();}
    }else showStill();
    if(!reduced.matches)studio.querySelector('.viewport').animate?.(
      [{opacity:.32,transform:'scale(.966)'},{opacity:1,transform:'scale(1)'}],
      {duration:360,easing:'ease-out'}
    );
  }
  choices.forEach(b=>b.onclick=()=>{
    seen=true;
    switchModel(b.dataset.modelChoice);
    load();
  });
  tones.forEach(b=>b.onclick=()=>{
    seen=true;
    chooseFabric(b.dataset.fabric);
  });
  document.addEventListener('click',e=>{
    if(e.target.closest('[data-color],[data-size],[data-preview],#apply,[data-shade]'))syncShade();
  });
  document.addEventListener('change',e=>{
    if(e.target.matches('[name=pack]'))linkProduct();
  });
  angles.forEach((b,i)=>b.onclick=()=>turn(i));
  canvas.addEventListener('keydown',e=>{
    if(['ArrowRight','ArrowLeft','Home','End'].includes(e.key)){
      e.preventDefault();
      turn({ArrowRight:angle+1,ArrowLeft:angle-1,Home:0,End:3}[e.key]);
    }
  });
  canvas.addEventListener('pointerdown',e=>{
    if(!paint||!e.isPrimary||e.button!==0)return;
    seen=true;
    stopSpin();
    cancelAnimationFrame(frame);
    canvas.setPointerCapture(e.pointerId);
    grab={x:e.clientX,from:view[0],id:e.pointerId};
  });
  canvas.addEventListener('pointermove',e=>{
    if(grab?.id!==e.pointerId)return;
    view[0]=grab.from+(e.clientX-grab.x)*twoPi/canvas.clientWidth;
    detectAngle();
    cancelAnimationFrame(frame);
    frame=requestAnimationFrame(draw);
  });
  canvas.addEventListener('lostpointercapture',()=>{grab=null;});
  canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();fallback();});
  canvas.addEventListener('webglcontextrestored',start);
  function start(){
    try{
      const narrow=studio.querySelector('.viewport').clientWidth<330;
      canvas.width=narrow?510:680;
      canvas.height=narrow?660:880;
      paint=window.createGarment(canvas);
      if(!paint)return fallback();
      view=window.cutViews[model][angle].slice();
      material=window.cutShades[tone].slice();
      draw();
      poster.hidden=true;
      canvas.hidden=false;
      canvas.tabIndex=0;
      canvas.setAttribute('role','slider');
      canvas.setAttribute('aria-valuemin','0');
      canvas.setAttribute('aria-valuemax','3');
      select(angle);
      hint.textContent='Drag to rotate';
      spin.hidden=false;
      studio.dataset.mode='webgl';
      schedule();
    }catch{fallback();}
  }
  function load(){
    if(ready)return;
    ready=true;
    const script=document.createElement('script');
    script.src=asset('cs-shapes.js');
    script.onload=()=>{
      if(!cfg.three)return start();
      const engine=document.createElement('script');
      engine.src=asset('cs-three.js');
      engine.onload=start;
      engine.onerror=start;
      document.head.append(engine);
    };
    script.onerror=fallback;
    document.head.append(script);
  }
  // The hero, the store and size selection work without a GPU or this module.
  syncShade();
  if('IntersectionObserver' in window){
    const lazy=new IntersectionObserver(entries=>{
      if(!entries.some(x=>x.isIntersecting))return;
      lazy.disconnect();
      load();
    },{rootMargin:'64px 0px'});
    const viewport=studio.querySelector('.viewport');
    lazy.observe(viewport);
    new IntersectionObserver(([entry])=>{
      if(!entry.isIntersecting)stopSpin();
    }).observe(viewport);
  }else studio.addEventListener('pointerenter',load,{once:true});
  document.querySelectorAll('[data-model-link]').forEach(a=>a.addEventListener('click',()=>{
    switchModel(a.dataset.modelLink,true);
    load();
  }));
  function compose(){
    pending=false;
    if(reduced.matches)return;
    mx+=(tx-mx)*.105;
    my+=(ty-my)*.105;
    if(intro&&!intro.hidden){
      const r=intro.getBoundingClientRect();
      if(r.bottom>0){
        const p=clamp(-r.top/r.height);
        intro.style.setProperty('--typeY',(-p*78-my*7)+'px');
        intro.style.setProperty('--typeX',-mx*17+'px');
        intro.style.setProperty('--modelY',(p*r.height*.18+my*2)+'px');
        intro.style.setProperty('--modelX',mx*9+'px');
        intro.style.setProperty('--push',1+p*.16);
        intro.style.setProperty('--halo',-mx*26+'px');
      }
    }
    if(!seen&&paint&&!grab){
      const r=studio.getBoundingClientRect();
      const p=clamp((innerHeight-r.top)/Math.min(innerHeight*.68,r.height*.84));
      if(p!==studioY){
        view[0]=window.cutViews[model][0][0]+2.88*(1-p)*(1-p);
        draw();
        studioY=p;
        if(p===1)seen=true;
      }
    }
    if(Math.abs(tx-mx)+Math.abs(ty-my)>.008)schedule();
  }
  function schedule(){
    if(!pending&&!reduced.matches){pending=true;requestAnimationFrame(compose);}
  }
  if(intro){
    intro.addEventListener('pointermove',e=>{
      if(e.pointerType!=='mouse')return;
      tx=2*e.clientX/innerWidth-1;ty=2*e.clientY/innerHeight-1;
      schedule();
    });
    intro.addEventListener('pointerleave',()=>{tx=ty=0;schedule();});
  }
  window.addEventListener('scroll',schedule,{passive:true});
  window.addEventListener('resize',schedule);
  reduced.addEventListener('change',()=>{
    if(reduced.matches){
      stopSpin();
      intro?.removeAttribute('style');
      moveTo();
    }else schedule();
  });
  schedule();
})();

})();
