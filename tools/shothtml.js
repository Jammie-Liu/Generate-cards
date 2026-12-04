// 把 html/ 的 A4 圖卡截成預覽圖：node tools/shothtml.js html/tftp/01-1-tftp.html [輸出.png]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const f=path.resolve(process.argv[2]);const out=process.argv[3]||f.replace(/\.html$/,'.preview.png');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:1.5});
const NM=path.resolve(__dirname,'..','node_modules');const fs=require('fs');
if(fs.existsSync(NM)) await p.route('https://cdn.jsdelivr.net/npm/**',r=>{const u=new URL(r.request().url());const loc=path.join(NM,u.pathname.replace('/npm/','').replace(/@[\d.]+/,''));fs.existsSync(loc)?r.fulfill({path:loc}):r.continue();});
await p.goto('file://'+f,{waitUntil:'networkidle'});await p.waitForTimeout(800);
const ov=await p.evaluate(()=>[...document.querySelectorAll('.card,.st')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.className));
console.log('overflow:',ov);await p.locator('.card').screenshot({path:out});console.log(out);await b.close();})();
