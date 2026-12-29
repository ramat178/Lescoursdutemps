"""Test de la liaison avec Buffer, en LECTURE SEULE : compte les reseaux relies. Ne cree, ne programme et ne publie rien.
La cle vient du secret GitHub BUFFER_API_KEY. Le depot est public : ni la cle, ni l'e-mail, ni les noms complets ne sont affiches."""
import json, os, sys, urllib.error, urllib.request

def demande(cle, question, variables=None):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": question, "variables": variables or {}}).encode(),
                               {"Authorization": f"Bearer {cle}", "Content-Type": "application/json", "User-Agent": "outil-video/1.0"})
    try:
        with urllib.request.urlopen(r, timeout=30) as rep: d = json.load(rep)
    except urllib.error.HTTPError as e:
        sys.exit({401: "Buffer refuse la cle (401) : elle est fausse, incomplete ou expiree.", 403: "Il manque une permission a la cle (403).",
                  429: "Trop de demandes (429) : reessayer plus tard."}.get(e.code, f"Buffer repond une erreur {e.code}."))
    except urllib.error.URLError as e: sys.exit(f"Buffer ne repond pas : {e.reason}")
    if d.get("errors"): sys.exit("Buffer refuse la demande : " + " ; ".join(e.get("message", "?") for e in d["errors"]))
    return d["data"]

def cache(nom): return (nom or "?")[:2] + "***"

if __name__ == "__main__":
    cle = os.environ.get("BUFFER_API_KEY", "").strip()
    if not cle: sys.exit("Le secret BUFFER_API_KEY n'existe pas encore dans le depot.")
    orgs = demande(cle, "query { account { organizations { id } } }")["account"]["organizations"]
    print("Cle acceptee. Espaces Buffer :", len(orgs)); vus = set()
    for o in orgs:
        for c in demande(cle, "query($o: OrganizationId!) { channels(input: { organizationId: $o }) { name service } }", {"o": o["id"]})["channels"]:
            vus.add(c["service"].lower()); print("  relie :", c["service"], cache(c["name"]))
    manque = [s for s in ("tiktok", "instagram", "youtube") if s not in vus]
    print("Manque encore : " + ", ".join(manque) if manque else "Les 3 reseaux sont relies.")
