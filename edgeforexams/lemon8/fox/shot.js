const {chromium}=require('/tmp/fonts/node_modules/playwright'.replace('/tmp/fonts/node_modules/playwright','playwright'));
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.waitForTimeout(250);await p.screenshot({path:f.replace(/\.html$/,'.png')});}
await b.close()})();
