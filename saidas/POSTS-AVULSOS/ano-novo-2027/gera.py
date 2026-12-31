"""Reel de Ano Novo 2027: o card dele com zoom lento e fundo desfocado. 1080x1920, 30 fps, 10 s.
Uso: python3 gera.py saida_muda.mp4 capa.jpg"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, DUR = 1080, 1920, 30, 10.0
OURO = (226, 182, 96)
AVENIR = "/System/Library/Fonts/Avenir Next.ttc"
saida, capa = sys.argv[1], sys.argv[2]

foto = Image.open(f"{AQUI}/src/foto.jpg").convert("RGB")
fw = W
fh = round(foto.height * W / foto.width)
card = foto.resize((fw, fh), Image.LANCZOS)

# fundo: a própria foto ampliada, desfocada e escurecida
fundo = foto.resize((round(foto.width * H / foto.height * 1.15), round(H * 1.15)), Image.LANCZOS)
fundo = fundo.filter(ImageFilter.GaussianBlur(40))
fundo = ImageEnhance.Brightness(fundo).enhance(0.38)

Y0 = (H - fh) // 2 - 40
# máscara que funde as bordas de cima e de baixo do card no fundo
mask = Image.new("L", (fw, fh), 255)
d = ImageDraw.Draw(mask)
for y in range(fh):
    a = 255
    if y < 60: a = int(255 * (y / 60) ** 1.4)
    elif y > fh - 90: a = int(255 * ((fh - y) / 90) ** 1.4)
    d.line([(0, y), (fw, y)], fill=a)

f_ass = ImageFont.truetype(AVENIR, 30, index=5)
def espacado(draw, cx, y, txt, fonte, cor, esp):
    larg = sum(draw.textlength(c, font=fonte) for c in txt) + esp * (len(txt) - 1)
    x = cx - larg / 2
    for c in txt:
        draw.text((x, y), c, font=fonte, fill=cor); x += draw.textlength(c, font=fonte) + esp
assin = Image.new("RGBA", (W, H), (0, 0, 0, 0))
espacado(ImageDraw.Draw(assin), W / 2, Y0 + fh + 70, "@GILBERTOSENAOFICIAL", f_ass, OURO + (255,), 8)

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)

for i in range(int(DUR * FPS)):
    t = i / FPS
    base = Image.new("RGB", (W, H))
    # fundo deriva devagar
    dx = int((fundo.width - W) / 2 + 30 * (t / DUR - 0.5))
    base.paste(fundo.crop((dx, (fundo.height - H) // 2, dx + W, (fundo.height - H) // 2 + H)))
    # card: cresce de 92% a 100% da largura, inteiro, sem cortar nenhuma letra
    s = 0.92 + 0.08 * ease(t / DUR)
    cw, ch = round(fw * s), round(fh * s)
    z = card.resize((cw, ch), Image.LANCZOS)
    m = mask.resize((cw, ch), Image.LANCZOS)
    base.paste(z, ((W - cw) // 2, Y0 + (fh - ch) // 2), m)
    rgba = base.convert("RGBA")
    a = ease((t - 1.2) / 1.0)
    if a > 0:
        c = assin.copy(); c.putalpha(assin.getchannel("A").point(lambda v: int(v * a))); rgba.alpha_composite(c)
    frame = rgba.convert("RGB")
    luz = min(ease(t / 0.6), ease((DUR - t) / 0.6))
    if luz < 1:
        frame = Image.blend(Image.new("RGB", (W, H), (8, 8, 12)), frame, luz)
    if i == int(4.0 * FPS):
        frame.save(capa, quality=92)
    ff.stdin.write(frame.tobytes())
ff.stdin.close(); ff.wait(); print("ok", saida)
