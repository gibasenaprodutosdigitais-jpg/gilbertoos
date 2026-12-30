// Gera os cards da frase do dia de janeiro/2027 a partir de frases-janeiro.json, em jpg-janeiro/.
// Uso: NODE_PATH=../../../scripts/node_modules node render-janeiro.js [dia ...]   (dia = 1 a 31)
const fs=require('fs'), path=require('path'), {chromium}=require('playwright');
(async()=>{
  const dir=__dirname, so=process.argv.slice(2).map(Number);
  const frases=JSON.parse(fs.readFileSync(path.join(dir,'frases-janeiro.json'),'utf8'))
    .filter(f=>!so.length||so.includes(+f.dia.slice(-2)));
  const base=fs.readFileSync(path.join(dir,'card-janeiro.html'),'utf8');
  fs.mkdirSync(path.join(dir,'jpg-janeiro'),{recursive:true});
  const browser=await chromium.launch(); const page=await browser.newPage({viewport:{width:1080,height:1350}});
  for(const f of frases){
    const n=f.frase.length, cls=n>150?'enorme':n>110?'muito-longa':n>72?'longa':'';
    const html=base.replace('<div id="palco"></div>',`
      <div class="card" style="--cor:${f.cor};--acento:${f.acento};--foco:${f.foco||'22%'}">
        <div class="foto" style="background-image:url('${f.foto}')"></div><div class="veu"></div><div class="faixa"></div>
        <div class="topo"><div class="dia">${f.rotulo}</div><div class="arroba">@gilbertosenaoficial</div></div>
        <div class="bloco"><div class="tema">${f.tema}</div><div class="regua"></div><div class="frase ${cls}">${f.frase}</div></div>
        <img class="logo" src="assets/logo.png" alt="">
      </div>`);
    const tmp=path.join(dir,'_tmp.html'); fs.writeFileSync(tmp,html);
    await page.goto('file://'+tmp); await page.waitForTimeout(500);
    await (await page.$('.card')).screenshot({path:path.join(dir,'jpg-janeiro',`fd-${f.dia}.jpg`),type:'jpeg',quality:92});
    fs.unlinkSync(tmp); console.log('ok',f.dia);
  }
  await browser.close();
})();
