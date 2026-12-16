// Reuse the exact same parametric surfaces, lights, material and camera as
// the WebGL 1 renderer. The builder injects the shared functions and shaders.
import {WebGLRenderer,Scene,Camera,Mesh,BufferGeometry,InterleavedBuffer,InterleavedBufferAttribute,RawShaderMaterial,Vector3,DoubleSide} from 'three';
const legacy=window.createGarment;
window.createGarment=canvas=>{
  const options={alpha:true,antialias:true,premultipliedAlpha:true,powerPreference:'low-power'};
  const context=canvas.getContext('webgl2',options);
  if(!context)return legacy(canvas);
  const renderer=new WebGLRenderer({canvas,context,...options});
  const scene=new Scene(),camera=new Camera();
  // SHARED_SURFACES
  const uniforms={camera:{value:new Vector3()},textile:{value:new Vector3()},shortCut:{value:0}};
  const material=new RawShaderMaterial({
    vertexShader:VERTEX_SOURCE,fragmentShader:FRAGMENT_SOURCE,
    uniforms,side:DoubleSide
  });
  const piece=new Mesh(new BufferGeometry(),material);
  piece.frustumCulled=false;
  scene.add(piece);
  canvas.dataset.renderer='three';
  return function(angle,pitch,zoom,tone,model='backless'){
    if(!meshes.has(model)){
      vertices=[];indices=[];
      makers[model]();
      const mesh=new BufferGeometry();
      const data=new InterleavedBuffer(new Float32Array(vertices),8);
      for(const [name,n,start] of [['pos',3,0],['normal',3,3],['edge',2,6]]){
        mesh.setAttribute(name,new InterleavedBufferAttribute(data,n,start));
      }
      mesh.setIndex(indices);
      meshes.set(model,mesh);
      vertices=[];indices=[];
    }
    piece.geometry=meshes.get(model);
    uniforms.camera.value.set(angle,pitch,zoom);
    uniforms.textile.value.fromArray(tone);
    uniforms.shortCut.value=model==='highback'?1:0;
    renderer.render(scene,camera);
  };
};
