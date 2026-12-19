// allège le GLB : soudure, simplification par pièce, textures WebP, géométrie Draco ou Meshopt
import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS,EXTTextureWebP} from '@gltf-transform/extensions'; import {quantize,weld,simplifyPrimitive,prune,dedup,draco,meshopt,textureCompress,reorder} from '@gltf-transform/functions'; import {MeshoptSimplifier,MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer'; import draco3d from 'draco3dgltf'; import sharp from 'sharp'; import fs from 'fs';
await MeshoptSimplifier.ready; await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.encoder':await draco3d.createEncoderModule(),'draco3d.decoder':await draco3d.createDecoderModule(),'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const R={Body_maille:[.26,.0006],Corps:[.22,.0010],Body_biais:[.80,.0006],Body_ourlets:[.75,.0006],Body_boucles:[.85,.0004],Body_bretelles:[.8,.0005]};
async function make(mode,out){
  const d=await io.read('brut.glb'); await d.transform(weld());
  const tri={}; for(const m of d.getRoot().listMeshes()) for(const p of m.listPrimitives()){const r=R[m.getName()]; if(r) simplifyPrimitive(p,{simplifier:MeshoptSimplifier,ratio:r[0],error:r[1],lockBorder:true}); tri[m.getName()]=p.getIndices().getCount()/3;}
  await d.transform(prune({keepAttributes:true}),dedup());
  const q={maille_relief:[96,2048],peau_couleur:[88,2048],peau_occlusion:[86,1024],maille_occlusion:[88,1024]}; const LL=new Set(['peau_grain','biais_relief','biais_piqure','satin_relief','maille_fine']);
  for(const t of d.getRoot().listTextures()){const n=t.getName(); const c=q[n]||(n.startsWith('maille_')&&!n.includes('fine')?[86,1536]:[92,512]); let im=sharp(t.getImage()); const md=await im.metadata(); if(md.width>c[1]) im=im.resize({width:c[1],kernel:'lanczos3'}); t.setImage(new Uint8Array(await im.webp(LL.has(n)?{nearLossless:true,quality:60,effort:6}:{quality:c[0],effort:6,smartSubsample:true}).toBuffer())).setMimeType('image/webp');}
  d.createExtension(EXTTextureWebP).setRequired(true);
  if(mode==='draco') await d.transform(draco({method:'edgebreaker',quantizePosition:14,quantizeNormal:10,quantizeTexcoord:13,quantizeColor:8,quantizationVolume:'scene'})); else if(mode==='quant') await d.transform(reorder({encoder:MeshoptEncoder,target:'size'}),quantize({quantizePosition:15,quantizeNormal:10,quantizeTexcoord:15,quantizeColor:8,quantizationVolume:'scene'}));
  const b=await io.writeBinary(d); fs.writeFileSync(out,b); const tx=d.getRoot().listTextures().map(t=>t.getName()+':'+Math.round(t.getImage().length/1024)); console.log(out,(b.length/1024).toFixed(0)+' Ko','triangles',Object.values(tri).reduce((a,b)=>a+b,0),JSON.stringify(tri)); console.log('  textures Ko',tx.join(' '));
}
const todo=process.argv[2]||'tous'; if(todo!=='apercu') await make('draco','hero-draco.glb'); await make('quant','hero-apercu.glb');
