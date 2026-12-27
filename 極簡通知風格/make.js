// 用法：node make.js　→ 重新輸出 範例圖.png 和 範例影片.mp4（需要 Playwright、ffmpeg）
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),path=require('path'),{execFileSync}=require('child_process');
(async()=>{const url=f=>require('url').pathToFileURL(path.join(__dirname,f)).href,tmp=fs.mkdtempSync(path.join(os.tmpdir(),'notice-'));
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto(url('靜態版.html'));await p.screenshot({path:path.join(__dirname,'範例圖.png')});
await p.goto(url('動畫版.html'));
for(let i=0;i<270;i++){await p.evaluate(t=>seek(t),i/30);await p.screenshot({path:path.join(tmp,String(i).padStart(4,'0')+'.png')})}
await b.close();
execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',path.join(tmp,'%04d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',path.join(__dirname,'範例影片.mp4')]);
fs.rmSync(tmp,{recursive:true})})()
