"""Monta os reels dos lotes 8, 9 e 10 com o motor dos cortes já editados e a capa viral (18/dez/2026).
Uso: REESTRUTURAR_BASE=<pasta do lote> REESTRUTURAR_SCR=<rascunho com publicados/ e transcricoes/> python3 montar_reels.py
Espera a transcrição de cada vídeo ficar pronta, na ordem do copys.json."""
import importlib.util, json, os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from capa_viral import png_capa_viral
MOTOR = os.path.join(AQUI, "../../cortes-reestruturados-numero-1/ferramenta/reestruturar_publicado.py")
spec = importlib.util.spec_from_file_location("pub", MOTOR); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
R = P.R
R.png_capa = lambda texto, path, **kw: png_capa_viral(texto, path, R.PAL)
arq = os.path.join(os.path.dirname(AQUI), "copys.json")
copys = json.load(open(arq, encoding="utf-8"))
for i, cp in enumerate(copys):
    if cp.get("segurado") or (cp.get("segundos") and os.path.exists(os.path.join(R.OUT, cp["arquivo"]))):
        continue
    tr = f"{P.TRANS}/{cp['fonte']}.json"
    while not (os.path.exists(tr) and os.path.getsize(tr) > 0):
        time.sleep(20)
    time.sleep(2)
    R.PAL.clear(); R.PAL.update(R.PALETAS[i % len(R.PALETAS)])
    cp["paleta"] = R.PAL["nome"]
    cp["segundos"] = P.monta(cp)
    json.dump(copys, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("FIM")
