// allège un modèle : node optim_m.mjs nom[,nom] [draco|quant|tous]
import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS,EXTTextureWebP} from '@gltf-transform/extensions'; import {quantize,weld,simplifyPrimitive,prune,dedup,draco,reorder} from '@gltf-transform/functions'; import {MeshoptSimplifier,MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer'; import draco3d from 'draco3dgltf'; import sharp from 'sharp'; import fs from 'fs';
await MeshoptSimplifier.ready; await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.encoder':await draco3d.createEncoderModule(),'draco3d.decoder':await draco3d.createDecoderModule(),'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const R={Body_biais:[.80,.0006],Body_ourlets:[.75,.0006],Body_boucles:[.85,.0004],Body_bretelles:[.8,.0005],Body_bord_cru:[.8,.0005],Body_dentelle:[.3,.0008],Body_gousset:[.5,.0006]};
async function make(nom,mode){
  const d=await io.read(`m/${nom}.brut.glb`); await d.transform(weld()); const tri={};
  const nt=p=>p.getIndices().getCount()/3;
  for(const m of d.getRoot().listMeshes()) for(const p of m.listPrimitives()){const n=m.getName(),t=nt(p); let r=R[n]; if(n==='Body_maille') r=[Math.min(1,52000/t),.0006]; else if(n==='Corps') r=[.22,.0010]; else if(n.startsWith('Corps_')) r=[.35,.0010]; else if(n.startsWith('Dessous_bord')) r=[Math.min(.6,4500/t),.0008]; else if(n==='Body_bretelles') r=[Math.min(.8,4200/t),.0006]; else if(n.startsWith('Dessous_')) r=[Math.min(1,14000/t),.0008];
    if(r) simplifyPrimitive(p,{simplifier:MeshoptSimplifier,ratio:r[0],error:r[1],lockBorder:!n.startsWith('Dessous_')||n==='Dessous_short'}); tri[n]=nt(p);}
  await d.transform(prune({keepAttributes:true}),dedup());
  const LL=new Set(['biais_relief','biais_piqure','satin_relief','maille_fine']);
  for(const t of d.getRoot().listTextures()){const n=t.getName(); const c=n==='maille_relief'?[94,2048]:n==='peau_couleur'?[86,1024]:n==='peau_grain'?[88,512]:n==='maille_ton'?[88,1536]:n.startsWith('dentelle')?[86,1024]:n.startsWith('imprime')?[80,640]:n.startsWith('maille_')&&n!=='maille_fine'?[86,1536]:[92,512]; let im=sharp(t.getImage()); const md=await im.metadata(); if(md.width>c[1]) im=im.resize({width:c[1],kernel:'lanczos3'}); t.setImage(new Uint8Array(await im.webp(LL.has(n)?{nearLossless:true,quality:60,effort:6}:{quality:c[0],alphaQuality:90,effort:6,smartSubsample:true}).toBuffer())).setMimeType('image/webp');}
  d.createExtension(EXTTextureWebP).setRequired(true);
  if(mode==='draco') await d.transform(draco({method:'edgebreaker',quantizePosition:14,quantizeNormal:10,quantizeTexcoord:13,quantizeColor:8,quantizationVolume:'scene'})); else await d.transform(reorder({encoder:MeshoptEncoder,target:'size'}),quantize({quantizePosition:15,quantizeNormal:10,quantizeTexcoord:15,quantizeColor:8,quantizationVolume:'scene'}));
  const b=await io.writeBinary(d),out=mode==='draco'?`m/${nom}.glb`:`m/${nom}.apercu.glb`; fs.writeFileSync(out,b); const tx=d.getRoot().listTextures().map(t=>t.getName()+':'+Math.round(t.getImage().length/1024)); console.log(out,(b.length/1024).toFixed(0)+' Ko','triangles',Object.values(tri).reduce((a,b)=>a+b,0),JSON.stringify(tri)); if(mode==='draco')console.log('  textures Ko',tx.join(' '));
}
const md=process.argv[3]||'tous'; for(const n of process.argv[2].split(',')){ if(md!=='quant') await make(n,'draco'); if(md!=='draco') await make(n,'quant'); }
