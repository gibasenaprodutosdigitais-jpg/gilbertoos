"""Provérbios de dezembro/2026 em Short de 9 s (YouTube, TikTok e X), a partir dos cards do Instagram.
Mesmo desenho dos Shorts de novembro (../../VIDEOS-JA-PUBLICADOS/youtube-shorts-novembro/montar.py): imagem inteira no centro com aproximação
lenta, fundo com a própria imagem desfocada, sem música. Também gera agenda.json com os textos de cada rede.
Vídeos em videos/ (fora do GitHub)."""
import os, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(AQUI, '..', 'cards-frases-proverbios-31')
OUT = os.path.join(AQUI, 'videos'); os.makedirs(OUT, exist_ok=True)
DUR = 9
fr = json.load(open(os.path.join(CARDS, 'frases.json'), encoding='utf-8'))
lg = {x['dia']: x['legenda'] for x in json.load(open(os.path.join(CARDS, 'legendas.json'), encoding='utf-8'))}
agenda = []
for f in fr:
    d = f['dia']; img = os.path.join(CARDS, 'instagram', f'dia-{d:02d}.png'); out = os.path.join(OUT, f'prov-dez-{d:02d}.mp4')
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
    gancho = lg[d].split('\n\n')[1]
    base = f"{f['frase']}\n\n{gancho}\n\nReflexão autoral inspirada em {f['ref']}.\n\n— Gilberto Sena | Grupo Sena Soluções Empresariais\nInstagram: @gilbertosenaoficial"
    agenda.append({"dia": d, "titulo_youtube": gancho, "youtube": base, "tiktok": base + "\n\n#gilbertosena #proverbios",
                   "x": f"{f['frase']}\n\n#gilbertosena", "instagram": lg[d],
                   "quando": {"instagram": f"2026-12-{d:02d}T08:00:00Z", "youtube": f"2026-12-{d:02d}T08:00:00Z",
                              "tiktok": f"2026-12-{d:02d}T09:00:00Z", "x": f"2026-12-{d:02d}T10:00:00Z"}})
    assert len(gancho) <= 100 and len(agenda[-1]['x']) <= 280
json.dump(agenda, open(os.path.join(AQUI, 'agenda.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(agenda))
