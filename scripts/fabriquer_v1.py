"""Video 1 complete. Usage : outils_voix/Scripts/python scripts/fabriquer_v1.py planche | rendu"""
import json, subprocess, sys, tempfile, threading, time, wave
SANS = "--sans-mention" in sys.argv; sys.argv = [a for a in sys.argv if a != "--sans-mention"]; mode = sys.argv[1]; NOM = sys.argv[2] if len(sys.argv) > 2 else "tom"; sys.argv = ["fabriquer.py", "V1", NOM]
import numpy as np
import fabriquer as F
SR = F.SR

def son(tl, voix):
    n = int(tl["dur"] * SR); m = np.zeros(n); R = np.random.default_rng(3); P = {s["id"]: s for s in tl["segs"]}
    def add(t0, x):
        a = int(t0 * SR); d = max(0, -a); x = x[d:]; a = max(0, a); x = x[:max(0, n - a)]; m[a:a + len(x)] += x
    T = lambda d: np.arange(int(d * SR)) / SR
    def choc(t, v=.4): x = T(.6); add(t, v * np.sin(6.2832 * (50 * x + 4 * (1 - np.exp(-x * 25)))) * np.exp(-x * 8) + v * .3 * R.uniform(-1, 1, len(x)) * np.exp(-x * 45))
    def tic(t, v=.16): x = T(.06); add(t, v * np.sin(6.2832 * 1400 * x) * np.exp(-x * 100))
    def souffle(t): x = T(.4); add(t - .2, .10 * np.diff(R.uniform(-1, 1, len(x) + 1)) * np.sin(np.pi * x / .4) ** 2)
    def obus(t, v): x = T(1.4); b = np.convolve(R.uniform(-1, 1, len(x)), np.ones(220) / 220, "same"); add(t, v * 9 * b * np.exp(-x * 3.2))
    # nappe grave tres discrete, plus sombre pendant le passage sur le genocide
    t = np.arange(n) / SR; env = np.clip(t / 2, 0, 1) * np.clip((tl["dur"] - t) / 2, 0, 1)
    acc = [(110, 164.8, 220), (98, 146.8, 196), (87.3, 130.8, 174.6), (98, 146.8, 246.9)]
    for i, a in enumerate(acc * 9):
        t0 = i * 4.0
        if t0 > tl["dur"]: break
        x = T(5.0); w = np.sin(np.pi * x / 5) ** 1.2
        add(t0 - .5, .016 * w * sum(np.sin(6.2832 * f * x) + .4 * np.sin(6.2832 * f * 1.003 * x) for f in a))
    k0, k1 = P["k2"]["start"], P["k2"]["end"]
    m *= env * (1 - .55 * ((t > k0) & (t < k1)))
    for i, f in enumerate((0, .36, .68)): choc(P["i1"]["start"] + (P["i1"]["end"] - P["i1"]["start"]) * f - .05, .32)
    for i in ("p1", "o1", "k1", "a1"): choc(P[i]["start"] - .1, .38)
    for i in ("i3", "p2", "o2", "o3", "r1", "f1", "f2"): souffle(P[i]["start"] - .15)
    for a in ("p1", "o1"):
        for j in range(3): tic(P[a]["end"] + .15 + j * .42)
    x = P["p3"]["start"]
    while x < P["p3"]["end"] - .5: obus(x, .11); x += .909
    for j in range(int((P["o3"]["start"] - P["o2"]["start"]) / .55)): x = T(.12); add(P["o2"]["start"] + j * .55, .05 * np.sin(6.2832 * 620 * x) * np.exp(-x * 45))
    d = P["f1"]["end"] - P["f1"]["start"]; choc(P["f1"]["start"] + d * .76, .6)
    for s, v in zip(tl["segs"], voix): add(s["start"], np.asarray(v, float) / 32768 * .95)
    out = (32000 * np.tanh(m)).astype("<i2"); c = F.TRAVAIL / f"son_V1_{NOM}.wav"
    with wave.open(str(c), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    return c

def tranche(tl, a, b, sortie):
    """Rend les images [a, b[ dans un fichier video sans son."""
    fini = threading.Event(); etat = {"n": 0, "err": None}
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-c:v", "libx264", "-threads", "3", "-preset", "medium", "-crf", "19",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(sortie)], stdin=subprocess.PIPE)
    srv = F.serveur(tl, ff, etat, fini)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        ch = F.chrome(prof, f"http://127.0.0.1:{srv.server_port}/scene.html?clip=V1&de={a}&a={b}"); ok = fini.wait(2700); ch.terminate(); ch.wait(); time.sleep(.5)
    ff.stdin.close(); ff.wait(); srv.shutdown()
    if not ok or etat["err"] or ff.returncode or etat["n"] != b - a: raise RuntimeError(f"tranche {a}-{b} : {etat}")

F.TRAVAIL.mkdir(exist_ok=True)
tl, voix = F.minutage("V1"); tl["mention"] = not SANS; (F.TRAVAIL / f"minutage_V1_{NOM}.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
print("duree", tl["dur"], [(s["id"], round(s["start"], 1)) for s in tl["segs"]])
if mode == "planche":
    pts = []
    for s in tl["segs"]: pts += [s["start"] + (s["end"] - s["start"]) * .55, s["end"] - .05]
    fini = threading.Event(); etat = {"n": 0, "err": None}; srv = F.serveur(tl, None, etat, fini)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        ch = F.chrome(prof, f"http://127.0.0.1:{srv.server_port}/scene.html?clip=V1&liste=" + ",".join(f"{p:.2f}" for p in pts)); fini.wait(60); ch.terminate(); ch.wait(); time.sleep(.5)
    print(etat)
else:
    n = round(tl["dur"] * 30); m = n // 2; err = []
    def go(*a):
        try: tranche(*a)
        except Exception as e: err.append(e)
    A, B = F.TRAVAIL / "v1_a.mp4", F.TRAVAIL / "v1_b.mp4"
    th = [threading.Thread(target=go, args=(tl, 0, m, A)), threading.Thread(target=go, args=(tl, m, n, B))]; [x.start() for x in th]
    piste = son(tl, voix); [x.join() for x in th]
    if err: raise SystemExit(err)
    (F.TRAVAIL / "liste.txt").write_text("file 'v1_a.mp4'\nfile 'v1_b.mp4'\n"); F.SORTIE.mkdir(exist_ok=True); fin = F.SORTIE / f"video1_guerre_totale_voix_{NOM}{'_v3' if SANS else ''}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(F.TRAVAIL / "liste.txt"), "-i", str(piste), "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
    print("ok", fin)
