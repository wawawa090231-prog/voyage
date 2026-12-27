// 用法：python3 小單.py && node 小單輸出.js　→ 小單版.pdf / .png、調代課動畫.mp4
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),path=require('path'),{execFileSync}=require('child_process');
const here=f=>path.join(__dirname,f),url=f=>require('url').pathToFileURL(here(f)).href;
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'slip-')),b=await chromium.launch();
let p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});await p.goto(url('小單版.html'));
await p.screenshot({path:here('小單版.png')});await p.pdf({path:here('小單版.pdf'),format:'A4',printBackground:true});
p=await b.newPage({viewport:{width:397,height:560},deviceScaleFactor:1080/397});await p.goto(url('調代課動畫.html'));
for(let i=0;i<300;i++){await p.evaluate(t=>seek(t),i/30);await p.screenshot({path:path.join(tmp,String(i).padStart(4,'0')+'.png')})}
await b.close();
execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',path.join(tmp,'%04d.png'),'-vf','crop=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',here('調代課動畫.mp4')]);
fs.rmSync(tmp,{recursive:true})})()
