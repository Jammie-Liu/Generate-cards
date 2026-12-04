// node tools/shotpng.js png/<主題>/src/XX.html → 輸出 png/<主題>/XX.png
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const f of process.argv.slice(2)){const abs=require('path').resolve(f);await p.goto('file://'+abs,{waitUntil:'networkidle'});await p.waitForTimeout(600);
const ov=await p.evaluate(()=>{const c=document.querySelector('.c');return c.scrollHeight>c.clientHeight});console.log(f,'overflow',ov);
await p.locator('.c').screenshot({path:abs.replace(/\/src\/([^/]+)$/,'/$1').replace(/\.html$/,'.png')});}
await b.close();})();
