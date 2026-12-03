"""Grava o ID da Zernio no plano.json. Uso: python3 marcar.py <indice> <zernio_id> [<indice> <zernio_id> ...]"""
import json, os, sys
PLANO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/plano.json"
p = json.load(open(PLANO, encoding="utf-8"))
a = sys.argv[1:]
for i, z in zip(a[::2], a[1::2]):
    p[int(i)]["zernio_id"] = z
json.dump(p, open(PLANO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(1 for x in p if x.get("zernio_id")), "de", len(p), "agendados")
