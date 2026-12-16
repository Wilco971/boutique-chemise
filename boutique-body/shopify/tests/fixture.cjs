// Local Liquid render for comparison only. No account, payment or network calls.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {Liquid}=require('liquidjs');
const dir=path.resolve(__dirname,'..');
const theme=process.env.CS_THEME?path.resolve(process.env.CS_THEME):path.join(dir,'theme');
const source=path.resolve(dir,'../public');
const get=file=>fs.readFileSync(path.resolve(theme,file),'utf8');
const read=f=>JSON.parse(get(f));
const defaults=read('config/settings_data.json').current;
const handles={'size-guide':'size-guide',story:'story',contact:'contact',creators:'creators',privacy:'privacy-policy',terms:'terms-of-service',shipping:'shipping-and-returns',cookies:'cookie-policy'};
const pages=Object.fromEntries(Object.values(handles).map(handle=>[handle,{handle,url:'/pages/'+handle,content:''}]));
const models=['backless','highback'];
const styles=['index',...models,...Object.keys(handles)];
const links=Object.fromEntries(styles.map(s=>[s,s==='index'?'/':models.includes(s)?'/products/'+s:pages[handles[s]].url]));
const mockProducts=()=>Object.fromEntries(models.map((handle,i)=>[handle,{handle,url:links[handle],title:'The '+(i?'High-Back':'Backless')+' Bodysuit',
  variants:['Black','Espresso','Cappuccino'].flatMap((option1,j)=>['XS','S','M','L','XL','2XL','3XL','4XL','5XL'].map((option2,k)=>({option1,option2,id:1000+100*i+10*j+k,price:3999,available:true})))
}]));
async function render(slug,mode='preview'){
  const settings={...defaults};
  if(mode==='extras')settings.show_offer=true;
  if(mode==='live'||mode==='sold'){
    Object.assign(settings,{prelaunch:false,show_offer:true,pair_ready:true,tints:true});
  }
  const all_products=mode==='draft'?{}:mockProducts();
  if(mode==='sold')for(const p of Object.values(all_products))p.variants.forEach(v=>v.available=false);
  const suffix=mode==='draft'&&slug!=='index'?slug:'';
  const name=suffix?'index':models.includes(slug)?'product':handles[slug]?'page':slug;
  const globals={routes:{root_url:'/',cart_url:'/cart',cart_add_url:'/cart/add'},pages:mode==='draft'?{}:pages,all_products,settings,
    cart:{item_count:0,currency:{iso_code:'USD'}},shop:{enabled_payment_types:[]},template:{name,suffix},product:mode==='draft'?null:all_products[slug],
    page:pages[handles[slug]],page_title:slug,page_description:'Local Liquid QA',canonical_url:links[slug],content_for_header:''};
  const engine=new Liquid({root:path.resolve(theme,'snippets'),extname:'.liquid',globals,strictFilters:true});
  engine.registerFilter('money',c=>'$'+(c/100).toFixed(2));
  engine.registerFilter('money_with_currency',c=>'$'+(c/100).toFixed(2)+' USD');
  engine.registerFilter('asset_url',name=>'/cdn/'+name);
  engine.registerFilter('stylesheet_tag',url=>'<link rel="stylesheet" href="'+url+'">');
  engine.registerFilter('preload_tag',url=>'<link rel="preload" href="'+url+'" as="font" type="font/woff2" crossorigin>');
  engine.registerFilter('structured_data',v=>JSON.stringify({name:v.title}));
  const template=read('templates/'+name+(suffix?'.'+suffix:'')+'.json');
  const section=template.sections[template.order[0]].type;
  const code=get('sections/'+section+'.liquid').split('{% schema %}')[0];
  const body=await engine.parseAndRender(code);
  const result=await engine.parseAndRender(get('layout/theme.liquid'),{content_for_layout:'<div class="shopify-section">'+body+'</div>'});
  JSON.parse(result.match(/id="cs-config">([\s\S]*?)<\/script>/)[1]);
  return result;
}
async function start(){
  const server=http.createServer(async(req,res)=>{
    try{
      const u=new URL(req.url,'http://127.0.0.1');
      const name=u.pathname.split('/').pop();
      if(req.method!=='GET'||name.includes('..')){res.writeHead(405);res.end();return;}
      if(u.pathname==='/favicon.ico'){res.writeHead(204);res.end();return;}
      if(u.pathname.startsWith('/static/')||u.pathname.startsWith('/cdn/')){
        const folder=u.pathname.startsWith('/static/')?path.join(source,u.pathname.includes('/assets/')?'assets':''):path.join(theme,'assets');
        const types={html:'text/html; charset=utf-8',js:'application/javascript',css:'text/css',svg:'image/svg+xml',webp:'image/webp',woff2:'font/woff2'};
        const data=fs.readFileSync(path.join(folder,name));
        res.writeHead(200,{'Content-Type':types[name.split('.').pop()]});res.end(data);return;
      }
      const slug=u.searchParams.get('view')||styles.find(k=>links[k]===u.pathname)||(u.pathname==='/cart'?'cart':null);
      if(!slug){res.writeHead(404);res.end('Page missing');return;}
      const page=await render(slug,u.searchParams.get('view')?'draft':u.searchParams.get('mode'));
      res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});res.end(page);
    }catch(e){console.error(e.message.slice(0,800));res.writeHead(500);res.end('Liquid error');}
  });
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  return {server,base:'http://127.0.0.1:'+server.address().port};
}
module.exports={start,styles,links,render};
if(require.main===module)(async()=>{for(const slug of styles)console.log(slug,(await render(slug)).length)})().catch(err=>{console.error(err.message.slice(0,1000));process.exitCode=1;});
