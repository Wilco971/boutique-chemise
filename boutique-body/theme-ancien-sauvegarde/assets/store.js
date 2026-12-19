(()=>{
'use strict';
const cfg=window.Curve;
const asset=name=>cfg.assets[name];
const url=(slug,q='')=>cfg.links[slug]+(q?(cfg.links[slug].includes('?')?'&':'?')+q:'');
'use strict';
const $ = (s,root=document)=>root.querySelector(s);
const $$ = (s,root=document)=>[...root.querySelectorAll(s)];
const {prices,products,shades,sizes,models}=JSON.parse($('#catalog').textContent);
const home=document.body.dataset.page==='index';
let key=home?'backless':document.body.dataset.page;
let fitFromQuick=false;
const money=n=>'$'+(n/100).toFixed(2);
const has=(o,k)=>typeof k==='string' && Object.hasOwn(o,k);
function read(k,test) {
  try {
    const data=JSON.parse(localStorage.getItem('fit.'+k));
    if(Array.isArray(data))return data.filter(test);
  } catch { /* Storage can be disabled. */ }
  return [];
}
function write(k,data) {
  try {localStorage.setItem('fit.'+k,JSON.stringify(data));} catch { /* In-memory only */ }
}
const saved=read('saved',id=>has(products,id));
const bag=cfg.live?[]:read('bag',a=>a && has(products,a.id) && has(sizes,a.size) &&
  Array.isArray(a.colors) && [1,2].includes(a.colors.length) && a.colors.every(c=>has(shades,c)) &&
  Number.isSafeInteger(a.qty) && a.qty>0 && a.qty<=99);

function pressed(button,state) {button.setAttribute('aria-pressed',String(state));}
function openDrawer(id) {
  if(id==='cart'&&cfg.live){location.assign(cfg.cart);return;}
  $('#shopmenu').open=false;
  const current=$('dialog[open]');
  if(id==='fit-guide')fitFromQuick=current?.id==='quick';
  if(current && current.id!==id)current.close();
  const next=document.getElementById(id);
  next.showModal();
  next.scrollTop=0;
  if(id==='search-panel')$('#query').focus();
}
$$('[data-open]').forEach(b=>b.onclick=()=>openDrawer(b.dataset.open));
$$('dialog').forEach(d=>{
  function dismiss(){
    d.close();
    if(d.id==='fit-guide' && fitFromQuick)openDrawer('quick');
  }
  $('[data-close]',d).onclick=dismiss;
  d.addEventListener('cancel',e=>{e.preventDefault();dismiss();});
  d.addEventListener('click',e=>{
    if(e.target===d && e.clientX<d.getBoundingClientRect().left)dismiss();
  });
});
document.addEventListener('click',e=>{
  e.target.closest('dialog a')?.closest('dialog').close();
  if(!e.target.closest('#shopmenu')||e.target.closest('#shopmenu a'))$('#shopmenu').open=false;
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('#shopmenu').open=false;});

function thumbnails(id,colors) {
  return colors.map(shade=>{
    const model=models[id][shade];
    const file=model?.file||(id+(shade==='Black'?'-sm.webp':'-shades.webp'));
    return `<img src="${asset(file)}" alt="${shade}" data-tone="${shade}" width="78" height="98">`;
  }).join('');
}
function item(id,details,colors=['Black']) {
  const pictures=thumbnails(id,colors);
  return `<article class="item"><div class="mini-photos">${pictures}</div><div><a href="${url(id,'shade='+colors[0])}"><b>${products[id]}</b></a>${details}</div></article>`;
}
const keepShopping='<a class="btn" href="'+url('index')+'#collection">Shop bodysuits</a>';
function drawSaved() {
  $$('[data-save]').forEach(b=>pressed(b,saved.includes(b.dataset.save)));
  $('.heart').classList.toggle('filled',saved.length>0);
  $('#wishlist').innerHTML=saved.map(id=>item(id,`<div><button class="under" data-save="${id}">Remove</button></div>`)).join('')||
    '<p>Tap the heart on a bodysuit to save it here.</p>'+keepShopping;
}
document.addEventListener('click',e=>{
  const id=e.target.closest('[data-save]')?.dataset.save;
  if(!has(products,id))return;
  if(saved.includes(id))saved.splice(saved.indexOf(id),1);
  else saved.push(id);
  write('saved',saved);
  drawSaved();
});
function drawBag(){
  let total=0,count=0;
  let html=bag.map(({id,size,colors,qty},i)=>{
    const amount=(colors.length===2?prices.pair:prices.single)*qty;
    total+=amount;
    count+=qty*colors.length;
    return item(id,`<p>${colors.join(' + ')} · ${size}</p>
      <b>${money(amount)}</b>
      <div class="qty"><button data-op="minus" data-id="${i}" aria-label="Decrease quantity" ${qty===1?'disabled':''}>−</button>
      ${qty}<button data-op="plus" data-id="${i}" aria-label="Increase quantity" ${qty===99?'disabled':''}>+</button>
      <button class="under" data-op="remove" data-id="${i}">Remove</button></div>`,colors);
  }).join('');
  const badge=$('#count');
  badge.textContent=count||'';
  if(count&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
    badge.animate?.([{transform:'scale(.7)'},{transform:'scale(1.3)'},{transform:'scale(1)'}],{duration:320});
  $('.bag').setAttribute('aria-label','Shopping bag, '+count+' items');
  $('#items').innerHTML=count?html+`<div class="row"><strong>Subtotal</strong><strong>${money(total)}</strong></div>
    <p>${total>=prices.freeShipping?'Your bag qualifies for free U.S. shipping.':money(prices.freeShipping-total)+' away from free U.S. shipping.'}</p>
    <div class="shipping-meter" aria-hidden="true"><span style="width:${Math.min(100,total*100/prices.freeShipping)}%"></span></div>
    <p class="fine">60-Day Fit Guarantee — free size exchange or refund</p>
    <p class="notice">Preview only. Checkout is closed and no stock is reserved.</p>
    <button class="btn" id="continue">Continue shopping</button>`:'<p>Your bag is empty.</p>'+keepShopping;
}
function updateBag(){
  write('bag',bag);
  drawBag();
}
$('#items').onclick=e=>{
  if(e.target.id==='continue')$('#cart').close();
  const {op,id}=e.target.dataset;
  if(!op||!bag[id])return;
  if(op==='remove')bag.splice(id,1);
  else bag[id].qty+=op==='plus'?1:-1;
  updateBag();
  const control=$(`[data-op="${op}"][data-id="${id}"]:not(:disabled)`);
  (control||$('#cart [data-close]')).focus();
};
drawSaved();
if(!cfg.live)drawBag();

let unit='in', selection='',suggestion='';
const form=$('#finder');
const rangeRow=size=>$(`[data-row="${size}"]`);
const fields=['waist','hip'];
function previewSize(size){
  $$('[data-preview]').forEach(b=>pressed(b,b.dataset.preview===size));
  const cells=$$('td',rangeRow(size));
  $('#preview-ranges').innerHTML=cells.slice(0,3).map((cell,i)=>
    `<div class="row"><span>${['Bust','Waist','Hip'][i]}</span><b>${cell.textContent} ${unit}</b></div>`).join('');
}
function fitDisplay(){
  if(!selection)return;
  $$('[data-row]').forEach(r=>r.classList.toggle('selected',r.dataset.row===selection));
  $$('[data-size]').forEach(b=>pressed(b,b.dataset.size===selection));
  $('#fit-title').textContent=selection+' · Body measurements';
  const cells=$$('td',rangeRow(selection));
  $('#ranges').innerHTML=cells.map((cell,i)=>`<span>${['Bust','Waist','Hip','US dress'][i]}<b>${cell.textContent}${i<3?' '+unit:''}</b></span>`).join('');
  $('#error').textContent='';
}
function resetFit(){
  suggestion='';
  $('#apply').hidden=true;
  $('#advice').textContent='';
}
function switchUnits(next) {
  if(unit===next)return;
  unit=next;
  $$('[data-unit]').forEach(b=>pressed(b,b.dataset.unit===unit));
  $$('[data-label]').forEach(el=>el.textContent=unit==='in'?'inches':'centimeters');
  $$('td[data-in]').forEach(cell=>cell.textContent=cell.dataset[unit]);
  for(const name of fields) {
    const input=form.elements[name];
    if(input.value)input.value=Number((Number(input.value)*(unit==='cm'?2.54:1/2.54)).toFixed(1));
  }
  resetFit();
  fitDisplay();
  if(home)previewSize($('[data-preview][aria-pressed=true]').dataset.preview);
}
if(form) {
  $$('[data-unit]').forEach(b=>b.onclick=()=>switchUnits(b.dataset.unit));
  form.oninput=resetFit;
  form.onsubmit=e=>{
    e.preventDefault();
    resetFit();
    const keys=Object.keys(sizes);
    const matches=fields.map((name,i)=>{
      const x=Number(form.elements[name].value);
      return keys.findLastIndex(s=>{
        const [lo,hi]=$$('td',rangeRow(s))[i+1].textContent.split('–').map(Number);
        return x>=lo && x<=hi;
      });
    });
    let text='One or both measurements fall outside this chart. Please check the units and your measurements.';
    if(!matches.includes(-1)){
      const s=keys[Math.max(...matches)];
      text='Start with '+s+'. '+(matches[0]!==matches[1]?'We used the larger of your two sizes. ':'')+'Check the bust range before choosing.';
      suggestion=s;
      $('#apply').hidden=false;
      $('#apply').textContent=home&&!fitFromQuick?'See both styles in '+s:$('.buy')?'Select '+s:'Shop the backless in '+s;
    }
    $('#advice').textContent=text;
    (suggestion?$('#apply'):$('#advice')).scrollIntoView({block:'nearest'});
  };
  $('#apply').onclick=()=>{
    if(!$('.buy')){location.href=url('backless','size=')+suggestion+'#buy';return;}
    selection=suggestion;
    fitDisplay();
    if(home){
      previewSize(selection);
      if(!fitFromQuick){
        $('#fit-guide').close();
        $('[data-view="cut"]').focus({preventScroll:true});
        $('#collection').scrollIntoView();
        return;
      }
      openDrawer('quick');
    }
    $(`[data-size="${selection}"]`).focus();
  };
}

if($('.buy') && ['backless','highback'].includes(document.body.dataset.page)){
  const params=new URLSearchParams(location.search);
  const frames=$$('.frame'),slides=$$('[data-slide]');
  let current=0;
  function show(i) {
    current=(i+frames.length)%frames.length;
    frames.forEach((f,j)=>{f.hidden=j!==current;pressed(slides[j],j===current);});
  }
  slides.forEach((b,i)=>b.onclick=()=>show(i));
  $$('[data-step]').forEach(b=>b.onclick=()=>show(current+Number(b.dataset.step)));
  $('.gallery')?.addEventListener('keydown',e=>{
    if(!['ArrowLeft','ArrowRight'].includes(e.key))return;
    e.preventDefault();
    show(current+(e.key==='ArrowRight'?1:-1));
    if(e.target.closest('.thumbs'))slides[current].focus({preventScroll:true});
  });
  let x=0,y=0;
  $('.stage')?.addEventListener('touchstart',e=>{x=e.touches[0].clientX;y=e.touches[0].clientY;},{passive:true});
  $('.stage')?.addEventListener('touchend',e=>{
    const dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;
    if(Math.abs(dx)>50 && Math.abs(dx)>Math.abs(dy))show(current-Math.sign(dx));
  });

  const colors=['Black','Espresso'];
  const groups=$$('.color-group');
  function chooseShade(index,name){
    colors[index]=name;
    const group=groups[index];
    $$('.swatches button',group).forEach(b=>pressed(b,b.dataset.shade===name));
    $('.swatch-name',group).textContent=name;
    if(home){refreshQuick();return;}
    const figure=$('.main-shot'),img=$('img',figure);
    const model=models[key][name];
    const thumb=$('.thumbs .cover img');
    thumb.removeAttribute('srcset');
    thumb.src=asset((model?.file||(key+(name==='Black'?'-sm.webp':'-shades.webp'))));
    thumb.dataset.tone=model?'Black':name;
    $('figcaption',figure).textContent=model?
      'Model wears size '+model.size+' · '+model.height+' · Bust / waist / hip '+model.measurements+' in':
      name+' · AI illustration · Final fit may vary';
    if(model){
      img.removeAttribute('srcset');
      img.src=asset(model.file);
      img.style.objectPosition='center';
      img.alt=model.alt;
      show(0);
      return;
    }
    if(!img.dataset.original)img.dataset.original=img.srcset;
    if(name==='Black'){
      img.srcset=img.dataset.original;
      img.src=asset(key+'.webp');
    }else{
      img.removeAttribute('srcset');
      img.src=asset(key+'-shades.webp');
    }
    img.style.objectPosition=name==='Espresso'?'left center':name==='Black'?'center':'right center';
    img.alt=products[key]+' in '+name+' · AI illustration';
    show(0);
  }
  groups.forEach((g,i)=>$$('[data-shade]',g).forEach(b=>b.onclick=()=>chooseShade(i,b.dataset.shade)));
  const pair=$('[name=pack][value="2"]');
  function packChanged(){
    $('#other').hidden=!pair.checked;
    $('.buy').classList.toggle('pair',pair.checked);
    $('#amount').textContent=money(pair.checked?prices.pair:prices.single);
    if(home)refreshQuick();
    else if(!pair.checked)chooseShade(0,colors[0]);
  }
  $$('[name=pack]').forEach(r=>r.onchange=packChanged);
  function refreshQuick(){
    const n=pair.checked?2:1;
    $('.quick-summary .mini-photos').innerHTML=thumbnails(key,colors.slice(0,n));
    $('#quick-name').textContent=products[key];
    $('#quick-link').href=url(key,'shade=')+colors[0]+(pair.checked?'&pack=2&second='+colors[1]:'')+(selection?'&size='+selection:'');
  }
  if(params.get('pack')==='2')pair.checked=true;
  packChanged();
  if(has(shades,params.get('shade')))chooseShade(0,params.get('shade'));
  if(pair.checked && has(shades,params.get('second'))){
    chooseShade(1,params.get('second'));
    chooseShade(0,colors[0]);
  }
  $$('[data-size]').forEach(b=>b.onclick=()=>{
    selection=b.dataset.size;
    fitDisplay();
    if(home){previewSize(selection);refreshQuick();}
  });
  const initial=params.get('size');
  if(has(sizes,initial)){selection=initial;fitDisplay();}
  if(!cfg.live) $('.add').onclick=()=>{
    if(!selection){$('#error').textContent='Choose your size before adding to your bag.';$('[data-size]').focus();return;}
    const choice=colors.slice(0,pair.checked?2:1);
    const match=bag.find(a=>a.id===key && a.size===selection && a.colors.join()===choice.join() && a.qty<99);
    if(match)match.qty++;
    else bag.push({id:key,size:selection,colors:choice,qty:1});
    updateBag();
    openDrawer('cart');
  };
  if(home){
    setupShowcase((id,shade,pack)=>{
      key=id;
      $('[name=pack][value="'+pack+'"]').checked=true;
      packChanged();
      chooseShade(0,shade);
      chooseShade(1,shade==='Espresso'?'Black':'Espresso');
      $('#error').textContent='';
      openDrawer('quick');
    });
    $$('[data-open="fit-guide"]').forEach(button=>button.addEventListener('click',()=>resetFit()));
    $('#apply').addEventListener('click',refreshQuick);
  }
}
if($('#filter')){
  const filter=$('#filter');
  function reviews(){
    let total=0,trueFit=0;
    $$('[data-review]').forEach(r=>{
      r.hidden=Boolean(filter.value&&r.dataset.review!==filter.value);
      if(!r.hidden&&r.dataset.fit){total++;if(r.dataset.fit==='true')trueFit++;}
    });
    const any=$('[data-review]:not([hidden])');
    $('#feedback').textContent=total?Math.round(trueFit*100/total)+'% of '+total+' fit responses say true to size.':
      any?'':'No reviews yet'+(filter.value?' for '+filter.value:'')+'.';
  }
  filter.onchange=reviews;
  reviews();
}
if($('#copy'))$('#copy').onclick=async()=>{
  const text=$('textarea');
  try{await navigator.clipboard.writeText(text.value);$('#copied').textContent='Introduction copied.';}
  catch{text.select();$('#copied').textContent='Introduction selected. Use your device’s Copy command.';}
};

// A small local search index keeps the whole collection usable offline.
const categories=[
 [url('size-guide'),'Size guide','fit size sizing chart measurements '+Object.keys(sizes).join(' ')+' inches cm'],
 [url('backless','pack=2'),'Build a bundle','duo pair 2-pack two pack savings free shipping'],
 [url('shipping'),'Shipping & returns','free exchange refund guarantee delivery returns us'],
 [url('backless')+'#faq','Care & FAQs','washing wash laundry faq'],
 [url('creators'),'Creators & affiliates','join tiktok collab'],
 [url('contact'),'Contact us','support help email']
];
const normalize=text=>text.toLowerCase().replace(/[-&]/g,' ').replace(/\s+/g,' ').trim();
function showResults(){
  const q=normalize($('#query').value);
  const color=Object.keys(shades).find(s=>q.includes(s.toLowerCase()))||'Black';
  const results=$('#results');
  results.replaceChildren();
  const fits=text=>q.split(' ').every(term=>normalize(text).includes(term));
  for (const id of Object.keys(products)){
    const tags=id==='backless'?'open low back slim straps thong dress evening':'high back short leg open bust bra jeans';
    if(!fits([products[id],tags,'shaping shapewear seamless bodysuits body',...Object.keys(shades)].join(' ')))continue;
    const a=document.createElement('a');
    a.href=url(id,'shade=')+color;
    a.className='item';
    const file=models[id][color]?.file||id+(color==='Black'?'-sm.webp':'-shades.webp');
    a.innerHTML='<img width="62" height="78" src="'+asset(file)+'" data-tone="'+color+'" alt="">'+
      '<span><b>'+products[id]+'</b>'+color+' · '+money(prices.single)+'</span>';
    results.append(a);
  }
  for(const [url,label,tags] of categories) {
    if(!fits(label+' '+tags))continue;
    const a=document.createElement('a');
    a.href=url;
    a.textContent=label;
    results.append(a);
  }
  if(!results.childElementCount)results.textContent='No matches. Try “backless”, “espresso” or “size”.';
}
$('#query').oninput=showResults;
$('#query').onkeydown=event=>{
  if(event.key==='Enter')$('#results a')?.click();
};
$$('[data-open="search-panel"]').forEach(b=>b.addEventListener('click',showResults));

// The campaign advances only on a deliberate click, swipe or arrow key.
function setupShowcase(shop){
  const scenes=$$('.scene');
  let active=0, startingPoint;
  const hero=$('.hero');
  function move(amount) {
    hero.classList.add('browsing');
    active=(active+scenes.length+amount)%scenes.length;
    scenes.forEach((s,i)=>s.hidden=i!==active);
    $('#look-count').textContent=String(active+1).padStart(2,'0');
    $('.scene-nav i').style.setProperty('--offset',active*100+'%');
  }
  $$('[data-move]').forEach(b=>b.onclick=()=>move(Number(b.dataset.move)));
  hero.addEventListener('keydown',e=>{
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
      const direction=e.key==='ArrowRight'?1:-1;
      $('[data-move="'+direction+'"]').focus({preventScroll:true});
      move(direction);
    }
  });
  hero.addEventListener('touchstart',e=>{startingPoint=e.touches.length===1?e.touches[0]:null;},{passive:true});
  hero.addEventListener('touchend',e=>{
    if(!startingPoint)return;
    const dx=e.changedTouches[0].clientX-startingPoint.clientX;
    const dy=e.changedTouches[0].clientY-startingPoint.clientY;
    if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5)move(-Math.sign(dx));
    startingPoint=null;
  });
  const cards=$$('[data-card]');
  const picks=Object.fromEntries(cards.map(c=>[c.dataset.card,'Black']));
  function setView(look){
    $$('[data-view]').forEach(b=>pressed(b,b.dataset.view===look));
    cards.forEach(card=>{
      card.classList.toggle('comparing',look==='compare');
      $('.compare-handle',card).hidden=look!=='compare';
      $('.portrait',card).hidden=look==='look';
      $('.styled',card).hidden=look==='cut';
    });
  }
  $$('[data-view]').forEach(b=>b.onclick=()=>setView(b.dataset.view));
  for (const card of cards){
    const id=card.dataset.card;
    const reveal=$('.compare-handle input',card);
    reveal.oninput=()=>{
      card.style.setProperty('--divide',reveal.value+'%');
      reveal.setAttribute('aria-valuetext',reveal.value+'% bodysuit, '+(100-reveal.value)+'% styled');
    };
    reveal.oninput();
    const img=$('.portrait img',card),original=img.srcset;
    const buttons=$$('[data-color]',card);
    for(const button of buttons)button.onclick=()=>{
      const shade=button.dataset.color;
      picks[id]=shade;
      buttons.forEach(b=>pressed(b,b===button));
      $('.minis span',card).textContent=shade;
      const model=models[id][shade];
      img.dataset.tone=model?'Black':shade;
      img.alt=model?.alt||products[id]+' in '+shade+' · AI illustration';
      if(!model && shade==='Black')img.srcset=original;
      else img.removeAttribute('srcset');
      img.src=asset((model?.file||(id+(shade==='Black'?'.webp':'-shades.webp'))));
      setView('cut');
    };
    $('[data-quick]',card).onclick=()=>shop(id,picks[id],1);
  }
  let pairId='backless';
  $$('[data-pair]').forEach(b=>b.onclick=()=>{
    pairId=b.dataset.pair;
    $$('[data-pair]').forEach(other=>pressed(other,other===b));
  });
  $('#build-set').onclick=()=>shop(pairId,picks[pairId],2);
  function updateLinks(){
    for(const card of cards){
      const id=card.dataset.card;
      $$('[data-detail]',card).forEach(a=>a.href=url(id,'shade=')+picks[id]+(selection?'&size='+selection:''));
      $('[data-quick]',card).innerHTML=$('[data-quick] svg',card).outerHTML+' Quick shop'+(selection?' · '+selection:'');
    }
  }
  $$('[data-color], [data-size], #apply').forEach(button=>button.addEventListener('click',updateLinks));
  $$('[data-preview]').forEach(b=>b.onclick=()=>{
    selection=b.dataset.preview;
    previewSize(selection);
    fitDisplay();
    updateLinks();
  });
  previewSize('2XL');
  updateLinks();
}

// Called from the existing size and shade selector. The Shopify catalog owns
// variant IDs, prices and availability. Liquid never trusts an external SKU.
function initCommerce(){
  const cfg=window.Curve;
  const add=$('.add'),bump=$('[data-bump]');
  if(!add)return;
  if(!cfg.live){
    add.disabled=false;
    add.textContent='Add to preview bag';
    const status = document.querySelector("[data-stock]");
    if(status)status.textContent='Preview only. This bag does not create an order or reserve stock.';
    return;
  }
  const other=()=>key==='backless'?'highback':'backless';
  const lines=()=>{
    const pick=idx=>$$('.color-group')[idx].querySelector('[aria-pressed=true]').dataset.shade;
    const wants=[[key,pick(0)]];
    if($('[name="pack"]:checked').value==='2')wants.push([key,pick(1)]);
    if(bump?.checked)wants.push([other(),$('[data-bump-color]').value]);
    return wants.map(([model,color])=>cfg.variants[model]?.find(v=>v.color===color&&v.size===selection));
  };
  const total=()=>($('[name="pack"]:checked').value==='2'?prices.pair:prices.single)+(bump?.checked?prices.single:0);
  const message=()=>{
    if(!cfg.live)return 'Preview only. Orders are closed.';
    if(cfg.currency!=='USD')return 'This offer is only available in USD.';
    if($('[name="pack"]:checked').value==='2'&&!cfg.pair)return 'The two-piece offer is not available yet.';
    if(!selection)return 'Select a size to check availability.';
    if(lines().some(v=>!v?.available||v.price!==prices.single))return 'Out of stock in this combination.';
    return '';
  };
  let busy=false;
  function refresh(){
    if(!cfg.live&&!bump)return;
    const note=message();
    $('#amount').textContent=money(total());
    const status=$('[data-stock]');
    if(status)status.textContent=note;
    add.disabled=busy||!!note;
  }
  if(cfg.live||bump){
    document.addEventListener('click',e=>{
      if(e.target.closest('[data-quick],[data-size],[data-shade],[data-fabric],#apply,#build-set'))refresh();
    });
    document.addEventListener('change',refresh);
    add.onclick=async()=>{
      if(message()||busy)return refresh();
      busy=true;refresh();
      const items=new Map();
      for(const {id} of lines())items.set(id,(items.get(id)||0)+1);
      try{
        const res=await fetch(cfg.add,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},
          body:JSON.stringify({items:[...items].map(([id,quantity])=>({id,quantity}))})});
        const data=await res.json();
        if(!res.ok)throw Error(data.description||'This selection is unavailable.');
        location.assign(cfg.cart);
      }catch(err){
        $('#error').textContent=err.message;
        busy=false;refresh();
      }
    };
  }
  refresh();
}
initCommerce();
if(window.Curve.tints){
  function tint(shade){
    if(shade)document.body.dataset.tint=shade;
  }
  tint($('.tone-label')?.textContent);
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-shade],[data-fabric],[data-color]');
    if(b)tint(b.dataset.shade||b.dataset.fabric||b.dataset.color);
  });
}

})();
