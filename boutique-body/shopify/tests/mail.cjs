const {Liquid}=require('liquidjs');
const assert=require('node:assert/strict');
const fs=require('node:fs');
(async()=>{
  const engine=new Liquid({strictFilters:true});
  engine.registerFilter('money',v=>'$'+(v/100).toFixed(2));
  engine.registerFilter('money_with_currency',v=>'$'+(v/100).toFixed(2)+' USD');
  engine.registerFilter('format_address',v=>v.city);
  const line={title:'Backless',quantity:2,variant:{title:'Espresso / 2XL'},final_line_price:6999};
  const data={shop:{},customer:{first_name:'A & B'},order_name:'#TEST',subtotal_line_items:[line],subtotal_price:6999,total_price:6999,tax_price:0,shipping_price:0,requires_shipping:true,has_pending_payment:true,
    fulfillment:{fulfillment_line_items:[{line_item:line,quantity:1}],tracking_numbers:['TEST1','TEST2'],tracking_urls:['https://example.test/1','https://example.test/2']}};
  for(const name of ['order','shipping']){
    const t=fs.readFileSync('notifications/'+name+'-confirmation.liquid','utf8');
    const text=await engine.parseAndRender(t,data);
    assert(text.includes('Espresso / 2XL'));
    assert(text.includes('A &amp; B'));
    assert(text.includes('60-Day Fit Guarantee'));
    if(name==='shipping'){
      assert(text.includes('href="https://example.test/2"'));
      assert(text.includes('× 1'));
    }else{
      assert(text.includes('$69.99 USD'));
      assert(text.includes('Payment is pending'));
    }
  }
  console.log('2 notification templates rendered locally, no messages sent');
})().catch(err=>{console.error(err);process.exitCode=1;});
