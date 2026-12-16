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
  const primary=document.querySelector('.color-group');
  const cover=document.querySelector('[data-card="backless"]');
  const shadePicker=cover||primary;
  function showStill(){
    poster.src='assets/form-'+tone.toLowerCase()+'-'+angle+'.webp';
    poster.alt=tone+' bodysuit, '+angles[angle].textContent.toLowerCase()+' design illustration';
  }
  function fallback(){
    cancelAnimationFrame(frame);
    paint=null;
    canvas.hidden=true;
    canvas.removeAttribute('tabindex');
    showStill();
    poster.hidden=false;
    hint.textContent='Choose an angle';
    studio.dataset.mode='still';
  }
  function draw(){
    paint?.(...view,material);
  }
  function moveTo(duration=690){
    if(!paint){showStill();return;}
    cancelAnimationFrame(frame);
    const start=performance.now(),from=view.slice(),dye=material.slice();
    const to=window.cutViews.backless[angle].slice();
    to[0]=from[0]+shortest(to[0]-from[0]);
    function step(now){
      const t=reduced.matches?1:clamp((now-start)/duration);
      const ease=t*t*(3-2*t);
      view=mix(from,to,ease);
      material=mix(dye,window.cutShades[tone],ease);
      draw();
      if(t<1)frame=requestAnimationFrame(step);
    }
    step(start);
  }
  function select(index){
    angle=index;
    angles.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
    studio.querySelectorAll('.angle-detail p').forEach((p,i)=>p.hidden=i!==index);
    canvas.setAttribute('aria-valuetext',angles[angle].textContent);
    canvas.setAttribute('aria-valuenow',angle);
  }
  function turn(index){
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
    cancelAnimationFrame(frame);
    const start=performance.now(),from=material.slice();
    function dye(now){
      const t=reduced.matches?1:clamp((now-start)/360);
      material=mix(from,window.cutShades[tone],t);
      draw();
      if(t<1)frame=requestAnimationFrame(dye);
    }
    dye(start);
  }
  function syncShade(){
    const b=shadePicker.querySelector('[aria-pressed=true]:is([data-shade],[data-color])');
    updateShade(b?.dataset.shade||b?.dataset.color||'Black');
    if(cover)shop.href=cover.querySelector('[data-detail]').href;
  }
  tones.forEach(b=>b.onclick=()=>{
    seen=true;
    const attr=cover?'data-color':'data-shade';
    shadePicker.querySelector('['+attr+'="'+b.dataset.fabric+'"]').click();
    syncShade();
  });
  document.addEventListener('click',e=>{
    if(e.target.closest('[data-color],[data-size],[data-preview],#apply,[data-shade],.view-3d'))syncShade();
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
    cancelAnimationFrame(frame);
    material=window.cutShades[tone].slice();
    canvas.setPointerCapture(e.pointerId);
    grab={x:e.clientX,from:view[0],id:e.pointerId};
  });
  canvas.addEventListener('pointermove',e=>{
    if(grab?.id!==e.pointerId)return;
    view[0]=grab.from+(e.clientX-grab.x)*twoPi/canvas.clientWidth;
    const distances=window.cutViews.backless.map(v=>Math.abs(shortest(v[0]-view[0])));
    const index=distances.indexOf(Math.min(...distances));
    if(index!==angle)select(index);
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
      view=window.cutViews.backless[angle].slice();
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
      studio.dataset.mode='webgl';
      schedule();
    }catch{fallback();}
  }
  function load(){
    if(ready)return;
    ready=true;
    const script=document.createElement('script');
    script.src='form.js';
    script.onload=start;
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
    lazy.observe(studio.querySelector('.viewport'));
  }else studio.addEventListener('pointerenter',load,{once:true});
  document.querySelectorAll('.view-3d').forEach(a=>a.addEventListener('click',load));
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
        view[0]=window.cutViews.backless[0][0]+2.88*(1-p)*(1-p);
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
      intro?.removeAttribute('style');
      moveTo();
    }else schedule();
  });
  schedule();
})();
