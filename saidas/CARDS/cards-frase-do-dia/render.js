const fs=require('fs'), path=require('path'), {chromium}=require('playwright');
(async()=>{
  const dir=__dirname;
  // node render.js [arquivo.json] [dia...]: sem argumento usa frases.json; com dias, gera só esses
  const arquivo=process.argv[2]||'frases.json', so=process.argv.slice(3);
  const frases=JSON.parse(fs.readFileSync(path.join(dir,arquivo),'utf8')).filter(f=>!so.length||so.includes(f.dia));
  const base=fs.readFileSync(path.join(dir,'card.html'),'utf8');
  const browser=await chromium.launch();
  const page=await browser.newPage({viewport:{width:1160,height:1430}});
  for(const f of frases){
    const n=f.frase.length; const cls = n>150 ? 'enorme' : n>110 ? 'muito-longa' : n>72 ? 'longa' : '';
    const html=base.replace('<div id="palco"></div>',`
      <div class="card">
        <div class="foto" style="background-image:url('${f.foto||'assets/foto.jpg'}')"></div>
        <div class="faixa"></div>
        <div class="topo"><div class="dia">${f.rotulo}</div><div class="arroba">@gilbertosenaoficial</div></div>
        <div class="regua"></div>
        <div class="frase ${cls}">${f.frase}</div>
        <img class="logo" src="assets/logo.png" alt="">
      </div>`);
    const tmp=path.join(dir,'_tmp.html'); fs.writeFileSync(tmp,html);
    await page.goto('file://'+tmp); await page.waitForTimeout(400);
    const el=await page.$('.card');
    await el.screenshot({path:path.join(dir,'instagram',`${f.dia}.png`)});
    console.log('ok',f.dia); fs.unlinkSync(tmp);
  }
  await browser.close();
})();
