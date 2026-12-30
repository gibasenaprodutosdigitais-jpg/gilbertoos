"""Provérbios de janeiro/2027 em Short de 9 s (YouTube e TikTok), a partir dos cards do Instagram.
Mesmo desenho dos Shorts de dezembro (../shorts-proverbios-dezembro/montar.py): imagem inteira no centro com aproximação
lenta e fundo com a própria imagem desfocada. Sai em duas versões: sem som (reserva) e com música (-musica.mp4), que é a
agendada no Instagram (Reels, com capa própria por dia em ../cards-frases-proverbios-31/capas/), no YouTube e no TikTok.
A música é uma das cinco trilhas originais de musica.py (rodar antes), revezadas por dia. Também gera agenda.json com os textos de cada rede.
Vídeos em videos/ e trilhas em musicas/ (fora do GitHub). X desligado desde dez/2026; Provérbios não vai pro Facebook."""
import os, json, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(AQUI, '..', 'cards-frases-proverbios-31')
OUT = os.path.join(AQUI, 'videos'); os.makedirs(OUT, exist_ok=True)
MUS = os.path.join(AQUI, 'musicas')
DUR = 9
fr = json.load(open(os.path.join(CARDS, 'frases.json'), encoding='utf-8'))
lg = {x['dia']: x['legenda'] for x in json.load(open(os.path.join(CARDS, 'legendas.json'), encoding='utf-8'))}

def video(img, out, trilha=None):
    if os.path.exists(out): return
    n = DUR * 30
    fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.18[bg];"
          f"[0:v]scale=2000:-2,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1000x1250:fps=30,"
          "fade=t=in:st=0:d=0.5[fg];"
          f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fade=t=out:st={DUR-0.4}:d=0.4,format=yuv420p[v]")
    som = ["-i", trilha] if trilha else ["-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=r=44100:cl=stereo"]
    af = ["-af", "loudnorm=I=-18:TP=-2:LRA=11"] if trilha else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(DUR), "-i", img, *som,
                    "-filter_complex", fc, "-map", "[v]", "-map", "1:a", *af, "-map_metadata", "-1",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", "30", "-c:a", "aac", "-b:a", "128k",
                    "-ar", "44100", "-movflags", "+faststart", "-t", str(DUR), out], check=True)

agenda = []
for f in fr:
    d = f['dia']; img = os.path.join(CARDS, 'instagram', f'dia-{d:02d}.png')
    tri = os.path.join(MUS, f'trilha-{(d - 1) % 5 + 1}.wav')
    video(img, os.path.join(OUT, f'prov-jan-{d:02d}.mp4'))
    video(img, os.path.join(OUT, f'prov-jan-{d:02d}-musica.mp4'), tri)
    gancho = lg[d].split('\n\n')[1]
    base = f"{f['frase']}\n\n{gancho}\n\nReflexão autoral inspirada em {f['ref']}.\n\n— Gilberto Sena | Grupo Sena Soluções Empresariais\nInstagram: @gilbertosenaoficial"
    agenda.append({"dia": d, "titulo_youtube": gancho, "youtube": base, "tiktok": base + "\n\n#gilbertosena #proverbios",
                   "instagram": lg[d], "trilha": os.path.basename(tri),
                   "quando": {"instagram": f"2027-01-{d:02d}T08:00:00Z", "youtube": f"2027-01-{d:02d}T08:00:00Z",
                              "tiktok": f"2027-01-{d:02d}T09:00:00Z"}})
    assert len(gancho) <= 100, (d, gancho)
json.dump(agenda, open(os.path.join(AQUI, 'agenda.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(agenda))
