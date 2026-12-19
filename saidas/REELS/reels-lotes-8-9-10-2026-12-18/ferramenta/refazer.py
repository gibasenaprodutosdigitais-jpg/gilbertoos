"""Refaz um reel com outra headline de capa, sem mexer no resto. Guarda a troca em capas-ajustadas.json
(aplicar no copys.json quando o montar_reels.py terminar). Uso: python3 refazer.py g63 "ETIQUETA::Headline|*marcada*" """
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from capa_viral import png_capa_viral
spec = importlib.util.spec_from_file_location("pub", os.path.join(AQUI, "../../cortes-reestruturados-numero-1/ferramenta/reestruturar_publicado.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P); R = P.R
R.png_capa = lambda texto, path, **kw: png_capa_viral(texto, path, R.PAL)
fonte, capa = sys.argv[1], sys.argv[2]
copys = json.load(open(os.path.join(os.path.dirname(AQUI), "copys.json"), encoding="utf-8"))
i, cp = next((i, c) for i, c in enumerate(copys) if c["fonte"] == fonte)
cp["capa"] = capa
R.PAL.clear(); R.PAL.update(R.PALETAS[i % len(R.PALETAS)])
P.monta(cp)
aj = os.path.join(os.path.dirname(AQUI), "capas-ajustadas.json")
d = json.load(open(aj)) if os.path.exists(aj) else {}
d[fonte] = capa; json.dump(d, open(aj, "w"), ensure_ascii=False, indent=1)
