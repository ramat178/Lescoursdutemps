"""Test de la liaison avec Buffer, en LECTURE SEULE : compte les reseaux relies. Ne cree, ne programme et ne publie rien.
La cle vient du secret GitHub BUFFER_API_KEY. Le depot est public : ni la cle, ni l'e-mail, ni les noms complets ne sont affiches."""
import json, os, sys, urllib.error, urllib.request

def demande(cle, question, essai=None, variables=None):
    """essai : nom d'une verification ; le resultat est affiche et le test continue meme en cas de refus."""
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": question, "variables": variables or {}}).encode(),
                               {"Authorization": f"Bearer {cle}", "Content-Type": "application/json", "User-Agent": "outil-video/1.0"})
    try:
        with urllib.request.urlopen(r, timeout=30) as rep: d = json.load(rep)
    except urllib.error.HTTPError as e:
        if essai: return print(essai, ": refusee, erreur", e.code)
        sys.exit({401: "Buffer refuse la cle (401) : elle est fausse, incomplete ou expiree.", 403: "Il manque une permission a la cle (403).",
                  429: "Trop de demandes (429) : reessayer plus tard."}.get(e.code, f"Buffer repond une erreur {e.code}."))
    except urllib.error.URLError as e: sys.exit(f"Buffer ne repond pas : {e.reason}")
    if essai: return print(essai, ":", "refusee, " + " ; ".join(e.get("message", "?") for e in d["errors"]) if d.get("errors") else "presente")
    if d.get("errors"): sys.exit("Buffer refuse la demande : " + " ; ".join(e.get("message", "?") for e in d["errors"]))
    return d["data"]

def droit_envoi(cle):
    """Demande vide au service de fichiers : elle est toujours refusee, donc aucun fichier n'est envoye. Seule la raison du refus compte."""
    r = urllib.request.Request("https://uploads.buffer.com/uploads/url", b"{}", {"Authorization": f"Bearer {cle}", "Content-Type": "application/json", "User-Agent": "outil-video/1.0"})
    try:
        with urllib.request.urlopen(r, timeout=30) as rep: return f"reponse inattendue {rep.status}"
    except urllib.error.HTTPError as e:
        try: d = json.load(e)
        except ValueError: d = {}
        if e.code == 403: return f"MANQUANTE ({d.get('error', '403')}, il faut : {d.get('requiredScopes')})"
        if e.code == 400: return "probablement presente (demande vide refusee pour son contenu, pas pour la permission)"
        return f"inconnue (erreur {e.code})"
    except urllib.error.URLError as e: return f"inconnue ({e.reason})"

def cache(nom): return (nom or "?")[:2] + "***"

if __name__ == "__main__":
    cle = os.environ.get("BUFFER_API_KEY", "").strip()
    if not cle: sys.exit("Le secret BUFFER_API_KEY n'existe pas encore dans le depot.")
    orgs = demande(cle, "query { account { organizations { id } } }")["account"]["organizations"]
    print("Cle acceptee. Espaces Buffer :", len(orgs)); vus = set()
    for o in orgs:
        for c in demande(cle, "query { channels(input: { organizationId: %s }) { name service } }" % json.dumps(o["id"]))["channels"]:
            vus.add(c["service"].lower()); print("  relie :", c["service"], cache(c["name"]))
    if orgs:
        demande(cle, 'query { assets(input: { organizationId: %s, ids: ["000000000000000000000000"] }) { edges { node { id } } } }' % json.dumps(orgs[0]["id"]), "Permission assets, lecture")
    print("Permission assets, ecriture :", droit_envoi(cle))
    manque = [s for s in ("tiktok", "instagram", "youtube") if s not in vus]
    print("Manque encore : " + ", ".join(manque) if manque else "Les 3 reseaux sont relies.")
