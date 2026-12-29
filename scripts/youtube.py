"""Programme les videos d'un lot sur YouTube avec Zernio (Buffer gratuit ne publie plus sur YouTube depuis le 29/12/2026).
Usage : python scripts/youtube.py                 lit la chaine reliee, ne publie rien
        python scripts/youtube.py NOM             essai a blanc du lot lots/NOM.json
        python scripts/youtube.py NOM VERIFIER    relit dans Zernio les videos du lot
        python scripts/youtube.py NOM PROGRAMMER  envoie et programme, seulement si le lot contient "valide": true
        python scripts/youtube.py NOM REMPLACER   change le fichier de videos deja programmees"""
import datetime as dt, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, urllib.error, urllib.parse, urllib.request
import publier as P
from buffer_test import cache, demande as buffer
URL = "https://zernio.com/api/v1"

def zernio(methode, chemin, corps=None, cle_unique=None):
    e = {"Authorization": f"Bearer {CLE}", "Content-Type": "application/json", "User-Agent": "outil-video/1.0"}
    if cle_unique: e["Idempotency-Key"] = cle_unique
    r = urllib.request.Request(URL + chemin, json.dumps(corps).encode() if corps is not None else None, e, method=methode)
    try:
        with urllib.request.urlopen(r, timeout=120) as rep: return json.load(rep)
    except urllib.error.HTTPError as x:
        try: m = json.load(x); m = m.get("error") or m.get("message") or ""
        except ValueError: m = ""
        sys.exit(f"Zernio refuse ({x.code}) {methode} {chemin.split('?')[0]} : {m}")
    except urllib.error.URLError as x: sys.exit(f"Zernio ne repond pas : {x.reason}")

def chaine():
    """La seule chaine YouTube reliee a Zernio. Verifie que c'est la meme que dans Buffer, pour ne jamais publier sur une autre chaine."""
    c = zernio("GET", "/accounts")["accounts"]; y = [a for a in c if a["platform"] == "youtube"]
    print("comptes relies a Zernio :", ", ".join(f"{a['platform']} {cache(a.get('displayName') or a.get('username'))}" for a in c) or "aucun")
    if len(y) != 1: sys.exit(f"Il faut une seule chaine YouTube dans Zernio, il y en a {len(y)}.")
    b = os.environ.get("BUFFER_API_KEY", "").strip(); o = buffer(b, "query { account { organizations { id } } }")["account"]["organizations"][0]["id"]
    ref = [x["serviceId"] for x in buffer(b, "query { channels(input: { organizationId: %s }) { service serviceId } }" % json.dumps(o))["channels"] if x["service"] == "youtube"]
    if len(ref) != 1 or f'"{ref[0]}"' not in json.dumps(y[0]): sys.exit("Impossible de confirmer que c'est la meme chaine YouTube que dans Buffer : rien n'est envoye.")
    if not y[0].get("isActive", True): sys.exit("La chaine YouTube est a reconnecter dans Zernio.")
    print("Chaine YouTube : la meme que dans Buffer."); return y[0]["_id"]

def lire():
    """Toutes les videos creees dans Zernio, sans filtre."""
    r, page = [], 1
    while True:
        d = zernio("GET", f"/posts?limit=100&page={page}"); r += d["posts"]
        if len(d["posts"]) < 100: return r
        page += 1

def repere(f): return "youtube-" + f     # une video ne sort qu'une fois sur YouTube
def meme(n, f, p):
    """La video de Zernio n est-elle la video f du lot ? Par repere, sinon par titre YouTube (double securite contre les doublons)."""
    return n.get("externalId") == repere(f) or (cible(n).get("platformSpecificData") or {}).get("title") == p["titre"]
def cible(n): return next((x for x in n.get("platforms", []) if x.get("platform") == "youtube"), {})

def relire(posts):
    notes, pb = lire(), 0; print("videos dans Zernio :", len(notes))
    with tempfile.TemporaryDirectory() as tmp:
        for f, _, h, p in posts:
            n = [x for x in notes if meme(x, f, p)]; ou = f"{h.astimezone(P.PARIS):%d/%m %H:%M} {f}"
            if len(n) != 1: print("PROBLEME", ou, f": {len(n)} trouvee"); pb += 1; continue
            n = n[0]; c = cible(n); s = c.get("platformSpecificData") or {}; faux = []
            if n["status"] not in ("scheduled", "publishing", "published"): faux.append(f"etat {n['status']} {c.get('errorMessage') or ''}")
            if not n.get("scheduledFor") or P.date(n["scheduledFor"]) != h: faux.append(f"heure {n.get('scheduledFor')}")
            if (n.get("content") or "").strip() != p["texte"].strip(): faux.append("texte different")
            if s.get("title") != p["titre"]: faux.append("titre different")
            if s.get("visibility", "public") != "public": faux.append("pas public")
            m = n.get("mediaItems") or []
            if len(m) != 1: faux.append(f"{len(m)} fichiers")
            else:
                subprocess.run(["gh", "release", "download", "videos", "-p", f, "-D", tmp], check=True); a = (pathlib.Path(tmp) / f).read_bytes()
                try:
                    with urllib.request.urlopen(urllib.request.Request(m[0]["url"], headers={"User-Agent": "outil-video/1.0"}), timeout=120) as rep: b = rep.read()
                    if hashlib.sha256(a).digest() != hashlib.sha256(b).digest(): faux.append("fichier video different")
                except urllib.error.URLError as x: faux.append(f"fichier illisible ({x})")
            print("PROBLEME" if faux else "ok", ou, n["status"], "; ".join(faux)); pb += bool(faux)
    if pb: sys.exit(f"{pb} probleme(s).")
    print(f"Tout est bon : {len(posts)} videos verifiees.")

def creer(f, h, p, d, compte, ancien=None):
    """Envoie le fichier, efface l'ancienne version s'il y en a une, puis programme."""
    s = zernio("POST", "/media/presign", {"filename": f, "contentType": "video/mp4", "size": len(d)})
    try: urllib.request.urlopen(urllib.request.Request(s["uploadUrl"], d, {"Content-Type": "video/mp4"}, method="PUT"), timeout=300).close()
    except urllib.error.URLError as x: sys.exit(f"Envoi du fichier {f} rate : {x}")
    if ancien: zernio("DELETE", f"/posts/{ancien}"); print("ancienne version effacee :", f, flush=True)
    # categorie 27 = Education ; la cle unique depend du fichier, pour qu'une nouvelle version soit bien une nouvelle demande
    zernio("POST", "/posts", {"externalId": repere(f), "content": p["texte"], "mediaItems": [{"type": "video", "url": s["publicUrl"]}], "scheduledFor": h.strftime("%Y-%m-%dT%H:%M:%SZ"), "timezone": "Europe/Paris",
        "platforms": [{"platform": "youtube", "accountId": compte, "platformSpecificData": {"title": p["titre"], "visibility": "public", "madeForKids": False, "categoryId": "27", "defaultLanguage": "fr", "defaultAudioLanguage": "fr"}}]}, repere(f)[:180] + "-" + hashlib.sha256(d).hexdigest()[:16])
    print("programme : youtube", f, flush=True)

def principal(nom, mode):
    if not re.fullmatch(r"[a-z0-9-]+", nom): sys.exit("Nom de lot invalide.")
    lot = json.loads((P.RACINE / "lots" / f"{nom}.json").read_text(encoding="utf-8")); reel = mode in ("PROGRAMMER", "REMPLACER")
    if mode not in ("", "PROGRAMMER", "REMPLACER", "VERIFIER"): sys.exit("Mode inconnu.")
    if reel and lot.get("valide") is not True: sys.exit("Lot pas encore valide : rien n'est envoye.")
    lot["videos"] = [{"fichier": v["fichier"], "youtube": v["youtube"]} for v in lot["videos"] if "youtube" in v]
    presents = {a["name"]: a["size"] for a in json.loads(subprocess.run(["gh", "release", "view", "videos", "--json", "assets"], capture_output=True, text=True, check=True).stdout)["assets"]}
    posts, err = P.verifier(lot, presents, dt.datetime.now(P.UTC)); posts.sort(key=lambda x: x[2]); compte = chaine()
    if mode == "VERIFIER": return relire(posts)
    notes = [n for n in lire() if n["status"] != "failed"]; deja = {x[0] for x in posts if any(meme(n, x[0], x[3]) for n in notes)}; reste = [x for x in posts if x[0] not in deja]
    for f, _, h, _ in posts: print(f"{h.astimezone(P.PARIS):%d/%m/%Y %H:%M}  youtube   {f}" + ("  (deja dans Zernio)" if f in deja else ""))
    if err:
        m = "A corriger avant l'envoi :\n- " + "\n- ".join(err)
        if reel: sys.exit(m)
        print(m)
    if not reel: print(f"Essai a blanc termine : {len(reste)} videos a programmer, rien n'a ete envoye."); return
    anciens = {}
    if mode == "REMPLACER":
        for f, _, h, p in posts:
            n = [x for x in notes if meme(x, f, p)]
            if len(n) != 1 or n[0]["status"] != "scheduled": sys.exit(f"{f} : il faut une seule video encore programmee dans Zernio. Rien n'a ete change.")
            anciens[f] = n[0]["_id"]
        reste = posts
    with tempfile.TemporaryDirectory() as tmp:
        for f, _, h, p in reste:
            subprocess.run(["gh", "release", "download", "videos", "-p", f, "-D", tmp], check=True); d = (pathlib.Path(tmp) / f).read_bytes()
            creer(f, h, p, d, compte, anciens.get(f))

if __name__ == "__main__":
    CLE = os.environ.get("ZERNIO_API_KEY", "").strip()
    if not CLE: sys.exit("Le secret ZERNIO_API_KEY n'existe pas encore dans le depot.")
    if len(sys.argv) > 1 and sys.argv[1]: principal(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
    else: chaine()
