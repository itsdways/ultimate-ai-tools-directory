/** Optional isolated browser QA. Run against the generated local file, never user browsing state. */
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
import {existsSync} from 'node:fs';

const modulePath=process.env.PLAYWRIGHT_MODULE;
const { chromium }=await import(modulePath ? pathToFileURL(resolve(modulePath)).href : 'playwright-core');
const chrome=process.env.CHROME_PATH ||
 ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','/usr/bin/chromium'].find(existsSync);
const browser=await chromium.launch({headless:true,timeout:30000,args:["--disable-gpu"],...(chrome?{executablePath:chrome}:{})});
try {
 const page=await browser.newPage({viewport:{width:1280,height:960}});
 page.setDefaultTimeout(12000);
 const errors=[],remote=[];
 page.on("pageerror",e=>errors.push(e.message));
 page.on("request",r=>{if(/^https?:/.test(r.url()))remote.push(r.url())});
 const target=resolve(process.argv[2]||"index.html");
 await page.goto(pathToFileURL(target).href);
 const data=await page.locator("#catalog-data").textContent().then(JSON.parse);
 assert.ok(data.length>0);
 assert.equal(await page.locator("#totalCount").textContent(),String(data.length));
 assert.equal(await page.locator(".card").count(),Math.min(30,data.length));
 // Filter by a verified category and compare to raw dataset.
 const category=data[0].category;
 await page.getByLabel("Category",{exact:true}).selectOption(category);
 assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>x.category===category).length));
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 const search=page.getByLabel("Search names, tasks, tags, and tools");
 await search.fill("impossible-no-match-zzzz-test");
 assert.equal(await page.locator(".card").count(),0);
 assert.match(await page.locator(".empty").textContent(),/No tools match/);
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 // Verify mode/type/depth selectors actually apply; detail remains plain text.
 await page.getByLabel("Where it runs").selectOption("local");
 assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>["local","both"].includes(x.execution)).length));
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 await page.getByLabel("Resource type").selectOption("repo");
 assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>x.kind==="repo").length));
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 await page.getByLabel("Detail level").selectOption("link-index");
 assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>x.detail_level==="link-index").length));
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 await page.getByLabel("Suggested effort").selectOption("low");
 assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>/\blow\b/i.test(x.model_effort)).length));
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 // Capability filters must be evidence-based; unknown must never satisfy positive selectors.
 const stat=(row,key)=>row.capabilities?.[key]?.status||"unknown";
 const capFilterPairs=[["Offline use","offline"],["Mac compatible","mac_compatible"],["Browser-based","browser_based"],["Codex workflow","codex_compatible"]];
 for(const [label,key] of capFilterPairs){
   for(const status of ["yes","no","unknown"]){
      await page.getByLabel(label,{exact:true}).selectOption(status);
      assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(x=>stat(x,key)===status).length),label+" "+status);
   }
   await page.getByRole("button",{name:"Reset",exact:true}).click();
 }
 for(const [value,predicate] of [
   ["free-local",x=>stat(x,"free_local")==="yes"],["free-hosted",x=>stat(x,"free_hosted")==="yes"],
   ["free-either",x=>stat(x,"free_local")==="yes"||stat(x,"free_hosted")==="yes"],
   ["free-both",x=>stat(x,"free_local")==="yes"&&stat(x,"free_hosted")==="yes"],
   ["unknown",x=>stat(x,"free_local")==="unknown"&&stat(x,"free_hosted")==="unknown"]
 ]){
   await page.getByLabel("Free access",{exact:true}).selectOption(value);
   assert.equal(await page.locator(".card").count(),Math.min(30,data.filter(predicate).length),"Cost evidence "+value);
 }
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 await page.getByLabel("Sort by").selectOption("name");
 const shownNames=await page.locator(".card").evaluateAll(cards=>cards.map(x=>x.dataset.resource));
 assert.equal(shownNames[0], [...data].sort((a,b)=>a.name.localeCompare(b.name,undefined,{sensitivity:"base"}))[0].name);
 await page.locator(".card summary").first().click();
 assert.equal(await page.locator(".card details[open]").count(),1);
 const href=await page.locator(".card h2 a").first().getAttribute("href");
 assert.ok(href.startsWith("https://"));
 assert.equal(await page.locator(".card h2 a").first().getAttribute("rel"),"noopener noreferrer");
 if(data.length>30){
   await page.locator("#loadMore").click();
   assert.equal(await page.locator(".card").count(),Math.min(60,data.length));
 }
 await page.getByRole("button",{name:"Reset",exact:true}).click();
 await page.setViewportSize({width:390,height:844});
 const sizes=await page.evaluate(()=>({scroll:document.documentElement.scrollWidth,width:window.innerWidth}));
 assert.ok(sizes.scroll<=sizes.width,JSON.stringify(sizes));
 if(process.env.SCREENSHOT_PATH){
    await page.setViewportSize({width:1280,height:960});
    await page.screenshot({path:process.env.SCREENSHOT_PATH});
 }
 assert.deepEqual(errors,[]);
 assert.deepEqual(remote,[]);
 console.log(JSON.stringify({entries:data.length,checks:"search, category, execution, kind, depth, effort, six evidence-based capabilities, unknown status, sorting, details, external links, small viewport, optional pagination",horizontalOverflow:false,pageErrors:errors.length,networkRequests:remote.length}));
} finally {
 await browser.close();
}
