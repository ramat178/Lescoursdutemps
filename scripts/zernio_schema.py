"""Affiche des morceaux de la documentation publique de Zernio (aucune cle necessaire). Usage : python zernio_schema.py "METHODE /chemin" NomDeSchema ..."""
import json, sys, urllib.request
D = json.load(urllib.request.urlopen(urllib.request.Request("https://zernio.com/openapi.json", headers={"User-Agent": "outil-video/1.0"}), timeout=60))
def suivre(x, n=0):
    """Remplace les renvois « $ref » et enleve les textes longs."""
    if isinstance(x, list): return [suivre(y, n) for y in x]
    if not isinstance(x, dict): return x
    if "$ref" in x:
        if n > 5: return x["$ref"]
        y = D
        for k in x["$ref"].split("/")[1:]: y = y[k]
        return suivre(y, n + 1)
    return {k: (v[:160] if k == "description" and isinstance(v, str) else suivre(v, n)) for k, v in x.items() if k not in ("example", "examples", "x-codeSamples")}
print("serveurs :", D.get("servers")); print("chemins :", [f"{m.upper()} {c}" for c, v in D["paths"].items() for m in v if any(s in c for s in ("/posts", "/accounts", "/media")) and len(c) < 45])
for a in sys.argv[1:]:
    if " " in a:
        m, c = a.split(); o = D["paths"][c][m.lower()]; print("\n##", a, "\n", json.dumps(suivre({"parameters": o.get("parameters"), "body": o.get("requestBody"), "200": {k: v for k, v in o["responses"].items() if k[0] == "2"}}), ensure_ascii=False)[:14000])
    else: print("\n##", a, "\n", json.dumps(suivre(D["components"]["schemas"].get(a, "inconnu")), ensure_ascii=False)[:6000])
