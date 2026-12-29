"""Affiche les champs acceptes par Buffer (lecture seule), pour verifier publier.py. Usage : python buffer_schema.py Type1 Type2 ..."""
import json, os, sys
from buffer_test import demande
T = "name kind ofType { name kind ofType { name kind ofType { name } } }"
def nom(t): return nom(t["ofType"]) + ("!" if t["kind"] == "NON_NULL" else "[]") if t.get("ofType") else t["name"]
for x in sys.argv[1:]:
    d = demande(os.environ["BUFFER_API_KEY"].strip(), "query { __type(name: %s) { kind fields { name type { %s } } inputFields { name defaultValue type { %s } } enumValues { name } possibleTypes { name } } }" % (json.dumps(x), T, T))["__type"]
    if not d: print(x, ": inconnu"); continue
    print(x, d["kind"], ":", ", ".join([f"{c['name']}: {nom(c['type'])}" for c in (d["inputFields"] or d["fields"] or [])] + [v["name"] for v in (d["enumValues"] or []) + (d["possibleTypes"] or [])]))
