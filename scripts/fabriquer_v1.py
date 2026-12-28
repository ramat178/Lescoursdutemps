"""Video 1 complete. Usage : outils_voix/Scripts/python scripts/fabriquer_v1.py planche | rendu | son tom IMAGES.mp4 SORTIE.mp4 (change seulement le son)
Musique et effets : scripts/episodes/v1.py."""
import json, subprocess, sys, tempfile, threading, time
SANS = "--sans-mention" in sys.argv; sys.argv = [a for a in sys.argv if a != "--sans-mention"]; mode = sys.argv[1]; reste = sys.argv[3:]; NOM = sys.argv[2] if len(sys.argv) > 2 else "tom"; sys.argv = ["fabriquer.py", "V1", NOM]
import fabriquer as F, musique
sys.path.insert(0, str(F.ICI / "episodes")); import v1 as ep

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
elif mode == "son":
    fin = F.SORTIE / reste[1]; musique.remplacer_son(F.SORTIE / reste[0], musique.piste(tl, voix, ep, F.TRAVAIL), fin); print("ok", fin)
else:
    n = round(tl["dur"] * 30); m = n // 2; err = []
    def go(*a):
        try: tranche(*a)
        except Exception as e: err.append(e)
    A, B = F.TRAVAIL / "v1_a.mp4", F.TRAVAIL / "v1_b.mp4"
    th = [threading.Thread(target=go, args=(tl, 0, m, A)), threading.Thread(target=go, args=(tl, m, n, B))]; [x.start() for x in th]
    piste = musique.piste(tl, voix, ep, F.TRAVAIL); [x.join() for x in th]
    if err: raise SystemExit(err)
    (F.TRAVAIL / "liste.txt").write_text("file 'v1_a.mp4'\nfile 'v1_b.mp4'\n"); F.SORTIE.mkdir(exist_ok=True); fin = F.SORTIE / f"video1_guerre_totale_voix_{NOM}{'_v4_musique' if SANS else ''}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(F.TRAVAIL / "liste.txt"), "-i", str(piste), "-c:v", "copy", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(fin)], check=True)
    print("ok", fin)
