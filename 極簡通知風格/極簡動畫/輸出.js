// 用法：node 輸出.js 輸出資料夾　→ 統整異動動畫.mp4（需要 Playwright、ffmpeg）
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),path=require('path'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]);
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'sum-')),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto(require('url').pathToFileURL(path.join(out,'v.html')).href);
const end=await p.evaluate(()=>END);
// 前 0.5 秒放「要上課」清單當 LINE 縮圖
for(let i=0;i<Math.ceil(end*30);i++){await p.evaluate(t=>seek(t),i<15?end:i/30);await p.screenshot({path:path.join(tmp,String(i).padStart(4,'0')+'.jpg'),quality:93})}
await b.close();
execFileSync('ffmpeg',['-v','error','-y','-framerate','30','-i',path.join(tmp,'%04d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',path.join(out,'統整異動動畫.mp4')]);
fs.rmSync(tmp,{recursive:true})})()
