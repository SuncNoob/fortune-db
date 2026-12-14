const {chromium}=require('C:/Users/ac_marko_test/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('url');
const path=require('path');
const fs=require('fs');

(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
  const page=await browser.newPage({viewport:{width:860,height:850}});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.resolve('reports/previews/echo-islands-check.html')).href);
  const frame=page.frameLocator('iframe');
  const fitFrame=async()=>{
    const f=page.frames().find(x=>x!==page.mainFrame());
    const height=await f.evaluate(()=>document.documentElement.scrollHeight);
    await page.locator('iframe').evaluate((el,h)=>{el.style.height=(h+5)+'px'},height);
  };
  await frame.locator('#echo-islands-play').waitFor();
  await frame.getByRole('button',{name:/雷声小径/}).click();
  await frame.getByRole('button',{name:'听听石头的回声',exact:true}).click();
  await frame.getByRole('button',{name:'轻敲点石'}).waitFor({state:'visible'});
  await frame.getByRole('button',{name:'轻敲点石'}).click();
  await frame.getByRole('button',{name:'轻敲月石'}).click();
  await frame.getByRole('button',{name:'轻敲叶石'}).click();
  await frame.getByRole('button',{name:'翻开第1张符号卡'}).click();
  await frame.getByRole('button',{name:/点亮前方一小段路/}).click();
  const effect=await frame.locator('.echo-world').getAttribute('data-effect');
  if(effect!=='forward')throw Error('Choice did not change scene');
  if(await frame.locator('[data-part="narrative"]').isVisible())throw Error('Long story appeared before user chose to read');
  await frame.getByRole('button',{name:'听听这段小故事',exact:true}).click();
  await frame.getByRole('button',{name:'再听一点',exact:true}).click();
  await frame.getByRole('button',{name:'再听一点',exact:true}).click();
  if(!await frame.getByRole('link',{name:/看看托尔的文化线索/}).isVisible())throw Error('Cultural source did not unlock');
  await fitFrame();await page.screenshot({path:'reports/previews/echo-story.png',fullPage:true});
  await frame.getByRole('button',{name:'把它种在我的小岛',exact:true}).click();
  await frame.getByRole('button',{name:'再探一座岛',exact:true}).click();
  await frame.getByRole('button',{name:/镜湖夜航/}).click();
  await frame.getByRole('button',{name:'让旅伴帮我接回来',exact:true}).click();
  await frame.getByRole('button',{name:'翻开第2张符号卡'}).click();
  await frame.getByRole('button',{name:/搭个亭子，先歇一会/}).click();
  if(await frame.locator('.echo-world').getAttribute('data-effect')!=='rest')throw Error('Rest branch did not change scene');
  await frame.getByRole('button',{name:'把它种在我的小岛',exact:true}).click();
  if(!await frame.locator('[data-part="collection"]').textContent().then(t=>t.includes('2')))throw Error('Collection did not persist across islands');
  await frame.getByRole('button',{name:'再探一座岛',exact:true}).click();
  const layouts=[];
  for(const width of [320,736,1024]){
    await page.setViewportSize({width,height:1000});
    const f=page.frames().find(x=>x!==page.mainFrame());
    const expected=await page.locator('iframe').evaluate(el=>Math.floor(el.getBoundingClientRect().width));
    await f.waitForFunction(w=>Math.abs(document.documentElement.clientWidth-w)<2,expected);
    const bounds=await f.evaluate(()=>({scrollWidth:document.documentElement.scrollWidth,clientWidth:document.documentElement.clientWidth,
      buttonHeights:[...document.querySelectorAll('.echo-world-choice')].map(x=>x.getBoundingClientRect().height)}));
    if(bounds.scrollWidth>bounds.clientWidth+1)throw Error('Horizontal overflow at '+width);
    if(bounds.buttonHeights.some(h=>h<44))throw Error('Small touch target at '+width);
    layouts.push({width,...bounds});
    await fitFrame();await page.screenshot({path:'reports/previews/echo-'+width+'.png',fullPage:true});
  }
  if(errors.length)throw Error(errors.join('\n'));
  fs.writeFileSync('reports/qa/echo-play-check.json',JSON.stringify({memoryPuzzle:'passed',choiceEffects:'passed',progressiveText:'passed',culturalLink:'passed',collection:'passed',layouts,consoleErrors:errors},null,2));
  console.log(JSON.stringify({status:'passed',layouts,consoleErrors:errors}));
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
