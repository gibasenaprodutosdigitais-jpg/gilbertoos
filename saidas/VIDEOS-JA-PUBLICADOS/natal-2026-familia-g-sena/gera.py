"""Vídeo de Natal da Família G Sena: a ilustração vira a foto real. 1080x1920, 30 fps, 30 s.
Direção: Noite de Cinema (fundo #0B0B0F, tinta #EDEAE4, acento #D9A05B; Didot + Avenir Next)."""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, DUR = 1080, 1920, 30, 30.0
FUNDO, TINTA, ACENTO = (11, 11, 15), (237, 234, 228), (217, 160, 91)
DIDOT = "/System/Library/Fonts/Supplemental/Didot.ttc"
AVENIR = "/System/Library/Fonts/Avenir Next.ttc"
saida = sys.argv[1]
capa = sys.argv[2]

ilu = Image.open(f"{AQUI}/src/ilustracao.jpg").convert("RGB")
foto = Image.open(f"{AQUI}/src/foto.jpg").convert("RGB")
IMG_Y, IMG = 120, 1080  # a imagem ocupa a largura toda, no alto

# máscara que dissolve a imagem no fundo (topo curto, base longa)
mask = Image.new("L", (IMG, IMG), 255)
d = ImageDraw.Draw(mask)
for y in range(IMG):
    a = 255
    if y < 90:
        a = int(255 * (y / 90) ** 1.5)
    elif y > IMG - 330:
        a = int(255 * ((IMG - y) / 330) ** 1.6)
    d.line([(0, y), (IMG, y)], fill=a)

def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)

def quadro(img, t):
    s = 1.0 + 0.10 * ease(t / DUR)  # zoom lento contínuo
    lado = int(round(IMG * s))
    r = img.resize((lado, lado), Image.LANCZOS)
    x0 = (lado - IMG) // 2
    y0 = int((lado - IMG) * 0.40)  # puxa um pouco pra cima, onde estão os rostos
    return r.crop((x0, y0, x0 + IMG, y0 + IMG))

def texto_espacado(draw, xy_centro, txt, fonte, cor, espaco):
    larg = sum(draw.textlength(c, font=fonte) for c in txt) + espaco * (len(txt) - 1)
    x = xy_centro[0] - larg / 2
    for c in txt:
        draw.text((x, xy_centro[1]), c, font=fonte, fill=cor)
        x += draw.textlength(c, font=fonte) + espaco

def camada(fn):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im))
    return im

f_titulo = ImageFont.truetype(DIDOT, 156, index=0)
f_marca = ImageFont.truetype(AVENIR, 34, index=5)
f_verso = ImageFont.truetype(DIDOT, 52, index=1)
f_ref = ImageFont.truetype(AVENIR, 27, index=5)
f_assin = ImageFont.truetype("/System/Library/Fonts/Supplemental/SnellRoundhand.ttc", 138, index=1)  # Snell Roundhand Bold

Y_TIT = 1140
c_titulo = camada(lambda d: d.text((W / 2, Y_TIT), "Feliz Natal", font=f_titulo, fill=TINTA + (255,), anchor="mt"))
c_marca = camada(lambda d: texto_espacado(d, (W / 2, Y_TIT + 195), "FAMÍLIA G SENA", f_marca, ACENTO + (255,), 9))
def _verso(d):
    d.text((W / 2, Y_TIT + 285), "“Eu e a minha casa", font=f_verso, fill=TINTA + (255,), anchor="mt")
    d.text((W / 2, Y_TIT + 351), "serviremos ao Senhor.”", font=f_verso, fill=TINTA + (255,), anchor="mt")
c_verso = camada(_verso)
def _frase(d):
    d.text((W / 2, Y_TIT + 300), "Nossa maior riqueza", font=f_verso, fill=TINTA + (255,), anchor="mt")
    d.text((W / 2, Y_TIT + 366), "é ter uns aos outros.", font=f_verso, fill=TINTA + (255,), anchor="mt")
c_frase = camada(_frase)
c_assin = camada(lambda d: d.text((W / 2, Y_TIT + 225), "Família G Sena", font=f_assin, fill=ACENTO + (255,), anchor="mt"))
c_ref = camada(lambda d: texto_espacado(d, (W / 2, Y_TIT + 433), "JOSUÉ 24:15", f_ref, (200, 197, 190, 255), 7))

def aplica(base, cam, alfa, dy):
    if alfa <= 0:
        return
    c = cam
    if dy:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        c.paste(cam, (0, int(dy)))
    if alfa < 1:
        a = c.getchannel("A").point(lambda v: int(v * alfa))
        c = c.copy(); c.putalpha(a)
    base.alpha_composite(c)

def entra(t, ini, dur=1.0, sobe=26):
    p = ease((t - ini) / dur)
    return p, (1 - p) * sobe

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
    "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)

N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    mistura = ease((t - 8.0) / 2.8)  # 8,0 s a 10,8 s: a ilustração vira foto
    a = quadro(ilu, t) if mistura < 1 else None
    b = quadro(foto, t) if mistura > 0 else None
    img = a if b is None else (b if a is None else Image.blend(a, b, mistura))
    base = Image.new("RGBA", (W, H), FUNDO + (255,))
    base.paste(img, (0, IMG_Y), mask)
    p, dy = entra(t, 1.5); aplica(base, c_titulo, p, dy)
    fim = 1 - ease((t - 24.2) / 0.7)  # a frase e a marca pequena saem pra entrar o nome grande
    p, dy = entra(t, 2.8); aplica(base, c_marca, p * fim, dy)
    sai = 1 - ease((t - 19.4) / 0.8)  # o versículo sai pra entrar a frase
    p, dy = entra(t, 13.0, 1.2, 18); aplica(base, c_verso, p * sai, dy)
    p, dy = entra(t, 13.8, 1.0, 12); aplica(base, c_ref, p * sai, dy)
    p, dy = entra(t, 20.2, 1.2, 18); aplica(base, c_frase, p * fim, dy)
    p, dy = entra(t, 25.0, 1.6, 30); aplica(base, c_assin, p, dy)
    # abre e fecha no escuro
    luz = min(ease(t / 0.8), ease((DUR - t) / 0.7))
    frame = base.convert("RGB")
    if luz < 1:
        frame = Image.blend(Image.new("RGB", (W, H), FUNDO), frame, luz)
    if i == int(17.0 * FPS):
        frame.save(capa, quality=92)
    ff.stdin.write(frame.tobytes())
ff.stdin.close(); ff.wait()
print("ok", saida)
