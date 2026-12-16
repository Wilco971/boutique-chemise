'use strict';
const $ = (s,root=document)=>root.querySelector(s);
const $$ = (s,root=document)=>[...root.querySelectorAll(s)];
const {prices,products,shades,sizes,models}=JSON.parse($('#catalog').textContent);
const key=document.body.dataset.page;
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
const bag=read('bag',a=>a && has(products,a.id) && has(sizes,a.size) && !sizes[a.size].guideOnly &&
  Array.isArray(a.colors) && [1,2].includes(a.colors.length) && a.colors.every(c=>has(shades,c)) &&
  Number.isSafeInteger(a.qty) && a.qty>0 && a.qty<=99);

function pressed(button,state) {button.setAttribute('aria-pressed',String(state));}
function openDrawer(id) {
  $('#shopmenu').open=false;
  const current=$('dialog[open]');
  if(current && current.id!==id)current.close();
  const next=document.getElementById(id);
  next.showModal();
  next.scrollTop=0;
  if(id==='search-panel')$('#query').focus();
}
$$('[data-open]').forEach(b=>b.onclick=()=>openDrawer(b.dataset.open));
$$('dialog').forEach(d=>{
  $('[data-close]',d).onclick=()=>d.close();
  d.addEventListener('click',e=>{
    if(e.target===d && e.clientX<d.getBoundingClientRect().left)d.close();
  });
});
document.addEventListener('click',e=>{
  if(!e.target.closest('#shopmenu'))$('#shopmenu').open=false;
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('#shopmenu').open=false;});

function item(id,details,colors=['Black']) {
  const pictures=colors.map(shade=>{
    const model=models[id][shade];
    const file=model?.file||(id+(shade==='Black'?'-sm.webp':'-shades.webp'));
    return `<img src="assets/${file}" alt="${shade}" data-tone="${shade}" width="78" height="98">`;
  }).join('');
  return `<article class="item"><div class="mini-photos">${pictures}</div><div><a href="${id}.html?shade=${colors[0]}"><b>${products[id]}</b></a>${details}</div></article>`;
}
const keepShopping='<a class="btn" href="index.html#collection">Shop bodysuits</a>';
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
  $('#count').textContent=count||'';
  $('.bag').setAttribute('aria-label','Shopping bag, '+count+' items');
  $('#items').innerHTML=count?html+`<div class="row"><strong>Subtotal</strong><strong>${money(total)}</strong></div>
    <p>${total>=prices.freeShipping?'Your bag qualifies for free U.S. shipping.':money(prices.freeShipping-total)+' away from free U.S. shipping.'}</p>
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
drawBag();

let unit='in', selection='',suggestion='';
const form=$('#finder');
const rangeRow=size=>$(`[data-row="${size}"]`);
const fields=['waist','hip'];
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
      if(sizes[s].guideOnly)text=s+' is a reference size and isn’t offered at launch.';
      else{
        text='Start with '+s+'. '+(matches[0]!==matches[1]?'We used the larger of your two sizes. ':'')+'Check the bust range before choosing.';
        suggestion=s;
        $('#apply').hidden=false;
        $('#apply').textContent=$('.buy')?'Select '+s:'Shop the backless in '+s;
      }
    }
    $('#advice').textContent=text;
  };
  $('#apply').onclick=()=>{
    if(!$('.buy')){location.href='backless.html?size='+suggestion+'#buy';return;}
    selection=suggestion;
    fitDisplay();
    $(`[data-size="${selection}"]`).focus();
  };
}

if($('.buy')){
  const params=new URLSearchParams(location.search);
  const frames=$$('.frame'),slides=$$('[data-slide]');
  let current=0;
  function show(i) {
    current=(i+frames.length)%frames.length;
    frames.forEach((f,j)=>{f.hidden=j!==current;pressed(slides[j],j===current);});
  }
  slides.forEach((b,i)=>b.onclick=()=>show(i));
  $$('[data-step]').forEach(b=>b.onclick=()=>show(current+Number(b.dataset.step)));
  let x=0,y=0;
  $('.stage').addEventListener('touchstart',e=>{x=e.touches[0].clientX;y=e.touches[0].clientY;},{passive:true});
  $('.stage').addEventListener('touchend',e=>{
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
    const figure=$('.main-shot'),img=$('img',figure);
    const model=models[key][name];
    $('figcaption',figure).textContent=model?
      'Model wears size '+model.size+' · '+model.height+' · Bust / waist / hip '+model.measurements+' in':
      name+' · AI illustration · Final fit may vary';
    if(model){
      img.removeAttribute('srcset');
      img.src='assets/'+model.file;
      img.style.objectPosition='center';
      img.alt=model.alt;
      show(0);
      return;
    }
    if(!img.dataset.original)img.dataset.original=img.srcset;
    if(name==='Black'){
      img.srcset=img.dataset.original;
      img.src='assets/'+key+'.webp';
    }else{
      img.removeAttribute('srcset');
      img.src='assets/'+key+'-shades.webp';
    }
    img.style.objectPosition=name==='Espresso'?'left center':name==='Black'?'center':'right center';
    img.alt=products[key]+' in '+name+' · AI illustration';
    show(0);
  }
  groups.forEach((g,i)=>$$('[data-shade]',g).forEach(b=>b.onclick=()=>chooseShade(i,b.dataset.shade)));
  const pair=$('[name=pack][value="2"]');
  function packChanged(){
    $('#other').hidden=!pair.checked;
    $('#amount').textContent=money(pair.checked?prices.pair:prices.single);
    if(!pair.checked)chooseShade(0,colors[0]);
  }
  $$('[name=pack]').forEach(r=>r.onchange=packChanged);
  if(params.get('pack')==='2')pair.checked=true;
  packChanged();
  if(has(shades,params.get('shade')))chooseShade(0,params.get('shade'));
  $$('[data-size]').forEach(b=>b.onclick=()=>{selection=b.dataset.size;fitDisplay();});
  const initial=params.get('size');
  if(has(sizes,initial)&&!sizes[initial].guideOnly){selection=initial;fitDisplay();}
  $('.add').onclick=()=>{
    if(!selection){$('#error').textContent='Choose your size before adding to your bag.';$('[data-size]').focus();return;}
    const choice=colors.slice(0,pair.checked?2:1);
    const match=bag.find(a=>a.id===key && a.size===selection && a.colors.join()===choice.join() && a.qty<99);
    if(match)match.qty++;
    else bag.push({id:key,size:selection,colors:choice,qty:1});
    updateBag();
    openDrawer('cart');
  };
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
 ['size-guide.html','Size guide','fit size sizing chart measurements XL 2XL 3XL 4XL inches cm'],
 ['backless.html?pack=2','Build a bundle','duo pair 2-pack two pack savings free shipping'],
 ['shipping.html','Shipping & returns','free exchange refund guarantee delivery returns us'],
 ['backless.html#faq','Care & FAQs','washing wash laundry faq'],
 ['creators.html','Creators & affiliates','join tiktok collab'],
 ['contact.html','Contact us','support help email']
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
    a.href=id+'.html?shade='+color;
    a.className='item';
    const file=models[id][color]?.file||id+(color==='Black'?'-sm.webp':'-shades.webp');
    a.innerHTML='<img width="62" height="78" src="assets/'+file+'" data-tone="'+color+'" alt="">'+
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
