"""Capa 'viral' dos lotes 8, 9 e 10 (pedido dele em 18/dez/2026: "capas com uma atmosfera de viralização").

Mantém a regra de 12/nov (headline cobrindo o rosto, ~1,4 s, vira a capa do post) e muda o desenho:
etiqueta vermelha com o assunto no alto, headline enorme em caixa alta, palavra-chave em tarja colorida,
o vídeo aparecendo de leve por trás (não mais a tarja lisa), assinatura pequena embaixo.

Texto: "ETIQUETA::Headline com *palavra marcada*". '|' força quebra de linha.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FUTURA = "/System/Library/Fonts/Supplemental/Futura.ttc"
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
VERMELHO = (226, 35, 26)


def _lum(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def _quebra(pals, f, larg, d):
    linhas, atual = [], []
    for p in pals:
        teste = atual + [p]
        if atual and d.textlength(" ".join(x for x, _ in teste), font=f) > larg:
            linhas.append(atual); atual = [p]
        else:
            atual = teste
    if atual:
        linhas.append(atual)
    return linhas


def png_capa_viral(texto, path, pal, fim=0.88):
    tag, _, head = texto.partition("::") if "::" in texto else ("", "", texto)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fundo = pal["fundo"]
    # fundo: cor cheia até 88% da altura (cobre rosto, título e legenda antigos e a logo do cast), luz suave atrás
    # da headline, e só a ponta de baixo deixa o vídeo aparecer
    cx, cy = W / 2, H * 0.45
    for y in range(0, H):
        r = y / H
        a = 255 if r < fim else (int(255 * (1 - (r - fim) / 0.06)) if r < fim + 0.06 else 0)
        if a == 0:
            continue
        luz = max(0.0, 1 - abs(y - cy) / (H * 0.42))
        c = tuple(min(255, int(v + (28 if sum(fundo) < 500 else -10) * luz)) for v in fundo)
        d.line([(0, y), (W, y)], fill=c + (a,))
    vin = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(vin)
    for i in range(60):
        dv.rectangle([i * 3, i * 3, W - i * 3, H - i * 3], outline=int(110 * (1 - i / 60)))
    escuro = Image.new("RGBA", (W, H), (0, 0, 0, 0)); escuro.putalpha(vin.point(lambda v: v // 2))
    img = Image.alpha_composite(img, escuro); d = ImageDraw.Draw(img)
    # palavras com marcação
    marca, partes = False, []
    for parte in head.split("|"):
        pp = []
        for p in parte.split():
            if p.startswith("*"):
                marca = True
            pp.append((p.strip("*").upper(), marca))
            if p.endswith("*"):
                marca = False
        partes.append(pp)
    escolha = None
    def cabe(linhas, f):
        # palavra sozinha maior que a tela não pode passar: toda linha cabe em 960 px, com folga pra tarja
        return all(d.textlength(" ".join(p for p, _ in l), font=f) <= 920 for l in linhas)

    for maximo in (len(partes), 3, 4, 5):  # primeiro tenta cada trecho do '|' numa linha só, com letra grande
        for tam in range(176, 64, -6):
            if maximo == len(partes) and tam < 110:
                break
            f = ImageFont.truetype(FUTURA, tam, index=4)
            linhas = [l for pt in partes for l in _quebra(pt, f, 920, d)]
            if len(linhas) <= maximo and cabe(linhas, f):
                escolha = (tam, f, linhas); break
        if escolha:
            break
    tam, f, linhas = escolha
    alt = int(tam * 1.12)
    bloco = alt * len(linhas)
    y0 = int(H * 0.47) - bloco // 2
    # etiqueta
    if tag:
        ft = ImageFont.truetype(DIN, 50)
        t = " ".join(tag.upper())
        tw = d.textlength(t, font=ft)
        bx0, by0 = (W - tw) / 2 - 30, y0 - 120
        d.rounded_rectangle([bx0, by0, bx0 + tw + 60, by0 + 72], radius=10, fill=VERMELHO + (255,))
        d.text(((W - tw) / 2, by0 + 14), t, font=ft, fill=(255, 255, 255, 255))
    esp = d.textlength(" ", font=f)
    caixa = pal["destaque"]
    txt_caixa = (16, 16, 16) if _lum(caixa) > 140 else (255, 255, 255)
    claro = _lum(fundo) > 150
    cor_txt = (18, 18, 18) if claro else (255, 255, 255)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    y = y0
    plano = []
    for l in linhas:
        lw = d.textlength(" ".join(p for p, _ in l), font=f)
        x = (W - lw) / 2
        # tarja atrás das sequências marcadas
        i = 0
        while i < len(l):
            if l[i][1]:
                j = i
                while j + 1 < len(l) and l[j + 1][1]:
                    j += 1
                xa = x + sum(d.textlength(p, font=f) + esp for p, _ in l[:i])
                xb = x + sum(d.textlength(p, font=f) + esp for p, _ in l[:j + 1]) - esp
                d.rectangle([xa - 18, y - int(tam * 0.02), xb + 18, y + int(tam * 1.02)], fill=tuple(caixa) + (255,))
                i = j + 1
            else:
                i += 1
        for p, m in l:
            if not m and not claro:
                ds.text((x + 6, y + 8), p, font=f, fill=(0, 0, 0, 200))
            plano.append((x, y, p, txt_caixa if m else cor_txt))
            x += d.textlength(p, font=f) + esp
        y += alt
    sombra = sombra.filter(ImageFilter.GaussianBlur(5))
    img = Image.alpha_composite(img, sombra); d = ImageDraw.Draw(img)
    for x, yy, p, c in plano:
        d.text((x, yy), p, font=f, fill=c + (255,))
    # assinatura
    fa = ImageFont.truetype(FUTURA, 36, index=2)
    a = "G I L B E R T O   S E N A"
    aw = d.textlength(a, font=fa)
    ya = y + 50
    d.rectangle([(W - aw) / 2 - 70, ya + 20, (W - aw) / 2 - 20, ya + 24], fill=tuple(caixa) + (255,))
    d.rectangle([(W + aw) / 2 + 20, ya + 20, (W + aw) / 2 + 70, ya + 24], fill=tuple(caixa) + (255,))
    d.text(((W - aw) / 2, ya), a, font=fa, fill=cor_txt + (235,))
    img.save(path)
