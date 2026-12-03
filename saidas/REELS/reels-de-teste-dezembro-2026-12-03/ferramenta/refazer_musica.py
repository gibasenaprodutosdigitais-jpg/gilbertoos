"""Refaz os vídeos de música clássica que já saíram no Instagram (out/2026) para os reels de teste de dezembro.

Mesma linha dos cortes reestruturados nº 1, com duas diferenças:
- velocidade normal (música acelerada soa errada);
- sem efeitos de fala (não é fala dele).

Muda: capa de 1,4 s cobrindo do topo até 90% da tela com a headline nova (pedido dele: headline cobrindo o rosto),
enquadramento 4% mais fechado, cor pelo clima, áudio normalizado em 44,1 kHz, arquivo novo por dentro (sem metadado
do original) e texto novo (musica.json).

Uso: python3 refazer_musica.py [codigo ...]
Os originais ficam no Downloads do Gilberto (pastas prontos-react, cinco-novos e seis-download-com @ -001).
"""
import datetime, importlib.util, json, os, random, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
LOTE = os.path.dirname(AQUI)
REPO = "/Users/gilbertosena/Desktop/GilbertoOS"
os.environ.setdefault("REESTRUTURAR_BASE", LOTE)
os.environ.setdefault("REESTRUTURAR_SCR", os.environ.get("TMPDIR", "/tmp") + "/refazer-musica")
spec = importlib.util.spec_from_file_location(
    "r", REPO + "/saidas/REELS/cortes-reestruturados-numero-1/ferramenta/reestruturar.py")
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)

DL = os.path.expanduser("~/Downloads")
CLIMAS = {
    "neutro": "eq=contrast=1.08:saturation=1.05:gamma=0.97,colorbalance=rs=0.03:bs=-0.04:rh=0.02:bh=-0.02,vignette=angle=PI/5",
    "tenso": "eq=contrast=1.12:saturation=0.92:gamma=0.95,colorbalance=rs=-0.02:bs=0.04:rm=0.02:bh=0.02,vignette=angle=PI/4",
    "inspirador": "eq=contrast=1.06:saturation=1.08:brightness=0.02,colorbalance=rs=0.03:bs=-0.03:rh=0.04:gh=0.02:bh=-0.04,vignette=angle=PI/6",
}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return r.stdout


def monta(cp, wd):
    src = f"{DL}/{cp['fonte']}"
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    capa = f"{wd}/capa-{cp['codigo']}.png"
    R.png_capa(cp["capa"], capa, topo=0, base=int(R.H * 0.90), opac=255)
    v = (f"[0:v]scale=1124:2000:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,"
         f"{CLIMAS[cp['clima']]},fps=30[v1];"
         f"[1:v]format=rgba,fade=t=out:st={R.CAPA_DUR - 0.25}:d=0.25:alpha=1[cp];"
         f"[v1][cp]overlay=0:0:format=auto:eof_action=pass,format=yuv420p[vv];"
         f"[0:a]highpass=f=40,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]")
    quando = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=random.randint(5, 600))
    out = f"{LOTE}/videos/{cp['arquivo']}"
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-t", f"{R.CAPA_DUR}", "-i", capa,
         "-filter_complex", v, "-map", "[vv]", "-map", "[a]",
         "-map_metadata", "-1", "-map_chapters", "-1",
         "-metadata", f"creation_time={quando.strftime('%Y-%m-%dT%H:%M:%S.000000Z')}",
         "-metadata", f"title={cp['obra']}",
         "-metadata:s:v:0", "handler_name=VideoHandler", "-metadata:s:a:0", "handler_name=SoundHandler",
         "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-g", "60", "-bf", "2", "-maxrate", "5M", "-bufsize", "10M",
         "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-t", f"{dur:.3f}", out])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "0.6", "-i", out, "-frames:v", "1", "-q:v", "2",
         f"{LOTE}/capas/{cp['arquivo'].replace('.mp4', '.jpg')}"])
    print(f"{cp['codigo']} -> {cp['arquivo']}: {dur:.1f}s", flush=True)
    return round(dur, 1)


if __name__ == "__main__":
    arq = f"{LOTE}/musica.json"
    copys = json.load(open(arq, encoding="utf-8"))
    so = set(sys.argv[1:])
    wd = os.environ["REESTRUTURAR_SCR"]
    for p in (wd, f"{LOTE}/videos", f"{LOTE}/capas"):
        os.makedirs(p, exist_ok=True)
    for i, cp in enumerate(copys):
        if so and cp["codigo"] not in so:
            continue
        R.PAL.clear(); R.PAL.update(R.PALETAS[(i + 3) % len(R.PALETAS)])
        cp["paleta"] = R.PAL["nome"]
        cp["segundos"] = monta(cp, wd)
        json.dump(copys, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
