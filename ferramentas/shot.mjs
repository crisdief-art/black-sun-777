import p from 'puppeteer-core';import http from 'http';import fs from 'fs';
const sv=http.createServer((q,r)=>{const f='.'+q.url.split('?')[0];if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('js')?'text/javascript':'text/html'});r.end(fs.readFileSync(f))}).listen(8123,'127.0.0.1');
const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']});
const g=await b.newPage();g.on('pageerror',e=>console.log(e.message));
async function o(w,h,a){await g.setViewport({width:w,height:h});await g.goto(`http://127.0.0.1:8123/page.html?w=${w}&h=${h}&${a}`);await g.waitForFunction('window.ok',{timeout:60000})}
await o(1200,1200,'r=0.58&stars=0');await g.screenshot({path:'logo.png'});
await o(2560,1440,'r=0.24&cy=0');await g.screenshot({path:'banner_bg.png'});
await o(1080,1920,'r=0.2&cy=0.12');fs.mkdirSync('end',{recursive:true});
for(let i=0;i<72;i++){await g.evaluate(i=>draw(3+i/24,Math.min(1,i/30),10.6-i/120),i);await g.screenshot({path:`end/${String(i).padStart(3,'0')}.png`})}
await b.close();sv.close();
