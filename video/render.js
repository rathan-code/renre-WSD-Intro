const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async()=>{
  const FPS=30, DUR=38.5, N=Math.round(FPS*DUR);
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1920,height:1080}});
  await p.goto('file://'+__dirname+'/index.html'); await p.evaluate(()=>document.fonts.ready);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','out/video-noaudio.mp4']);
  ff.stderr.on('data',d=>process.stderr.write(d));
  const t0=Date.now();
  for(let i=0;i<N;i++){await p.evaluate(t=>seek(t),i/FPS);
    const buf=await p.screenshot({type:'jpeg',quality:94});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%150===0) console.log(`frame ${i}/${N} ${((Date.now()-t0)/1000).toFixed(0)}s`);}
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done',((Date.now()-t0)/1000).toFixed(0)+'s');
})();
