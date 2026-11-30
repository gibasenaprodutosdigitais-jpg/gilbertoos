"""Frase do dia de dezembro/2026 em Short de 9 s (YouTube, TikTok e X), a partir dos cards do Instagram
(../cards-frase-do-dia/jpg-dezembro/). Mesmo desenho dos Shorts de novembro. Gera agenda.json com o texto de cada rede.
Vídeos em videos/ (fora do GitHub)."""
import os, json, re, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(AQUI, '..', 'cards-frase-do-dia')
OUT = os.path.join(AQUI, 'videos'); os.makedirs(OUT, exist_ok=True)
DUR = 9
def titulo(f):
    """Título do YouTube (até 100): a frase inteira; se não couber, as primeiras frases que couberem; se nem a
    primeira couber, corta na última palavra e põe reticências. Sempre as palavras dele."""
    if len(f) <= 100: return f
    t = ''
    for parte in re.split(r'(?<=[.!?])\s+', f):
        if len((t + ' ' + parte).strip()) > 100: break
        t = (t + ' ' + parte).strip()
    if t: return t
    return f[:f.rfind(' ', 0, 99)].rstrip(',;:') + '…'
agenda = []
for x in json.load(open(os.path.join(FD, 'frases-dezembro.json'), encoding='utf-8')):
    d = int(x['dia'][-2:]); img = os.path.join(FD, 'jpg-dezembro', f"fd-{x['dia']}.jpg"); out = os.path.join(OUT, f'fd-dez-{d:02d}.mp4')
    if not os.path.exists(out):
        n = DUR * 30
        fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.18[bg];"
              f"[0:v]scale=2000:-2,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1000x1250:fps=30,"
              "fade=t=in:st=0:d=0.5[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fade=t=out:st={DUR-0.4}:d=0.4,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(DUR), "-i", img,
                        "-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=r=44100:cl=stereo",
                        "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-map_metadata", "-1",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", "30", "-c:a", "aac", "-b:a", "96k",
                        "-movflags", "+faststart", "-t", str(DUR), out], check=True)
    base = f"{x['frase']}\n\nFrase do dia.\n\n— Gilberto Sena | Grupo Sena Soluções Empresariais\nInstagram: @gilbertosenaoficial"
    t = titulo(x['frase']); assert len(t) <= 100
    agenda.append({"dia": d, "titulo_youtube": t, "youtube": base, "tiktok": base + "\n\n#gilbertosena #frasedodia",
                   "x": f"{x['frase']}\n\n#gilbertosena", "instagram": x['legenda'],
                   "quando": {"instagram": f"2026-12-{d:02d}T12:00:00Z", "youtube": f"2026-12-{d:02d}T12:00:00Z",
                              "tiktok": f"2026-12-{d:02d}T12:00:00Z", "x": f"2026-12-{d:02d}T13:00:00Z"}})
json.dump(agenda, open(os.path.join(AQUI, 'agenda.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(agenda))
