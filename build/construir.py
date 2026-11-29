import json, re, sys
sys.path.insert(0, ".")
from datos import SEED, TABLAS
from ejercicios import MODULOS, E
from teoria import TEORIA
for e in E:
    sin_over = re.sub(r"OVER\s*\([^)]*\)", "", e["solucion"], flags=re.I)
    e["ordenado"] = "ORDER BY" in sin_over.upper()
html = open("plantilla.html", encoding="utf-8").read()
for k, v in {"__SEED__": SEED, "__MODULOS__": MODULOS, "__EJERCICIOS__": E, "__TABLAS__": TABLAS, "__TEORIA__": TEORIA}.items():
    html = html.replace(k, json.dumps(v, ensure_ascii=False))
assert "</script" not in SEED
open("../index.html", "w", encoding="utf-8").write(html)
print("ok", len(html), sum(e["ordenado"] for e in E))
