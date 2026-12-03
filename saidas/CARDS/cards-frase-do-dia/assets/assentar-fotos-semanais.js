// Foto mais estreita que a janela (w < 880): a janela encolhe pra largura da foto, pra o degradê lateral cair na borda dela.
// Assenta as fotos semanais da frase do dia (dezembro/2026, ensaio @eubernardocoelho) na tela 4:5 do card.
// Mesma lógica da foto de dezembro: figura na metade de baixo, folga escura em cima pra frase,
// laterais e topo somem num degradê. Cada foto tem a sua escala (w) e o seu deslocamento (x, y) dentro da janela.
// Uso: NODE_PATH=../../../scripts/node_modules node assets/assentar-fotos-semanais.js
const fs=require('fs'), path=require('path'), {chromium}=require('playwright');
const FOTOS={
  'foto-dez-sem2': {w:820, x:30,  y:-90},   // ensaio 43: camisa branca, de pé, mãos juntas, sorrindo
  'foto-dez-sem3': {w:760, x:0,   y:-10},   // ensaio 13: suéter preto, mão no ombro, sorrindo
  'foto-dez-sem4': {w:760, x:0,   y:0},     // ensaio 108: blazer cinza, mãos entrelaçadas, sorrindo
  'foto-dez-sem5': {w:780, x:0,   y:-20},   // ensaio 76: camisa preta, braços cruzados, sorriso leve
};
// Tratamento pedido por ele em 3/dez: menos brilho. Vale pra todas, antes do filtro do próprio card.
const TRATAMENTO='brightness(.84) contrast(1.06) saturate(.92)';
(async()=>{
  const dir=path.join(__dirname); const so=process.argv.slice(2);
  const browser=await chromium.launch(); const page=await browser.newPage({viewport:{width:1080,height:1350}});
  for(const [nome,p] of Object.entries(FOTOS)){
    if(so.length && !so.includes(nome)) continue;
    const html=`<!doctype html><meta charset="utf-8"><style>*{margin:0;padding:0}
      body{width:1080px;height:1350px;overflow:hidden;background:#141110;position:relative}
      .jan{position:absolute;left:${p.w>=880?100:540-p.w/2}px;top:560px;width:${Math.min(p.w,880)}px;height:790px;overflow:hidden;
        -webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 16%,#000 84%,transparent 100%),
                           linear-gradient(180deg,transparent 0%,#000 14%,#000 100%);
        -webkit-mask-composite:source-in}
      .jan img{position:absolute;width:${p.w}px;left:${p.w>=880?p.x:0}px;top:${p.y}px;filter:${TRATAMENTO}}</style>
      <div class="jan"><img src="${nome}-original.jpg"></div>`;
    const tmp=path.join(dir,'_tmp.html'); fs.writeFileSync(tmp,html);
    await page.goto('file://'+tmp); await page.waitForTimeout(500);
    await page.screenshot({path:path.join(dir,nome+'.jpg'),type:'jpeg',quality:92});
    fs.unlinkSync(tmp); console.log('ok',nome);
  }
  await browser.close();
})();
