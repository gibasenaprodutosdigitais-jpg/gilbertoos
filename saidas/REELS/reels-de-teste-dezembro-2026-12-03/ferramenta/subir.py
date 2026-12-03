"""Sobe um bloco de vídeos para a Zernio e grava a publicUrl no plano.json.

Entrada: um arquivo com uma linha por vídeo, no formato  nome-do-arquivo.mp4<TAB>uploadUrl<TAB>publicUrl
(as URLs vêm de media_get_media_presigned_url, que vale 1 hora).
Confere o código de cada envio (200) e se a publicUrl responde 200 com video/mp4; refaz uma vez o que falhar.

Uso: python3 subir.py <bloco.tsv>
"""
import json, os, subprocess, sys

LOTE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLANO = f"{LOTE}/plano.json"


def put(arq, url):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "900", "-X", "PUT",
                        "-H", "Content-Type: video/mp4", "-H", "Expect:", "--upload-file", arq, url],
                       capture_output=True, text=True)
    return r.stdout.strip()


def confere(url):
    r = subprocess.run(["curl", "-sI", "-o", "/dev/null", "-w", "%{http_code} %{content_type}", url],
                       capture_output=True, text=True)
    return r.stdout.strip()


plano = json.load(open(PLANO, encoding="utf-8"))
por_nome = {os.path.basename(p["arquivo"]): p for p in plano}
erros = 0
for linha in open(sys.argv[1], encoding="utf-8"):
    if not linha.strip():
        continue
    nome, up, pub = linha.rstrip("\n").split("\t")
    p = por_nome[nome]
    cod = put(p["arquivo"], up)
    if cod != "200":
        cod = put(p["arquivo"], up)
    ok = confere(pub)
    if cod == "200" and ok.startswith("200") and "video/mp4" in ok:
        plano = json.load(open(PLANO, encoding="utf-8"))  # relê: outro passo pode ter gravado IDs no meio tempo
        for q in plano:
            if os.path.basename(q["arquivo"]) == nome:
                q["url"] = pub
        json.dump(plano, open(PLANO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"ok   {nome}", flush=True)
    else:
        erros += 1
        print(f"ERRO {nome}: envio {cod}, conferência {ok}", flush=True)
print(f"fim: {erros} erro(s)")
