// Capa de cada Reels de Provérbios: o tema do dia grande, na cor do dia (capas-cores.json). Lê frases.json e assets/foto-01.jpg, grava capas/dia-NN.jpg (1080x1920).
// Uso: NODE_PATH=../../../scripts/node_modules node capas.js [dia]
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
(async () => {
  const dir = __dirname, frases = JSON.parse(fs.readFileSync(path.join(dir, 'frases.json'), 'utf8'));
  const cores = JSON.parse(fs.readFileSync(path.join(dir, 'capas-cores.json'), 'utf8'));
  const base = fs.readFileSync(path.join(dir, 'capa.html'), 'utf8'), only = process.argv[2] ? +process.argv[2] : null;
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const f of frases) {
    if (only && f.dia !== only) continue;
    const dd = String(f.dia).padStart(2, '0');
    const html = base.replace('<div id="palco"></div>', `
      <div class="capa" style="--fundo:${cores[f.dia][0]};--ouro:${cores[f.dia][1]}"><div class="foto" style="background-image:url('assets/foto-01.jpg')"></div><div class="tom"></div><div class="halo"></div><div class="faixa"></div>
        <div class="topo"><div class="num">${dd}</div><div class="rotulo">Sabedoria<br>para empreender</div></div>
        <div class="regua"></div><div class="tema" id="tema">${f.tema}</div><div class="ref" id="ref">${f.ref}</div>
        <div class="rodape"><img src="assets/logo.png" alt=""><div class="arroba">@gilbertosenaoficial</div></div></div>`);
    const tmp = path.join(dir, '_tmp-capa.html'); fs.writeFileSync(tmp, html);
    await page.goto('file://' + tmp); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(300);
    await page.evaluate(() => {   // o tema ocupa a largura útil, sem passar de 250px de altura de letra
      const t = document.getElementById('tema'), r = document.getElementById('ref');
      t.style.fontSize = '100px'; const s = Math.min(250, 100 * 890 / t.getBoundingClientRect().width);
      t.style.fontSize = s + 'px'; r.style.top = (600 + s * 1.0 + 34) + 'px';
    });
    await (await page.$('.capa')).screenshot({ path: path.join(dir, 'capas', `dia-${dd}.jpg`), type: 'jpeg', quality: 92 });
    fs.unlinkSync(tmp); console.log('capa', dd);
  }
  await browser.close();
})();
