"""Gera os 13 carrosséis de 1 a 13/dez a partir de textos.md (direção 3: Suíço, uma cor por tema).

Cada dia: pasta DD-slug/ com carrossel.html, legenda.md e instagram/slide-NN.png (render.js, Playwright).
Uso: python3 gerar.py   (depois: NODE_PATH=../../../scripts/node_modules node render.js)
"""
import base64, html, json, os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = "/Users/gilbertosena/Desktop/GilbertoOS/identidade/logo-transparente-crop.png"

# dia: (slug, rótulo curto, fundo, tinta, acento, hashtags)
TEMAS = {
    1: ("honra-a-sua-responsabilidade", "RESPONSABILIDADE", "#2F3E2E", "#F2EEE3", "#E8B04B",
        "#gestaoempresarial #responsabilidade #lideranca #donodeempresa #gestaodepessoas #impostos #empresario #etica #empreendedorismo #gilbertosena"),
    2: ("o-silencio-dos-bons", "O SILÊNCIO", "#1C2340", "#F1F2F6", "#FF8A65",
        "#conhecimento #redessociais #mentoria #donodeempresa #empreendedorismo #mentalidade #experiencia #empresario #gestaoempresarial #gilbertosena"),
    3: ("parceria-sem-papel", "A PARCERIA", "#E9E2D0", "#1D1A16", "#9C2F1F",
        "#contrato #parceria #sociedade #negocios #donodeempresa #gestaoempresarial #juridico #empresario #empreendedorismo #gilbertosena"),
    4: ("o-eco-do-vazio", "O VAZIO", "#101418", "#E8ECEF", "#9BE0F0",
        "#reformatributaria #gestaoempresarial #impostos #donodeempresa #gestaofinanceira #empresario #negocios #planejamento #empreendedorismo #gilbertosena"),
    5: ("aversao-a-tecnologia", "TECNOLOGIA", "#0E4D45", "#EAF4F1", "#F6C453",
        "#inteligenciaartificial #tecnologia #ia #empresario #donodeempresa #produtividade #gestaoempresarial #inovacao #empreendedorismo #gilbertosena"),
    6: ("vende-pao-quer-carne", "O JUSTO", "#7A2E12", "#FBEFE6", "#FFC46B",
        "#reformatributaria #impostos #precificacao #custos #donodeempresa #gestaoempresarial #empresario #gestaofinanceira #negocios #gilbertosena"),
    7: ("genios-na-lampada", "A LÂMPADA", "#5A2D82", "#F7F1FB", "#FFD25E",
        "#mentalidade #atitude #empreendedorismo #inovacao #ideias #donodeempresa #execucao #empresario #negocios #gilbertosena"),
    8: ("voce-da-conta-de-entregar", "A ENTREGA", "#D5DED8", "#12201A", "#A8341A",
        "#vendas #operacao #gestaoempresarial #crescimento #donodeempresa #processos #empresario #capacidade #empreendedorismo #gilbertosena"),
    9: ("os-1500-de-janela", "A JANELA", "#F1E3C6", "#2A1E0E", "#8A2B0E",
        "#pejotizacao #precificacao #custos #lucro #donodeempresa #gestaoempresarial #clientes #empresario #etica #gilbertosena"),
    10: ("crescer-no-embalo", "DIREÇÃO", "#1F1F1F", "#F5F5F0", "#FF6B3D",
        "#estrategia #crescimento #planejamento #gestaoempresarial #donodeempresa #canaisdevenda #empresario #negocios #empreendedorismo #gilbertosena"),
    11: ("nao-sao-genios-sao-loucos", "OS LOUCOS", "#A8321C", "#FFF3EA", "#FFD08A",
        "#mentalidade #inovacao #empreendedorismo #atitude #modelodenegocio #donodeempresa #empresario #negocios #coragem #gilbertosena"),
    12: ("o-dia-que-bloquearam-1-milhao", "O BLOQUEIO", "#4A1424", "#F4E7E2", "#E9CFA1",
        "#bloqueiojudicial #segurancajuridica #empresario #donodeempresa #gestaoempresarial #fluxodecaixa #tributario #folhadepagamento #fe #gilbertosena"),
    13: ("split-payment", "O SPLIT", "#13361F", "#EEF5E9", "#C9F25B",
        "#splitpayment #reformatributaria #impostos #fluxodecaixa #donodeempresa #gestaofinanceira #empresario #gestaoempresarial #tributario #gilbertosena"),
}
NUMEROS = {6: "R$ 2 mil → R$ 4 mil", 9: "R$ 5 mil → R$ 3.500"}
LISTAS = {}


def ler():
    txt = open(os.path.join(AQUI, "textos.md"), encoding="utf-8").read()
    dias = {}
    for bloco in re.split(r"\n## ", txt)[1:]:
        m = re.match(r"(\d\d)/12 — (.+?)(?: \(reel.*)?\n", bloco)
        if not m:
            continue
        dia = int(m.group(1))
        lam = []
        for l in bloco.splitlines()[1:]:
            mm = re.match(r"\d+\. (?:([A-ZÇÃÉÚ ]+) — )?(.+)", l.strip())
            if mm:
                lam.append(((mm.group(1) or "TEXTO").strip(), mm.group(2).strip()))
        dias[dia] = (m.group(2), lam)
    return dias


def e(s):
    # valores não quebram no meio: "R$ 6 mil", "2 milhões"
    s = re.sub(r"R\$ (\d)", "R$\u00a0\\1", s)
    s = re.sub(r"(\d) (mil|milhões)", "\\1\u00a0\\2", s)
    return html.escape(s)


def lamina(dia, i, n, tipo, texto, t):
    slug, rot, bg, ink, ac, _ = t
    fora = ""
    topo = (f'<div class="topo"><span>Nº {dia} · {e(rot)}</span><span>{i:02d}/{n:02d}</span></div>')
    if tipo == "CAPA":
        corpo = f'<div class="barra"></div><h1 class="capa fit">{e(texto)}</h1>'
        fora = '<div class="pe"><span>Gilberto Sena</span><span>arrasta →</span></div>'
    elif tipo == "DECLARAÇÃO":
        corpo = f'<p class="decl fit">{e(texto)}</p>'
    elif tipo == "NÚMERO":
        corpo = f'<div class="num">{e(NUMEROS[dia])}</div><p class="txt fit">{e(texto)}</p>'
    elif tipo == "CONTRASTE":
        a, b = texto.split(". ", 1)
        corpo = f'<p class="txt">{e(a)}.</p><div class="fio"></div><p class="txt forte">{e(b)}</p>'
    elif tipo == "LISTA":
        intro, itens = LISTAS[dia]
        li = "".join(f'<li><span class="idx">{k:02d}</span>{e(x)}</li>' for k, x in enumerate(itens, 1))
        corpo = f'<p class="txt">{e(intro)}</p><ul>{li}</ul>'
    elif tipo == "RESPIRO":
        corpo = f'<p class="respiro fit">{e(texto)}</p>'
    elif tipo == "O QUE FAZER":
        corpo = f'<div class="tag">O QUE FAZER</div><p class="txt fit">{e(texto)}</p>'
    elif tipo == "FINAL":
        corpo = f'<p class="final fit">{e(texto)}</p>'
        fora = ('<div class="assina"><div class="leao"></div><div><b>@gilbertosenaoficial</b><br>'
                'Gilberto Sena · Grupo Sena Soluções Empresariais</div></div>')
    else:
        corpo = f'<p class="txt fit">{e(texto)}</p>'
    return f'<div class="slide t-{tipo.lower().replace(" ", "-")}"><div class="wm"></div>{topo}<div class="miolo">{corpo}</div>{fora}</div>'


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#777}
.slide{width:1080px;height:1350px;background:var(--bg);color:var(--ink);font-family:'Helvetica Neue',Helvetica,sans-serif;
  position:relative;overflow:hidden;padding:96px 96px 110px;display:flex;flex-direction:column;margin-bottom:20px}
.topo{display:flex;justify-content:space-between;font-family:Menlo,monospace;font-size:26px;letter-spacing:.06em;opacity:.85}
.miolo{position:absolute;left:96px;right:96px;top:250px;bottom:150px;display:flex;flex-direction:column;justify-content:flex-start}
.barra{width:140px;height:18px;background:var(--ac);margin-bottom:56px}
h1.capa{font-weight:700;font-size:112px;line-height:1.02;letter-spacing:-.025em}
.pe{position:absolute;left:96px;right:96px;bottom:84px;display:flex;justify-content:space-between;font-family:Menlo,monospace;font-size:28px}
.txt{font-weight:500;font-size:62px;line-height:1.16;letter-spacing:-.01em}
.txt.forte{font-weight:700;color:var(--ac)}
.decl{font-weight:700;font-size:92px;line-height:1.05;letter-spacing:-.02em}
.num{font-weight:700;font-size:120px;line-height:1;color:var(--ac);letter-spacing:-.03em;margin-bottom:56px}
.fio{height:10px;width:100%;background:var(--ac);margin:56px 0}
ul{list-style:none;margin-top:40px}
li{font-weight:700;font-size:58px;line-height:1.12;padding:22px 0;border-top:3px solid var(--ink);display:flex;gap:28px}
li:last-child{border-bottom:3px solid var(--ink)}
.idx{font-family:Menlo,monospace;font-weight:500;font-size:30px;color:var(--ac);padding-top:14px;min-width:52px}
.t-respiro .miolo{justify-content:center}
.respiro{font-style:italic;font-weight:400;font-size:84px;line-height:1.12;color:var(--ac)}
.tag{display:inline-block;align-self:flex-start;background:var(--ac);color:var(--bg);font-family:Menlo,monospace;
  font-size:30px;letter-spacing:.12em;padding:14px 22px;margin-bottom:56px}
.final{font-weight:700;font-size:96px;line-height:1.04;letter-spacing:-.02em}
.assina{position:absolute;left:96px;right:96px;bottom:84px;display:flex;align-items:center;gap:28px;font-size:28px;line-height:1.4}
.assina b{font-family:Menlo,monospace;font-weight:500;font-size:30px;color:var(--ac)}
.wm{position:absolute;left:50%;top:56%;width:860px;height:884px;transform:translate(-50%,-50%);
  background:url(MARCA) center/contain no-repeat;opacity:var(--wmo);mix-blend-mode:var(--wmb);pointer-events:none}
.topo,.miolo,.pe,.assina{position:relative;z-index:1}
.miolo,.pe,.assina{position:absolute}
.leao{width:96px;height:85px;background:var(--ink);-webkit-mask:url(LOGO) center/contain no-repeat;mask:url(LOGO) center/contain no-repeat}
"""

FIT = """<script>
document.fonts.ready.then(()=>{document.querySelectorAll('.miolo').forEach(m=>{
 const f=m.querySelector('.fit'); if(!f) return; let s=parseFloat(getComputedStyle(f).fontSize);
 while(m.scrollHeight>m.clientHeight+2 && s>40){s-=2; f.style.fontSize=s+'px';}
}); document.body.dataset.pronto='1';});
</script>"""

RENDER = """const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const browser = await chromium.launch();
  for (const pasta of process.argv.slice(2)) {
    const dir = path.join(__dirname, pasta), out = path.join(dir, 'instagram');
    fs.mkdirSync(out, { recursive: true });
    const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
    await page.goto('file://' + path.join(dir, 'carrossel.html'));
    await page.waitForSelector('body[data-pronto="1"]', { timeout: 20000 });
    const slides = await page.$$('.slide');
    for (let i = 0; i < slides.length; i++)
      await slides[i].screenshot({ path: path.join(out, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    console.log(pasta, slides.length);
    await page.close();
  }
  await browser.close();
})();
"""


def legenda(titulo, lam, tags):
    textos = dict()
    for tipo, t in lam:
        textos.setdefault(tipo, t)
    capa = textos["CAPA"]
    meio = [t for tipo, t in lam if tipo not in ("CAPA", "FINAL", "O QUE FAZER", "NÚMERO", "LISTA")][:2]
    fazer = textos.get("O QUE FAZER", "")
    final = textos["FINAL"]
    partes = [capa, " ".join(meio), "O que fazer: " + fazer, "Arrasta pro lado e guarda.", final,
              "Gilberto Sena. Grupo Sena Soluções Empresariais.", tags]
    return "\n\n".join(p for p in partes if p)


def main():
    dias = ler()
    open(os.path.join(AQUI, "render.js"), "w").write(RENDER)
    pastas = []
    for dia, (titulo, lam) in sorted(dias.items()):
        t = TEMAS[dia]
        slug, rot, bg, ink, ac, tags = t
        pasta = f"{dia:02d}-{slug}"
        os.makedirs(os.path.join(AQUI, pasta), exist_ok=True)
        css = CSS.replace("LOGO", "data:image/png;base64," + base64.b64encode(open(LOGO, "rb").read()).decode())
        css = css.replace("MARCA", "data:image/png;base64," + base64.b64encode(open(os.path.join(AQUI, "marca-dagua-advisor.png"), "rb").read()).decode())
        claro = sum(int(bg[i:i + 2], 16) for i in (1, 3, 5)) > 420
        wm = "--wmo:.16;--wmb:multiply" if claro else "--wmo:.13;--wmb:screen"
        sl = "".join(lamina(dia, i, len(lam), tipo, txt, t) for i, (tipo, txt) in enumerate(lam, 1))
        doc = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>:root{{--bg:{bg};--ink:{ink};--ac:{ac};{wm}}}'
               f'{css}</style></head><body>{sl}{FIT}</body></html>')
        open(os.path.join(AQUI, pasta, "carrossel.html"), "w", encoding="utf-8").write(doc)
        open(os.path.join(AQUI, pasta, "legenda.md"), "w", encoding="utf-8").write(legenda(titulo, lam, tags) + "\n")
        pastas.append(pasta)
    print(" ".join(pastas))


if __name__ == "__main__":
    main()
