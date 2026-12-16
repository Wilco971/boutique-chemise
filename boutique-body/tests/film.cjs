// Standalone preview for the review team. The storefront never loads the film.
const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const {once}=require('node:events');
const base=process.env.STORE_URL||'http://127.0.0.1:3000/';
const fps=24,total=8*fps;
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
  try {
    const p=await browser.newPage();
    await p.goto(base+'size-guide.html');
    await p.addScriptTag({url:'form.js'});
    await p.evaluate(async()=>{
      const make=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
      const canvas=make(1080,1080),ctx=canvas.getContext('2d',{alpha:false});
      const layer=make(510,660),render=createGarment(layer);
      const logo=new Image();
      const svg=await (await fetch('assets/lettering.svg')).text();
      logo.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg.replace('#fffdf9','#311f19'));
      await Promise.all([logo.decode(),document.fonts.load('italic 56px Bask'),document.fonts.load('550 25px DM')]);
      const ink='#311f19';
      const text=(s,x,y,font,space=0)=>{
        ctx.fillStyle=ink;
        ctx.textAlign='center';
        ctx.letterSpacing=space+'px';
        ctx.font=font;
        ctx.fillText(s,x,y);
      };
      const rule=(x,y,w,h)=>{
        ctx.fillStyle='#653a2b55';
        ctx.fillRect(x,y,w,h);
      };
      window.frameAt=t=>{
        const turn=2*Math.PI*t;
        const bg=ctx.createRadialGradient(530,465,40,530,465,820);
        bg.addColorStop(0,'#f9e6d6');bg.addColorStop(.55,'#eed5c1');bg.addColorStop(1,'#d7b79e');
        ctx.fillStyle=bg;
        ctx.fillRect(0,0,1080,1080);
        ctx.drawImage(logo,282,57,516,56);
        rule(60,163,960,1);
        rule(540,235,1,527);
        const yaw=turn-.27-Math.sin(turn*2)*.145;
        const shade=(1-Math.cos(turn))/2;
        const fabric=cutShades.Espresso.map((v,i)=>v+(cutShades.Cappuccino[i]-v)*shade);
        for(const [model,name,x] of [['backless','Backless',295],['highback','High back',785]]){
          ctx.save();
          ctx.translate(x,811);
          ctx.scale(1,.107);
          const shadow=ctx.createRadialGradient(0,0,0,0,0,163);
          shadow.addColorStop(0,'#41211340');shadow.addColorStop(1,'#41211300');
          ctx.fillStyle=shadow;
          ctx.fillRect(-163,-163,326,326);
          ctx.restore();
          render(yaw,.09+.045*Math.sin(turn),1.04,fabric,model);
          ctx.drawImage(layer,x-255,175);
          text(name,x,904,'italic 56px Bask',-1.6);
        }
        rule(60,954,960,1);
        text('360°   ·   DESIGN ILLUSTRATIONS   ·   FINAL FIT MAY VARY',540,1024,'550 20px DM',3);
        return canvas.toDataURL('image/jpeg',.965).split(',')[1];
      };
    });
    const output=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),
      '-vcodec','mjpeg','-i','-','-an','-vcodec','libx264','-threads','2','-crf','17','-preset','medium',
      '-pix_fmt','yuv420p','-movflags','+faststart','controle/CurveSonnet-360.mp4'],{stdio:['pipe','ignore','inherit']});
    const result=once(output,'close');
    try{
      for(let i=0;i<total;i++){
        const frame=await p.evaluate(t=>frameAt(t),i/total);
        if(!output.stdin.write(Buffer.from(frame,'base64')))await once(output.stdin,'drain');
        if(!(i%fps))console.log('Frame '+i+' / '+total);
      }
    }finally{output.stdin.end();}
    if((await result)[0]!==0)throw Error('Failed to encode the preview.');
  }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
