(()=>{
'use strict';
const pop=document.getElementById('cs-pop');
if(!pop)return;
const KEY='cs.pop.v1';
const get=()=>{try{return localStorage.getItem(KEY);}catch{return null;}};
const set=v=>{try{if(v===null)localStorage.removeItem(KEY);else localStorage.setItem(KEY,v);}catch{}};
const formView=pop.querySelector('[data-cs-pop-view="form"]');
const thanksView=pop.querySelector('[data-cs-pop-view="thanks"]');
const form=document.getElementById('cs-pop-form');
const posted=!!pop.querySelector('[data-cs-pop-posted]');
const failed=!!pop.querySelector('.cs-pop__error');
function show(view){
  if(view==='thanks'){formView.hidden=true;thanksView.hidden=false;}
  if(!pop.open){try{pop.showModal();}catch(err){}}
}
function tryShow(retried){
  if(pop.open)return;
  if(document.querySelector('dialog[open]')){if(!retried)setTimeout(()=>tryShow(true),3500);return;}
  show('form');
}
pop.addEventListener('click',e=>{
  if(e.target!==pop)return;
  const r=pop.getBoundingClientRect();
  if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)pop.close();
});
pop.addEventListener('close',()=>{if(get()!=='done')set('dismissed');});
pop.querySelectorAll('[data-cs-pop-dismiss]').forEach(b=>b.addEventListener('click',()=>{if(get()!=='done')set('dismissed');pop.close();}));
const tags=pop.querySelector('[data-cs-pop-tags]');
pop.querySelectorAll('input[name="cs-pref"]').forEach(r=>r.addEventListener('change',()=>{if(tags)tags.value='newsletter, '+r.value;}));
if(form)form.addEventListener('submit',()=>set('pending'));
const force=new URLSearchParams(location.search).has('cs_pop');
const state=force?null:get();
if(state==='pending'){
  if(posted){set('done');show('thanks');}
  else if(failed){show('form');}
  else set(null);
}else if(state!=='done'&&state!=='dismissed'){
  setTimeout(()=>tryShow(false),force?0:2600);
}
})();
