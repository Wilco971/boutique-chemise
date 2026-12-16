// Produce all the static alternatives from the same mesh and camera as the viewer.
const {chromium}=require('playwright');
const {writeFileSync}=require('node:fs');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
 try{
   const p=await b.newPage();
   await p.goto((process.env.STORE_URL||'http://127.0.0.1:3000/')+'size-guide.html');
   await p.addScriptTag({url:'form.js'});
   await p.evaluate(()=>{
     const c=document.createElement('canvas');
     c.width=680;c.height=880;
     const render=createGarment(c);
     if(!render)throw Error('WebGL is required to generate the static illustrations.');
     window.drawPoster=(tone,angle)=>{
       render(...window.cutViews[angle],window.cutShades[tone]);
       return c.toDataURL('image/webp',.91).split(',')[1];
     };
   });
   for(const tone of ['Black','Cappuccino','Espresso']){
     for(let angle=0;angle<4;angle++){
       const data=await p.evaluate(([t,a])=>drawPoster(t,a),[tone,angle]);
       writeFileSync(`public/assets/form-${tone.toLowerCase()}-${angle}.webp`,Buffer.from(data,'base64'));
     }
   }
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1;});
