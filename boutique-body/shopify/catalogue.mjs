import {writeFileSync} from 'node:fs';
import {prices,products,sizes,shades,brand} from '../src/catalog.mjs';
import assert from 'node:assert/strict';
const save=(name,text)=>writeFileSync(new URL('catalogue/'+name,import.meta.url),text);
const fields=['Handle','Title','Body (HTML)','Vendor','Type','Published','Option1 Name','Option1 Value','Option2 Name','Option2 Value','Variant SKU','Variant Inventory Tracker','Variant Inventory Qty','Variant Inventory Policy','Variant Fulfillment Service','Variant Price','Variant Compare At Price','Variant Requires Shipping','Variant Taxable','Status'];
const rows=[],skuSet=new Set();
for(const [handle,p] of Object.entries(products)){
  let first=true;
  for(const color of Object.keys(shades))for(const size of Object.keys(sizes)){
    const sku=[handle.toUpperCase(),color.toUpperCase(),size].join('-');
    assert(!skuSet.has(sku));
    skuSet.add(sku);
    rows.push([handle,...(first?[p.name,'<p>'+p.description+'</p><p>'+p.line+'</p>',brand,'Bodysuit','FALSE']:['','','','','']),
      'Color',color,'Size',size,sku,'shopify',0,'deny','manual',(prices.single/100).toFixed(2),(prices.compare/100).toFixed(2),'TRUE','TRUE',first?'draft':'']);
    first=false;
  }
}
assert.equal(skuSet.size,54);
const csv=[fields,...rows].map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\n')+'\n';
save('launch-shopify.csv',csv);
save('measurements-us.json',JSON.stringify(sizes,null,2)+'\n');
console.log(skuSet.size+' SKUs · draft · no overselling');
