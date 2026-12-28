"""Fabrique un extrait : voix -> minutage -> bruitages -> images -> mp4.
Usage : python fabriquer.py A|C [provisoire|kokoro]
Aucune dependance a installer : Python, ffmpeg et Chrome suffisent."""
import array, http.server, json, math, os, pathlib, random, subprocess, sys, tempfile, threading, time, wave

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
TRAVAIL = RACINE / "travail"
SORTIE = RACINE / "extraits"
CHROME = os.environ.get("CHROME") or r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SR = 44100

def fichier_voix(dossier, ident):
    """Phrase enregistree : .wav si on vient de la refaire, sinon la copie compressee sans perte .flac."""
    w = dossier / f"{ident}.wav"; return w if w.exists() else dossier / f"{ident}.flac"

PERIODE = 14.0
sys.path.insert(0, str(ICI))
from script_video1 import V1
VOIX = sys.argv[2] if len(sys.argv) > 2 else "provisoire"   # ou "kokoro" : lit voix_kokoro/<id>.wav

# id, texte lu, sous-titre, pause avant (s), debut impose (s)
SCRIPTS = {
    "A": [
        ("a1", "Regarde cette route. Un camion vient de passer.", "Regarde cette route. Un camion vient de passer.", .35, None),
        ("a2", "En dix-neuf cent seize, près de Verdun, il en passe un toutes les quatorze secondes environ, jour et nuit.",
               "En 1916, près de Verdun, il en passe un toutes les 14\u00a0secondes environ, jour et nuit.", .25, None),
        ("a3", "Le prochain arrive...", "Le prochain arrive…", .3, 11.3),
        ("a4", "Et le voilà.", "Et le voilà.", 0, 14.15),
    ],
    "C": [
        ("c0", "Trois indices. À toi de trouver la bataille.", "Trois indices. À toi de trouver la bataille.", .15, None),
        ("c1", "Indice un, une pierre. Il en faut plus de sept cent mille tonnes, pour réparer une même route.",
               "Indice\u00a01, une pierre. Il en faut plus de 700\u00a0000\u00a0tonnes, pour réparer une même route.", .3, None),
        ("c2", "Indice deux, un obus. Chaque jour, mille cinq cents tonnes de munitions partent vers le front.",
               "Indice\u00a02, un obus. Chaque jour, 1\u00a0500\u00a0tonnes de munitions partent vers le front.", .35, None),
        ("c3", "Indice trois, un volant. Un camion passe toutes les quatorze secondes environ.",
               "Indice\u00a03, un volant. Un camion passe toutes les 14\u00a0secondes environ.", .35, None),
        ("c4", "Alors, tu as trouvé ?", "Alors, tu as trouvé\u00a0?", .35, None),
        ("c5", "C'est Verdun, en dix-neuf cent seize.", "C’est Verdun, en 1916.", 3.3, None),
    ],
}


SCRIPTS["V1"] = [(i, l, c, p, None) for i, l, c, p in V1]


def voix(ident, texte):
    """Renvoie des echantillons mono a SR. Remplacer cette fonction pour changer de voix."""
    t = TRAVAIL / f"{ident}.txt"; brut = TRAVAIL / f"{ident}_brut.wav"; net = TRAVAIL / f"{ident}.wav"
    t.write_text(texte, encoding="utf-8")
    if VOIX != "provisoire":
        brut = fichier_voix(RACINE / f"voix_{VOIX}", ident)
        if not brut.exists():
            raise SystemExit(f"Fichier de voix manquant : {brut}")
    else:
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ICI / "voix_windows.ps1"),
                        "-TextFile", str(t), "-OutFile", str(brut), "-Rate", "1.08"], check=True)
    coupe = "silenceremove=start_periods=1:start_threshold=-45dB"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(brut), "-af",
                    f"{coupe},areverse,{coupe.replace('-45dB', '-64dB')},areverse,highpass=f=70,loudnorm=I=-16:TP=-1.5,apad=pad_dur=0.04", "-ar", str(SR), "-ac", "1", str(net)], check=True)
    with wave.open(str(net)) as w:
        return array.array("h", w.readframes(w.getnframes()))


def minutage(clip):
    segs, sons, t = [], [], 0.0
    for ident, lu, sous, pause, impose in SCRIPTS[clip]:
        s = voix(ident, lu); d = len(s) / SR
        debut = impose if impose is not None else t + pause
        if debut < t:
            raise SystemExit(f"{ident} chevauche la phrase precedente ({debut:.2f} < {t:.2f})")
        segs.append(dict(id=ident, start=debut, end=debut + d, caption=sous)); sons.append(s); t = debut + d
    par = {s["id"]: s for s in segs}
    if clip == "A":
        a2 = par["a2"]
        marks = dict(period=PERIODE, night=a2["end"] - .95, mapOut=a2["end"] - 1.5)
        dur = PERIODE + 3.2
    elif clip == "V1":
        marks = {}; dur = t + 2.6
    else:
        for i in "123":
            s = par["c" + i]; s["reveal"] = s["start"] + (s["end"] - s["start"]) * .42
        rev = par["c5"]["start"] - .15
        marks = dict(think=par["c4"]["end"] + .1, reveal=rev)
        dur = par["c5"]["end"] + 1.6
    return dict(dur=round(dur, 3), segs=segs, marks=marks), sons


def mixer(clip, tl, sons):
    n = int(tl["dur"] * SR); m = array.array("d", bytes(8 * n)); r = random.Random(4)

    def ajoute(t0, d, f):
        a = int(t0 * SR)
        for i in range(max(0, -a), min(int(d * SR), n - a)):
            m[a + i] += f(i / SR)

    def tic(t0, v=.12, f=1500):
        ajoute(t0, .05, lambda x: v * math.sin(6.2832 * f * x) * math.exp(-x * 110))

    def choc(t0, v=.5):
        ajoute(t0, .5, lambda x: v * math.sin(6.2832 * (52 * x + 4 * (1 - math.exp(-x * 25)))) * math.exp(-x * 9))
        ajoute(t0, .12, lambda x: v * .35 * r.uniform(-1, 1) * math.exp(-x * 45))

    # vent leger, bruit filtre
    b = 0.0
    for i in range(n):
        b += .012 * (r.uniform(-1, 1) - b)
        m[i] += b * .30 * (1 + .4 * math.sin(i / SR * .9))
    if clip == "A":
        P = tl["marks"]["period"]
        for base in (0, P):
            etat = [0.0]
            def moteur(x, base=base, etat=etat):
                rel = x - 1.2 - .75                       # le camion passe au centre a 0,75 s
                env = math.exp(-(rel / 1.0) ** 2)
                f = 31 - 2.5 * math.tanh(rel * 1.6)
                ph = 6.2832 * f * x
                etat[0] += .09 * (r.uniform(-1, 1) - etat[0])
                return env * (.17 * math.sin(ph) + .13 * math.sin(2 * ph + .4) + .09 * math.sin(3 * ph) + .05 * math.sin(5 * ph)
                              + .5 * etat[0] * (.6 + .4 * math.sin(ph)))
            ajoute(base - 1.2, 4.6, moteur)
        for s in range(3, 14):
            tic(s, .20 if s >= 11 else .06, 1500 if s >= 11 else 1100)
    else:
        for i in ("c1", "c2", "c3"):
            s = next(x for x in tl["segs"] if x["id"] == i)
            choc(s["start"] - .1, .42); choc(s["reveal"], .16)
        t = tl["marks"]["reveal"]; k = t - 1
        while k >= tl["marks"]["think"] - .05:
            tic(k, .22); k -= 1
        choc(t, .75)
    for s, son in zip(tl["segs"], sons):
        a = int(s["start"] * SR)
        for i, v in enumerate(son):
            if a + i < n:
                m[a + i] += v / 32768 * .95
    fin = int(.25 * SR)
    out = array.array("h", (int(32000 * math.tanh(v * (min(1, (n - i) / fin)))) for i, v in enumerate(m)))
    chemin = TRAVAIL / f"son_{clip}_{VOIX}.wav"
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    return chemin


def images(clip, tl, son, sortie):
    fini = threading.Event(); etat = {"n": 0, "err": None}
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-i", str(son),
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-af", "loudnorm=I=-15:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(sortie)],
                          stdin=subprocess.PIPE)
    srv = serveur(tl, ff, etat, fini)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        ch = chrome(prof, f"http://127.0.0.1:{srv.server_port}/scene.html?clip={clip}")
        ok = fini.wait(3000); ch.terminate(); ch.wait(); time.sleep(1)
    ff.stdin.close(); ff.wait(); srv.shutdown()
    if not ok or etat["err"] or ff.returncode:
        raise SystemExit(f"Echec du rendu : {etat} ffmpeg={ff.returncode}")
    print(f"{etat['n']} images -> {sortie}")


def chrome(prof, url, *plus):
    return subprocess.Popen([CHROME, "--headless=new", f"--user-data-dir={prof}", "--no-first-run", "--disable-extensions",
                             "--disable-background-timer-throttling", *os.environ.get("CHROME_OPTIONS", "").split(), *plus, url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def serveur(tl, ff, etat, fini):
    verrou = threading.Lock()
    class S(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def rep(self, b=b"", typ="text/plain"):
            self.send_response(200); self.send_header("Content-Type", typ); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path.startswith("/scene.html"): self.rep((ICI / "scene.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path.startswith("/video1.js"): self.rep((ICI / "video1.js").read_bytes(), "text/javascript; charset=utf-8")
            elif self.path.startswith("/timeline"): self.rep(json.dumps(tl).encode(), "application/json")
            else: self.send_error(404)
        def do_POST(self):
            b = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            if self.path.startswith("/frame?i="):
                with verrou:                                  # une image renvoyee deux fois n'est ecrite qu'une fois
                    if int(self.path[9:]) == etat["n"]: ff.stdin.write(b); etat["n"] += 1
            elif self.path == "/planche": (TRAVAIL / "planche.jpg").write_bytes(b)
            elif self.path == "/error": etat["err"] = b.decode(errors="replace"); fini.set()
            elif self.path == "/done": fini.set()
            self.rep()
    class Serveur(http.server.ThreadingHTTPServer): request_queue_size = 128
    srv = Serveur(("127.0.0.1", 0), S)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


if __name__ == "__main__":
    clip = sys.argv[1]
    TRAVAIL.mkdir(exist_ok=True); SORTIE.mkdir(exist_ok=True)
    tl, sons = minutage(clip)
    (TRAVAIL / f"minutage_{clip}_{VOIX}.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tl, ensure_ascii=False))
    nom = {"A": "extrait_A_compteur", "C": "extrait_C_enquete"}[clip]
    images(clip, tl, mixer(clip, tl, sons), SORTIE / f"{nom}_voix_{VOIX}.mp4")
