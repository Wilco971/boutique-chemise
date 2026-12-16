import {build} from 'esbuild';
import assert from 'node:assert/strict';
import {readFileSync as read} from 'node:fs';
export async function scripts(source,write){
  const original=source('../public/form.js');
  const shaders=[...original.matchAll(/shader\(gl\.\w+_SHADER,\x60([\s\S]*?)\x60\);/g)].map(m=>m[1]);
  assert.equal(shaders.length,2);
  // RawShaderMaterial uses the same GLSL under WebGL 2 with ES 3 declarations.
  const vertex='precision highp float;\n'+shaders[0].replaceAll('attribute ','in ').replaceAll('varying ','out ');
  const fragment=shaders[1].replace('precision highp float;','precision highp float;\nout vec4 result;').replaceAll('varying ','in ').replaceAll('gl_FragColor','result');
  const three=source('src/three.mjs').replace('// SHARED_SURFACES',original.slice(original.indexOf('const {PI'),original.indexOf('function bind(model)')))
    .replace('vertexShader:VERTEX_SOURCE,fragmentShader:FRAGMENT_SOURCE,','glslVersion:"300 es",vertexShader:'+JSON.stringify(vertex)+',fragmentShader:'+JSON.stringify(fragment)+',');
  const file=await build({stdin:{contents:three,resolveDir:process.cwd()},bundle:true,format:'iife',minify:true,write:false,legalComments:'inline',target:'es2020'});
  const license=read('node_modules/three/LICENSE','utf8');
  write('assets/cs-shapes.js',original);
  write('assets/cs-three.js','/*\n'+license+'*/\n'+file.outputFiles[0].text.replace(/[ \t]+$/gm,'').replace(/^[ \t]+/gm,''));
  const helpers=`const cfg=window.Curve;
const asset=name=>cfg.assets[name];
const url=(slug,q='')=>cfg.links[slug]+(q?(cfg.links[slug].includes('?')?'&':'?')+q:'');
`;
  const store=source('../public/store.js')
    .replace('src="assets/${file}"','src="${asset(file)}"')
    .replace('href="${id}.html?shade=${colors[0]}"','href="${url(id,\'shade=\'+colors[0])}"')
    .replace('href="index.html#collection"','href="\'+url(\'index\')+\'#collection"')
    .replace("'backless.html?size='","url('backless','size=')")
    .replace(/(thumb|img)\.src='assets\/'\+(.+);/g,'$1.src=asset($2);')
    .replace(/(id|key)\+'\.html\?shade='/g,"url($1,'shade=')")
    .replace('src="assets/\'+file+\'"','src="\'+asset(file)+\'"')
    .replace(/'([a-z-]+)\.html(\?[^']*|#[^']*)?'/g,(_,name,rest='')=>"url('"+name+"'"+(rest.startsWith('?')?",'"+rest.slice(1)+"'":'')+")"+(rest.startsWith('#')?"+'"+rest+"'":''))
    .replace("  $('#shopmenu').open=false;","  if(id==='cart'&&cfg.live){location.assign(cfg.cart);return;}\n  $('#shopmenu').open=false;")
    .replace('drawSaved();\ndrawBag();','drawSaved();\nif(!cfg.live)drawBag();')
    .replace("  $('.add').onclick=()=>{","  if(!cfg.live) $('.add').onclick=()=>{")
    .replace("const bag=read('bag',","const bag=cfg.live?[]:read('bag',");
  const studio=source('../public/studio.js')
    .replace("poster.src='assets/'+prefix+tone.toLowerCase()+'-'+angle+'.webp';","poster.src=asset(prefix+tone.toLowerCase()+'-'+angle+'.webp');")
    .replace("model+'.html?'+params","url(model,params.toString())")
    .replace("script.src='form.js';","script.src=asset('cs-shapes.js');")
    .replace("script.onload=start;",`script.onload=()=>{
      if(!cfg.three)return start();
      const engine=document.createElement('script');
      engine.src=asset('cs-three.js');
      engine.onload=start;
      engine.onerror=start;
      document.head.append(engine);
    };`);
  for(const [name,code] of [['store',store+'\n'+source('src/commerce.js')],['studio',studio]]){
    assert(!code.includes('.html')&&!code.includes('assets/'),'Unconverted path in '+name);
    const js="(()=>{\n'use strict';\n"+helpers+code+'\n})();\n';
    new Function(js);
    write('assets/'+name+'.js',js);
  }
}
