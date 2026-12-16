// A procedural, hollow garment. Shell and straps share attachment points.
// Native WebGL 1 keeps the model independent of framework and asset downloads.
window.createGarment=function(canvas){
  const gl=canvas.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:true,powerPreference:'low-power'});
  if(!gl)return null;
  const program=gl.createProgram();
  function shader(type,source){
    const sh=gl.createShader(type);
    gl.shaderSource(sh,source);
    gl.compileShader(sh);
    if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));
    gl.attachShader(program,sh);
    gl.deleteShader(sh);
  }
  shader(gl.VERTEX_SHADER,`
    attribute vec3 pos,normal;
    attribute vec2 edge;
    varying vec3 vNormal,local;
    varying vec2 trim;
    uniform vec3 camera;
    void main(){
      float a=camera.x,b=camera.y;
      mat3 yaw=mat3(cos(a),0.,-sin(a), 0.,1.,0., sin(a),0.,cos(a));
      mat3 pitch=mat3(1.,0.,0., 0.,cos(b),sin(b), 0.,-sin(b),cos(b));
      mat3 view=pitch*yaw;
      vNormal=view*normal;
      trim=edge; local=pos;
      vec3 p=view*(pos-vec3(0.,1.32,0.));
      gl_Position=vec4(p.x*0.852*camera.z,p.y*0.658*camera.z,-p.z*.35,1.-p.z*.065);
    }
  `);
  shader(gl.FRAGMENT_SHADER,`
    precision highp float;
    varying vec3 vNormal,local;
    varying vec2 trim;
    uniform vec3 textile;
    float noise(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
    void main(){
      vec3 n=normalize(vNormal);
      bool inner=n.z<0.;
      if(inner)n=-n;
      vec3 key=normalize(vec3(-.84,.85,.58));
      vec3 rim=normalize(vec3(.94,.48,-.35));
      float fres=pow(max(0.,1.-n.z),3.);
      float l=max(dot(n,key),0.);
      float r=max(dot(n,rim),0.);
      float y=local.y;
      float grain=noise(gl_FragCoord.xy)-.5;
      float trimDist=trim.x;
      float piping=1.-smoothstep(.012,.019,trimDist);
      float welt=exp(-pow(abs(trimDist-.021)*220.,2.));
      float thread=exp(-pow(abs(trimDist-.013)*460.,2.))*sin((y+local.x+local.z)*480.);
      float ribs=sin(local.x*271.+local.z*108.+y*4.);
      float knit=sin(y*430.+ribs)*.01;
      float shininess=pow(max(0.,dot(n,normalize(vec3(-.51,.49,1.)))),8.);
      float darkband=smoothstep(.71,.74,y)*(1.-smoothstep(1.43,1.47,y));
      vec3 color=textile*(.64+.50*l+.2*r-.06*darkband+.05*piping-.19*welt+thread*.095);
      color+=vec3(.11,.09,.078)*shininess+vec3(.26,.205,.168)*(pow(r,2.)+.40*fres);
      color+=grain*.056+knit+.009*ribs*darkband*.62;
      color+=.035*exp(-pow(abs(trimDist-.007)*185.,2.));
      if(inner)color=color*.53+textile*.04;
      gl_FragColor=vec4(color,1.);
    }
  `);
  gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error('WebGL program unavailable');
  gl.useProgram(program);
  const {PI,sin,cos,abs,exp,min,max,hypot}=Math;
  const vertices=[],indices=[];
  const gaussian=x=>exp(-x*x);
  const smooth=x=>{x=max(0,min(1,x));return x*x*(3-2*x);};
  const delta=(a,b)=>a.map((v,i)=>v-b[i]);
  const unit=(a,b,c)=>{const len=hypot(a,b,c)||1;return [a/len,b/len,c/len];};
  const cross=([x,y,z],[a,b,c])=>unit(y*c-z*b,z*a-x*c,x*b-y*a);
  function patch(cols,rows,surface,flip=false){
    const base=vertices.length/8;
    // Cache the grid once. Central differences reuse adjacent vertices.
    const grid=Array.from({length:rows+1},(_,j)=>
      Array.from({length:cols+1},(_,i)=>surface(i/cols,j/rows)));
    for(let j=0;j<=rows;j++){
      const row=grid[j];
      for(let i=0;i<=cols;i++){
        const a=row[i];
        const du=delta(row[min(cols,i+1)],row[max(0,i-1)]);
        const dv=delta(grid[min(rows,j+1)][i],grid[max(0,j-1)][i]);
        const normal=flip?cross(dv,du):cross(du,dv);
        vertices.push(...a.slice(0,3),...normal,a[3],a[4]||0);
        const id=base+j*(cols+1)+i,next=id+cols+1;
        if(i<cols&&j<rows)indices.push(id,id+1,next,next,next+1,id+1);
      }
    }
  }
  const front=PI*.23,rear=PI*.79;
  function shell(a,v){
    const arc=abs(a),s=abs(sin(a)),c=cos(a);
    const top=arc<front ? 1.86+.25*(arc/front)**2.4 :
      arc>rear ? 1.04+.83*((PI-arc)/(PI-rear))**2.5 :
      1.58+.53*(1-sin((arc-front)/(rear-front)*PI))**2*(1-.45*(arc-front)/(rear-front));
    // Both edges meet over a short flat bridge under the suit.
    const rise=(max(0,s-.08)/(.215+.38*smooth(c*1.5)))**1.95;
    const hem=.025+.597*(1-exp(-rise));
    const t=.5-.5*cos(PI*v);
    const y=hem+(top-hem)*t;
    const edge=min(y-hem,top-y);
    const seam=.006*gaussian((edge-.008)/.009)-.0025*gaussian((edge-.024)/.005);
    const hips=gaussian((y-.53)/.39),chest=gaussian((y-1.83)/.44);
    const side=.512+.235*hips+.146*chest+.014*gaussian((y-.87)/.22);
    const x=(side+seam)*sin(a);
    const drop=smooth((y-.025)/.43)**.246;
    const bust=.16*gaussian((abs(x)-.298)/.295)*gaussian((y-1.812)/.232);
    const under=-.013*gaussian((y-1.55)/.069);
    const back=.095*gaussian((y-.59)/.34);
    const depth=seam+.39+.09*hips+.04*chest+(c>0?bust+under:back);
    const z=c*depth*drop+.055*chest-.058*hips;
    return [x,y,z,edge,t];
  }
  patch(200,100,(u,v)=>shell((2*u-1)*PI,v));
  for (const sign of [-1,1]){
    const f=shell(sign*front,1),r=shell(sign*rear,1);
    patch(10,80,(u,v)=>{
      const t=.5-.5*cos(v*PI);
      const x=f[0]+(r[0]-f[0])*t+sign*.026*sin(v*PI)+(u-.5)*.043;
      const y=f[1]+(r[1]-f[1])*t+.59*sin(v*PI)-.052;
      const z=f[2]+(r[2]-f[2])*t-.022*sin(v*PI);
      return [x,y,z,min(u,1-u)*.043,v];
    });
  }
  const buf=gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER,buf);
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW);
  for(const [name,n,offset] of [['pos',3,0],['normal',3,12],['edge',2,24]]){
    const i=gl.getAttribLocation(program,name);
    gl.enableVertexAttribArray(i);
    gl.vertexAttribPointer(i,n,gl.FLOAT,false,32,offset);
  }
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(indices),gl.STATIC_DRAW);
  const camera=gl.getUniformLocation(program,'camera'),fabric=gl.getUniformLocation(program,'textile');
  gl.enable(gl.DEPTH_TEST);
  return function render(angle,pitch,zoom,tone){
    gl.viewport(0,0,canvas.width,canvas.height);
    gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.uniform3f(camera,angle,pitch,zoom);
    gl.uniform3fv(fabric,tone);
    gl.drawElements(gl.TRIANGLES,indices.length,gl.UNSIGNED_SHORT,0);
  };
};
window.cutViews=[[-.36,.095,1.02],[1.08,.08,1.07],[Math.PI-.27,.13,1.04],[Math.PI+.69,.21,1.075]];
window.cutShades={Black:[.106,.094,.093],Espresso:[.35,.17,.114],Cappuccino:[.75,.48,.335]};
