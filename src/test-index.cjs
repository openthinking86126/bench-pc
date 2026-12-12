const { chromium }=require('playwright');
const {pathToFileURL}=require('node:url');const assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({channel:'chrome',headless:true});try{
for(const width of [1440,390]){
 const page=await browser.newPage({viewport:{width,height:width===390?844:1020},hasTouch:width===390});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('console',e=>{if(e.type()==='error')errors.push(e.text())});
 await page.goto(pathToFileURL(process.cwd()+'/index.html').href);
 await page.waitForFunction(()=>document.querySelector('video').readyState>=1,null,{timeout:10000});
 const points=page.locator('figure button'),items=page.locator('nav button');assert.equal(await points.count(),11);
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
 for(let i=0;i<11;i++){
  const item=points.nth(i);if(width===390)await item.tap({timeout:2500});else await item.click({timeout:2500});
  await page.waitForFunction(t=>{const film=document.querySelector('video');return !film.paused&&Math.abs(film.currentTime-t)<1&&film.readyState>=2},[28,0,4,64,32,48,44,12,40,68,8][i],{timeout:3500});
  assert.equal(await items.nth(i).getAttribute('aria-pressed'),'true');
 }
 await items.nth(8).focus();await page.keyboard.press('Enter');
 await page.waitForFunction(()=>document.querySelector('video').currentTime>40.35);await page.locator('video').evaluate(el=>el.pause());
 await page.screenshot({path:'proofs/map-'+width+'.jpg',quality:90,fullPage:true});
 assert.deepEqual(errors,[]);console.log(width,'passed',await page.locator('video').evaluate(el=>[el.duration,el.videoWidth]));
 await page.close()
}}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1})
