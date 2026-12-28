"""Fabrique une video de la serie a partir de scripts/episodes/vN.py (texte, sons) et vN.js (images).
Usage : outils_voix/Scripts/python scripts/episode.py N voix [id ...] | planche [t1,t2,...] | rendu
vN.py contient : NOM, TEXTE = [(id, texte lu, sous-titre, pause avant)], et si besoin LENT = {id: vitesse}, SONS = fonction(P) -> [(type, seconde, volume)], CALME = [id, ...]
Types de sons : choc, tic, souffle, obus, cloche. La video 1 garde ses propres scripts."""
import importlib.util, json, pathlib, re, subprocess, sys, tempfile, threading, time, wave
N, mode, reste = sys.argv[1], sys.argv[2], sys.argv[3:]
sys.argv = ["fabriquer.py", "EP", "tom"]
import numpy as np
import fabriquer as F
EP = F.ICI / "episodes"; sys.path.insert(0, str(EP)); sp = importlib.util.spec_from_file_location("ep", EP / f"v{N}.py"); ep = importlib.util.module_from_spec(sp); sp.loader.exec_module(ep)
F.TRAVAIL = F.RACINE / "travail" / f"v{N}"; F.TRAVAIL.mkdir(parents=True, exist_ok=True); F.SORTIE.mkdir(exist_ok=True); F.VOIX = f"tom/v{N}"
SV = F.RACINE / "voix_tom" / f"v{N}"; SR = F.SR
# Mots que l'outil lit mal : prononciation imposee (la ponctuation doit rester dans les crochets)
DICO = {"Sarajevo": "saʁajevˈo", "ottoman": "ɔtomˈɑ̃", "Réponds": "ʁepˈɔ̃", "Lemkin": "lɛmkˈin", "diktat": "diktˈat", "emprunts": "ɑ̃pʁˈœ̃", "emprunt": "ɑ̃pʁˈœ̃", "combats": "kɔ̃bˈa", "Génocide": "ʒenosˈidə", "Autriche-Hongrie": "otʁˈiʃ ɔ̃ɡʁˈi", "austro-hongrois": "ostʁˈo ɔ̃ɡʁwˈa", "Alsace-Lorraine": "alzˈas loʁˈɛn", "quatre août": "kˈatʁə ˈut", **getattr(ep, "DICO", {})}
TIMBRE = "volume=-5dB,bass=g=4.5:f=170:w=0.7,equalizer=f=350:t=q:w=1:g=-1,treble=g=-1.5:f=7000"

def lecture(s):
    if re.search(r"\d", s): raise SystemExit(f"Chiffre dans le texte lu, a ecrire en lettres : {s}")
    s = s.replace("bolcheviks", "bolchéviks").replace("’", "'")
    for m, p in DICO.items(): s = re.sub(rf"\b([ldLD]')?{m}\b([.,:;?!])?", lambda x: f"[[{(x[1] or '')[:1].lower()}{p}{x[2] + ' ' if x[2] else ''}]]", s)
    return s

def dire(ids):
    from piper import PiperVoice, SynthesisConfig
    SV.mkdir(parents=True, exist_ok=True); v = PiperVoice.load(str(F.RACINE / "modeles_piper" / "fr_FR-tom-medium.onnx")); r = v.config.sample_rate
    for i, lu, _, _ in ep.TEXTE:
        if ids and i not in ids: continue
        s = lecture(lu); sil = np.zeros(int(.15 * r), np.int16)
        x = np.concatenate([p for c in v.synthesize(s, SynthesisConfig(length_scale=getattr(ep, "LENT", {}).get(i, .69))) for p in (c.audio_int16_array, sil)][:-1]); b = SV / f"{i}_brut.wav"
        with wave.open(str(b), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(x.tobytes())
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(b), "-af", TIMBRE + getattr(ep, "EFFET", {}).get(i, ""), str(SV / f"{i}.wav")], check=True); b.unlink()
        ph = "".join("".join(p) for p in v.phonemize(s)); print(f"{i} {len(x) / r:5.2f} s", ph, "<<< LU EN ANGLAIS ?" if re.search("[ɹʌŋɪʊθðæ]|ɑ(?!\u0303)", ph) else "")

def prendre(i):
    """Comme F.voix, mais garde la fin des mots : une consonne finale douce (« genocide ») passait sous le seuil de coupe."""
    c = "silenceremove=start_periods=1:start_threshold=%ddB"; net = F.TRAVAIL / f"{i}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(F.fichier_voix(SV, i)), "-af", f"{c % -50},areverse,{c % -64},areverse,highpass=f=70,loudnorm=I=-16:TP=-1.5,apad=pad_dur=0.04", "-ar", str(SR), "-ac", "1", str(net)], check=True)
    with wave.open(str(net)) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16)

def minutage():
    segs, sons, t = [], [], 0.0
    for i, lu, st, pause in ep.TEXTE:
        s = prendre(i); a = t + pause; t = a + len(s) / SR; segs.append(dict(id=i, start=a, end=t, caption=st)); sons.append(s)
    tl = dict(dur=round(t + getattr(ep, "FIN", 2.6), 3), segs=segs, marks={}, mention=False)
    (F.TRAVAIL / "minutage.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8"); return tl, sons

def son(tl, voix):
    n = int(tl["dur"] * SR); m = np.zeros(n); R = np.random.default_rng(3); P = {s["id"]: s for s in tl["segs"]}; T = lambda d: np.arange(int(d * SR)) / SR
    def add(t0, x):
        a = int(t0 * SR); x = x[max(0, -a):]; a = max(0, a); x = x[:max(0, n - a)]; m[a:a + len(x)] += x
    def choc(t, v=.38): x = T(.6); add(t, v * np.sin(6.2832 * (50 * x + 4 * (1 - np.exp(-x * 25)))) * np.exp(-x * 8) + v * .3 * R.uniform(-1, 1, len(x)) * np.exp(-x * 45))
    def tic(t, v=.16): x = T(.06); add(t, v * np.sin(6.2832 * 1400 * x) * np.exp(-x * 100))
    def souffle(t, v=.10): x = T(.4); add(t - .2, v * np.diff(R.uniform(-1, 1, len(x) + 1)) * np.sin(np.pi * x / .4) ** 2)
    def obus(t, v=.11): x = T(1.4); add(t, v * 9 * np.convolve(R.uniform(-1, 1, len(x)), np.ones(220) / 220, "same") * np.exp(-x * 3.2))
    def cloche(t, v=.12): x = T(2.2); add(t, v * sum(k * np.sin(6.2832 * f * x) * np.exp(-x * d) for f, k, d in ((392, 1, 1.8), (786, .5, 2.6), (1180, .3, 4))))
    def ping(t, v=.10): x = T(.5); add(t, v * np.sin(6.2832 * 880 * x) * np.exp(-x * 14)); add(t + .09, v * np.sin(6.2832 * 1318 * x) * np.exp(-x * 11))
    def bulle(t, v=.14): x = T(.09); add(t, v * np.sin(6.2832 * (420 * x + 2600 * x * x)) * np.sin(np.pi * x / .09))
    def papier(t, v=.16): x = T(.28); add(t, v * R.uniform(-1, 1, len(x)) * np.sin(np.pi * x / .28) ** 3 * (.6 + .4 * np.sin(6.2832 * 23 * x)))
    def tampon(t, v=.5): choc(t, v); x = T(.05); add(t, .25 * R.uniform(-1, 1, len(x)) * np.exp(-x * 80))
    def juste(t, v=.09): x = T(.7); [add(t + i * .1, v * np.sin(6.2832 * f * x) * np.exp(-x * 7)) for i, f in enumerate((523, 659, 784))]
    t = np.arange(n) / SR; acc = [(110, 164.8, 220), (98, 146.8, 196), (87.3, 130.8, 174.6), (98, 146.8, 246.9)]
    for i in range(int(tl["dur"] / 4) + 1 if getattr(ep, "NAPPE", True) else 0):
        x = T(5.0); add(i * 4 - .5, .016 * np.sin(np.pi * x / 5) ** 1.2 * sum(np.sin(6.2832 * f * x) + .4 * np.sin(6.2832 * f * 1.003 * x) for f in acc[i % 4]))
    m *= np.clip(t / 2, 0, 1) * np.clip((tl["dur"] - t) / 2, 0, 1)
    for i in getattr(ep, "CALME", []): m *= 1 - .55 * ((t > P[i]["start"]) & (t < P[i]["end"]))
    f = dict(choc=choc, tic=tic, souffle=souffle, obus=obus, cloche=cloche, ping=ping, bulle=bulle, papier=papier, tampon=tampon, juste=juste)
    for nom, *a in getattr(ep, "SONS", lambda P: [])(P): f[nom](*a)
    for s, v in zip(tl["segs"], voix): add(s["start"], np.asarray(v, float) / 32768 * .95)
    c = F.TRAVAIL / "son.wav"
    with wave.open(str(c), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((32000 * np.tanh(m)).astype("<i2").tobytes())
    return c

def son2(tl, voix):
    """Son avec musique et effets (musique.py). Volume regle d'un seul coup : la musique ne remonte pas dans les pauses."""
    import musique as M
    P = {s["id"]: s for s in tl["segs"]}; cfg = dict(ep.MUSIQUE); cfg["plan"] = cfg["plan"](P); m, v, mu = M.mixer(tl, voix, cfg, ep.SONS2(P))
    db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); par = np.abs(v) > 0
    print("musique sous la voix : %.1f dB" % (db(mu.mean(0)[par]) - db(v[par])))
    b, c = F.TRAVAIL / "son2_brut.wav", F.TRAVAIL / "son2.wav"
    with wave.open(str(b), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m * .5, -1, 1).T * 32767).astype("<i2").tobytes())
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(b), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    g = -15 - float(re.findall(r"I:\s+(-[\d.]+) LUFS", e)[-1])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(b), "-af", f"volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false", "-ar", "48000", str(c)], check=True); return c

def servir(tl, ff, etat, fini):
    """Meme serveur que la video 1, plus les images de l'episode. scene.html n'est pas modifie sur le disque."""
    srv = F.serveur(tl, ff, etat, fini); Base = srv.RequestHandlerClass
    class S(Base):
        def do_GET(self):
            js = "text/javascript; charset=utf-8"
            if self.path.startswith("/scene.html"):
                h = (F.ICI / "scene.html").read_text(encoding="utf-8"); a, b = '<script src="/video1.js"></script>', "clip==='V1'?drawV1"
                assert h.count(a) == 1 and h.count(b) == 1
                self.rep(h.replace(a, a + '<script src="/communs.js"></script><script src="/episode.js"></script>').replace(b, "clip==='EP'?drawEP:" + b).encode(), "text/html; charset=utf-8")
            elif self.path == "/communs.js": self.rep((EP / "communs.js").read_bytes(), js)
            elif self.path == "/episode.js": self.rep((EP / f"v{N}.js").read_bytes(), js)
            else: super().do_GET()
    srv.RequestHandlerClass = S; return srv

def ouvrir(tl, ff, suite, delai):
    fini = threading.Event(); etat = {"n": 0, "err": None}; srv = servir(tl, ff, etat, fini)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        ch = F.chrome(prof, f"http://127.0.0.1:{srv.server_port}/scene.html?clip=EP&{suite}"); ok = fini.wait(delai); ch.terminate(); ch.wait(); time.sleep(.5)
    srv.shutdown()
    if not ok or etat["err"]: raise RuntimeError(f"images : ok={ok} {etat}")
    return etat["n"]

def tranche(tl, a, b, sortie):
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-threads", "3", "-preset", "medium", "-crf", "19",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(sortie)], stdin=subprocess.PIPE)
    try: n = ouvrir(tl, ff, f"de={a}&a={b}", 2700)
    finally: ff.stdin.close(); ff.wait()
    if ff.returncode or n != b - a: raise RuntimeError(f"tranche {a}-{b} : {n} images, ffmpeg {ff.returncode}")

def controle(f):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height:format=duration,size", "-of", "compact", str(f)], capture_output=True, text=True).stdout
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "silencedetect=n=-45dB:d=1.3,ebur128=peak=true", "-vf", "blackdetect=d=0.3", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    print(p.strip()); print("\n".join(l.strip() for l in e.split("Summary:")[-1].splitlines() if re.search(r"\b(I|Peak):", l)))
    print("silences > 1,3 s :", re.findall(r"silence_start: ([\d.]+)", e), "| ecrans noirs :", re.findall(r"black_start:([\d.]+)", e))

if mode == "voix": dire(reste)
else:
    tl, voix = minutage(); print("duree", tl["dur"], [(s["id"], round(s["start"], 1)) for s in tl["segs"]])
    if mode == "planche":
        pts = [float(x) for x in reste[0].split(",")] if reste else [p for s in tl["segs"] for p in (s["start"] + (s["end"] - s["start"]) * .5, s["end"] - .05)]
        ouvrir(tl, None, "liste=" + ",".join(f"{p:.2f}" for p in pts), 90); print(F.TRAVAIL / "planche.jpg")
    elif mode == "son":          # nouveau son sur les images deja montees : son FICHIER_IMAGES NOM_DE_SORTIE
        fin = F.SORTIE / reste[1]; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(F.SORTIE / reste[0]), "-i", str(son2(tl, voix)), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(fin)], check=True); print("ok", fin); controle(fin)
    elif mode == "rendu":
        n = round(tl["dur"] * 30); m = n // 2; err = []; A, B = F.TRAVAIL / "a.mp4", F.TRAVAIL / "b.mp4"
        def go(*a):
            try: tranche(*a)
            except Exception as e: err.append(e)
        th = [threading.Thread(target=go, args=x) for x in ((tl, 0, m, A), (tl, m, n, B))]; [x.start() for x in th]
        piste = (son2 if hasattr(ep, "MUSIQUE") else son)(tl, voix); [x.join() for x in th]
        if err: raise SystemExit(err)
        (F.TRAVAIL / "liste.txt").write_text("file 'a.mp4'\nfile 'b.mp4'\n"); fin = F.SORTIE / f"video{N}_{ep.NOM}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(F.TRAVAIL / "liste.txt"), "-i", str(piste), "-c:v", "copy", *([] if hasattr(ep, "MUSIQUE") else ["-af", "loudnorm=I=-15:TP=-1.5"]), "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
        print("ok", fin); controle(fin)
