const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const f of process.argv.slice(2)){await p.goto('file://'+f,{waitUntil:'networkidle'});await p.waitForTimeout(600);
const ov=await p.evaluate(()=>{const c=document.querySelector('.c');return c.scrollHeight>c.clientHeight});console.log(f,'overflow',ov);
await p.locator('.c').screenshot({path:f.replace(/\.html$/,'.png')});}
await b.close();})();
