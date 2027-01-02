"""Met un lot de videos dans Buffer, aux heures ecrites dans lots/NOM.json (heure de Paris).
Usage : python scripts/publier.py NOM            essai a blanc : verifie tout, n'envoie rien
        python scripts/publier.py NOM VERIFIER   relit dans Buffer les posts du lot : heure, texte, video
        python scripts/publier.py NOM REMPLACER  change le fichier video de posts deja programmes
        python scripts/publier.py NOM DEDOUBLONNER efface les copies en trop d'un post programme
        python scripts/publier.py NOM PROGRAMMER envoie et programme, seulement si le lot contient "valide": true
Le proprietaire valide chaque lot : ne jamais ecrire "valide": true sans son accord."""
import datetime as dt, json, os, pathlib, re, subprocess, sys, tempfile, time, urllib.error, urllib.request, zoneinfo
from buffer_test import demande as _demande
RACINE = pathlib.Path(__file__).resolve().parents[1]; PARIS = zoneinfo.ZoneInfo("Europe/Paris"); UTC = dt.timezone.utc
RESEAUX = ("tiktok", "instagram", "youtube")
TEXTE_MAX = dict(tiktok=2200, instagram=2200, youtube=5000)      # https://developers.buffer.com/guides/character-limits.md
q = json.dumps
def demande(question, variables=None): return _demande(CLE, question, variables=variables)

def quand(h): return dt.datetime.fromisoformat(h).replace(tzinfo=PARIS).astimezone(UTC)
def date(s): return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))

def verifier(lot, presents, maintenant):
    """Renvoie (posts, erreurs). Un post = (fichier, reseau, heure UTC, contenu)."""
    posts, err = [], []
    for v in lot["videos"]:
        f = v["fichier"]
        if f not in presents: err.append(f"{f} : absente du brouillon « videos »")
        elif presents[f] > 100_000_000: err.append(f"{f} : plus de 100 Mo")
        if not set(RESEAUX) & set(v): err.append(f"{f} : aucun reseau")
        for r in RESEAUX:
            if r not in v: continue
            p = v[r]; ou = f"{f} / {r}"; t = p.get("texte", ""); n = len(t) + (t.count("\n") if r == "instagram" else 0)
            try: h = quand(p["heure"])
            except (KeyError, ValueError): h = None; err.append(f"{ou} : heure absente ou mal ecrite (exemple 2027-01-05T18:00)")
            if h and h < maintenant + dt.timedelta(minutes=10): err.append(f"{ou} : heure deja passee ou trop proche")
            if not t.strip(): err.append(f"{ou} : texte vide")
            if n > TEXTE_MAX[r]: err.append(f"{ou} : texte trop long ({n} signes, maximum {TEXTE_MAX[r]})")
            if r == "youtube":
                if not 0 < len(p.get("titre", "")) <= 100: err.append(f"{ou} : titre absent ou plus long que 100 signes")
                if re.search("[<>]", p.get("titre", "") + t): err.append(f"{ou} : signes < et > interdits")
            if h: posts.append((f, r, h, p))
    cles = [(r, h) for _, r, h, _ in posts]
    err += [f"{r} : deux videos a la meme heure ({h.astimezone(PARIS):%d/%m %H:%M})" for r, h in sorted(set(c for c in cles if cles.count(c) > 1))]
    return posts, err

def details(r, p):
    """Reglages propres au reseau. Le signalement IA n'est envoye nulle part : choix du proprietaire de la chaine."""
    return {r: {"tiktok": {}, "instagram": {"type": "reel", "shouldShareToFeed": True},
                "youtube": {"type": "short", "title": p.get("titre"), "categoryId": "27", "privacy": "public", "madeForKids": False}}[r]}

def envoyer(fichier, org):
    """Envoie le mp4 a Buffer et attend qu'il soit pret. Renvoie son identifiant."""
    import base64
    b = lambda s: base64.b64encode(s.encode()).decode(); d = fichier.read_bytes()
    r = urllib.request.Request("https://uploads.buffer.com/uploads", d, {"Authorization": f"Bearer {CLE}", "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(d)), "Upload-Metadata": f"filename {b(fichier.name)},organizationId {b(org)}", "User-Agent": "outil-video/1.0"})
    try:
        with urllib.request.urlopen(r, timeout=300) as rep: a = json.load(rep)
    except urllib.error.HTTPError as e: sys.exit(f"Buffer refuse le fichier {fichier.name} (erreur {e.code}).")
    a = a.get("asset", a); ident, etat, pause = a["id"], a.get("status"), 5
    while etat != "ready":
        if etat == "failed" or pause > 60: sys.exit(f"Buffer n'arrive pas a preparer {fichier.name}.")
        time.sleep(pause); pause *= 2
        n = demande("query { assets(input: { organizationId: %s, ids: [%s] }) { edges { node { status } } } }" % (q(org), q(ident)))["assets"]["edges"]; etat = n[0]["node"]["status"] if n else "processing"
    return ident

def lire_posts(org, champs):
    """Tous les posts de Buffer. Sans filtre d'etat : avec certains filtres, Buffer a renvoye une liste vide (29/12/2026)."""
    r, suite = [], None
    while True:
        d = demande("query { posts(first: 100%s, input: { organizationId: %s }) { edges { node { id channelId dueAt createdAt %s } } pageInfo { hasNextPage endCursor } } }" % (f", after: {q(suite)}" if suite else "", q(org), champs))["posts"]
        r += [e["node"] for e in d["edges"]]
        if not d["pageInfo"]["hasNextPage"]: return r
        suite = d["pageInfo"]["endCursor"]

def heures(canaux, org):
    """Heure prevue et heure reelle d'envoi de chaque post de Buffer. Lecture seule, sans afficher les textes."""
    nom = {v: k for k, v in canaux.items()}
    for x in sorted(lire_posts(org, "status sentAt updatedAt via shareMode"), key=lambda x: (x["dueAt"] or "", x["channelId"])):
        d, e = [x[k] and date(x[k]) for k in ("dueAt", "sentAt")]
        print(f"{nom.get(x['channelId'], '?'):<9} prevu {d and d.astimezone(PARIS):%d/%m %H:%M:%S}" if d else f"{nom.get(x['channelId'], '?'):<9} sans heure", x["status"], f"envoye {e.astimezone(PARIS):%d/%m %H:%M:%S} (ecart {(e - d).total_seconds():.0f} s)" if d and e else "", "maj", x["updatedAt"], x["via"], x["shareMode"], "cree", x["createdAt"])

def decaler(posts, canaux, org):
    """Met les posts deja programmes a l'heure ecrite dans le lot. Un post est reconnu par sa page et son texte ; seule l'heure change."""
    notes, plan = lire_posts(org, "status text"), []
    for f, r, h, p in posts:
        n = [x for x in notes if x["channelId"] == canaux[r] and x["dueAt"] and x["text"].strip() == p["texte"].strip()]
        if len(n) != 1: sys.exit(f"{f} / {r} : {len(n)} posts avec ce texte, il en faut un. Rien n'a ete change.")
        if date(n[0]["dueAt"]) == h: continue
        if n[0]["status"] != "scheduled" or h <= dt.datetime.now(UTC): sys.exit(f"{f} / {r} : deja parti, ou nouvelle heure passee. Rien n'a ete change.")
        plan.append((f, r, h, n[0]["id"]))
    for f, r, h, i in plan:
        d = demande("mutation($e: EditPostInput!) { editPost(input: $e) { __typename ... on PostActionSuccess { post { id dueAt status } } ... on MutationError { message } } }",
            {"e": {"id": i, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": h.strftime("%Y-%m-%dT%H:%M:%S.000Z")}})["editPost"]
        if d["__typename"] != "PostActionSuccess": sys.exit(f"Buffer refuse {f} sur {r} : {d.get('message')}")
        print("decale :", r, f, f"{date(d['post']['dueAt']).astimezone(PARIS):%d/%m %H:%M}", d["post"]["status"], flush=True)
    print(len(plan), "post(s) decale(s).")

def stats(canaux, org):
    """Range les statistiques des posts sortis dans le brouillon « videos » (non public). Aucun chiffre dans le journal, car le depot est public."""
    nom = {v: k for k, v in canaux.items()}
    r = [{**x, "reseau": nom.get(x["channelId"])} for x in lire_posts(org, "status sentAt text externalLink metricsUpdatedAt metrics { type name value unit }") if x["status"] == "sent"]
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "stats-buffer.json"; f.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        subprocess.run(["gh", "release", "upload", "videos", str(f), "--clobber"], check=True)
    print("statistiques rangees pour", len(r), "posts ; avec chiffres :", sum(bool(x["metrics"]) for x in r))

def dedoublonner(posts, canaux, org):
    """Si un post du lot existe en plusieurs copies programmees (meme page, meme heure, meme texte), garde la premiere et efface les autres."""
    notes = lire_posts(org, "status text")
    for f, r, h, p in posts:
        n = sorted([x for x in notes if x["status"] == "scheduled" and x["channelId"] == canaux[r] and x["dueAt"] and date(x["dueAt"]) == h and x["text"].strip() == p["texte"].strip()], key=lambda x: x["createdAt"])
        for x in n[1:]:
            m = effacer(x["id"]); print(f"ECHEC {m} :" if m else "copie effacee :", r, f, x["createdAt"])

def relire(posts, canaux, org, tmp):
    """Compare chaque post du lot avec ce que Buffer a garde. Lecture seule."""
    champs = """status text schedulingType error { message } assets { source ... on VideoAsset { video { durationMs width height } } }
        metadata { ... on CommonPostMetadata { type } ... on YoutubePostMetadata { title privacy isAiGenerated } ... on TiktokPostMetadata { isAiGenerated } ... on InstagramPostMetadata { shouldShareToFeed isAiGenerated } }"""
    notes = lire_posts(org, champs); print("posts dans Buffer :", len(notes)); pb, memo = 0, {}
    for f, r, h, p in sorted(posts, key=lambda x: (x[2], x[1])):
        n = [x for x in notes if x["channelId"] == canaux[r] and x["dueAt"] and date(x["dueAt"]) == h]; ou = f"{h.astimezone(PARIS):%d/%m %H:%M} {r:<9} {f}"
        if len(n) != 1: print("PROBLEME", ou, f": {len(n)} post trouve"); pb += 1; continue
        n = n[0]; m = n["metadata"] or {}; faux = []
        if n["text"].strip() != p["texte"].strip(): faux.append("texte different")
        if n["status"] not in ("scheduled", "sending", "sent"): faux.append(f"etat {n['status']} {(n['error'] or {}).get('message', '')}")
        if n["schedulingType"] != "automatic": faux.append("envoi non automatique")
        if r == "youtube" and (m.get("title"), m.get("privacy")) != (p["titre"], "public"): faux.append("titre ou visibilite different")
        if m.get("isAiGenerated"): faux.append("signalement IA actif")
        if len(n["assets"]) != 1 or "video" not in n["assets"][0]: faux.append("pas une seule video")
        else:
            a = n["assets"][0]
            if f not in memo:
                subprocess.run(["gh", "release", "download", "videos", "-p", f, "-D", tmp], check=True); memo[f] = duree(pathlib.Path(tmp) / f)
            if abs(a["video"]["durationMs"] / 1000 - memo[f]) > .2 or (a["video"]["width"], a["video"]["height"]) != (1080, 1920): faux.append(f"video differente ({a['video']}, attendu {memo[f]:.1f} s)")
        print("PROBLEME" if faux else "ok", ou, n["status"], m.get("type"), "; ".join(faux)); pb += bool(faux)
    if pb: sys.exit(f"{pb} probleme(s).")
    print(f"Tout est bon : {len(posts)} posts verifies.")

def duree(f):
    """Duree d'un mp4 en secondes, lue dans son en-tete « mvhd »."""
    d = f.read_bytes(); i = d.index(b"mvhd") + 4; v1 = d[i] == 1; o = i + (20 if v1 else 12); n = 8 if v1 else 4
    return int.from_bytes(d[o + 4:o + 4 + n], "big") / int.from_bytes(d[o:o + 4], "big")

def creer(f, r, h, p, ident, canaux):
    """Programme un post. S'arrete si Buffer refuse."""
    e = {"text": p["texte"], "channelId": canaux[r], "schedulingType": "automatic", "mode": "customScheduled", "dueAt": h.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
         "needsApproval": False, "assets": [{"video": {"id": ident}}], "metadata": details(r, p)}
    d = demande("mutation($e: CreatePostInput!) { createPost(input: $e) { __typename ... on PostActionSuccess { post { id status } } ... on MutationError { message } } }", {"e": e})["createPost"]
    if d["__typename"] != "PostActionSuccess": sys.exit(f"Buffer refuse {f} sur {r} : {d.get('message')}. Les posts d'avant sont programmes ; relancer reprend ici.")
    print("programme :", r, f, d["post"]["status"], flush=True)

def effacer(ident):
    d = demande("mutation { deletePost(input: { id: %s }) { __typename ... on VoidMutationError { message } } }" % q(ident))["deletePost"]
    return "" if d["__typename"] == "DeletePostSuccess" else d.get("message") or "refus"

def remplacer(posts, canaux, org):
    """Remplace le fichier video de posts deja programmes : meme page, meme heure, meme texte. Le nouveau fichier est envoye avant d'effacer l'ancien post."""
    notes = lire_posts(org, "status text"); vieux = {}
    for f, r, h, p in posts:
        n = [x for x in notes if x["channelId"] == canaux[r] and x["dueAt"] and date(x["dueAt"]) == h]
        if len(n) != 1 or n[0]["status"] != "scheduled" or n[0]["text"].strip() != p["texte"].strip(): sys.exit(f"{f} / {r} : il faut un seul post programme a cette heure avec ce texte. Rien n'a ete change.")
        vieux[f, r] = n[0]["id"]
    with tempfile.TemporaryDirectory() as tmp:
        for f in dict.fromkeys(p[0] for p in posts):
            subprocess.run(["gh", "release", "download", "videos", "-p", f, "-D", tmp], check=True); ident = envoyer(pathlib.Path(tmp) / f, org)
            for _, r, h, p in [x for x in posts if x[0] == f]:
                m = effacer(vieux[f, r])
                if m: sys.exit(f"Impossible d'effacer l'ancien post {r} : {m}")
                print("ancien post efface :", r, f, flush=True); creer(f, r, h, p, ident, canaux)

def principal(nom, mode):
    if not re.fullmatch(r"[a-z0-9-]+", nom): sys.exit("Nom de lot invalide.")
    lot = json.loads((RACINE / "lots" / f"{nom}.json").read_text(encoding="utf-8")); reel = mode in ("PROGRAMMER", "REMPLACER")
    if reel and lot.get("valide") is not True: sys.exit("Lot pas encore valide : rien n'est envoye.")
    presents = {a["name"]: a["size"] for a in json.loads(subprocess.run(["gh", "release", "view", "videos", "--json", "assets"], capture_output=True, text=True, check=True).stdout)["assets"]}
    posts, err = verifier(lot, presents, dt.datetime.now(UTC))
    orgs = demande("query { account { organizations { id limits { scheduledPosts } } } }")["account"]["organizations"]
    if len(orgs) != 1: sys.exit("Un seul espace Buffer attendu.")
    org, maxi = orgs[0]["id"], orgs[0]["limits"]["scheduledPosts"]; canaux = {}
    for c in demande("query { channels(input: { organizationId: %s }) { id service isDisconnected isLocked } }" % q(org))["channels"]:
        if c["service"] in canaux: sys.exit(f"Deux pages {c['service']} reliees : je ne sais pas laquelle choisir.")
        canaux[c["service"]] = c["id"]
        if c["isDisconnected"] or c["isLocked"]: err.append(f"{c['service']} : page a reconnecter dans Buffer")
    err += [f"{r} : page non reliee a Buffer" for r in sorted({p[1] for p in posts} - set(canaux))]
    if mode == "REMPLACER":
        if err: sys.exit("A corriger :\n- " + "\n- ".join(err))
        return remplacer(posts, canaux, org)
    if mode == "DECALER":
        if lot.get("valide") is not True: sys.exit("Lot pas encore valide : rien n'est change.")
        return decaler(posts, canaux, org)
    if mode == "STATS": return stats(canaux, org)
    if mode == "HEURES": return heures(canaux, org)
    if mode == "DEDOUBLONNER": return dedoublonner(posts, canaux, org)
    if mode == "VERIFIER":
        with tempfile.TemporaryDirectory() as tmp: return relire(posts, canaux, org, tmp)
    # posts deja dans Buffer : evite de publier deux fois si on relance
    deja, attente = set(), {}
    for n in lire_posts(org, "status"):
        if n["status"] in ("scheduled", "sending", "sent", "needs_approval"):
            if n["dueAt"]: deja.add((n["channelId"], date(n["dueAt"])))
            if n["status"] != "sent": attente[n["channelId"]] = attente.get(n["channelId"], 0) + 1
    reste = [p for p in posts if (canaux.get(p[1]), p[2]) not in deja]
    for r in RESEAUX:
        n = attente.get(canaux.get(r), 0) + sum(p[1] == r for p in reste)
        if n > maxi: err.append(f"{r} : {n} posts en attente, Buffer en accepte {maxi}")
    for f, r, h, _ in sorted(posts, key=lambda p: p[2]): print(f"{h.astimezone(PARIS):%d/%m/%Y %H:%M}  {r:<10}{f}" + ("" if any(f == x[0] and r == x[1] and h == x[2] for x in reste) else "  (deja dans Buffer)"))
    if err:
        m = "A corriger avant l'envoi :\n- " + "\n- ".join(err)
        if reel: sys.exit(m)
        print(m + "\nEssai a blanc termine, rien n'a ete envoye."); return      # pas un echec : evite un e-mail d'alerte de GitHub
    if not reel: print(f"Essai a blanc reussi : {len(reste)} posts prets, rien n'a ete envoye."); return
    with tempfile.TemporaryDirectory() as tmp:
        for f in dict.fromkeys(p[0] for p in reste):
            subprocess.run(["gh", "release", "download", "videos", "-p", f, "-D", tmp], check=True); ident = envoyer(pathlib.Path(tmp) / f, org)
            for _, r, h, p in [x for x in reste if x[0] == f]:
                creer(f, r, h, p, ident, canaux)

if __name__ == "__main__":
    CLE = os.environ.get("BUFFER_API_KEY", "").strip()
    if not CLE: sys.exit("Secret BUFFER_API_KEY absent.")
    principal(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
