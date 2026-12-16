// Called from the existing size and shade selector. The Shopify catalog owns
// variant IDs, prices and availability. Liquid never trusts an external SKU.
function initCommerce(){
  const cfg=window.Curve;
  const add=$('.add'),bump=$('[data-bump]');
  if(!add)return;
  if(!cfg.live&&!bump)add.disabled=false;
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
