"""A lancer une fois : verifie les polices, Chrome et ffmpeg, puis telecharge la voix. S'arrete si un element manque,
pour ne jamais fabriquer une video avec une autre police ou une autre voix."""
import hashlib, os, pathlib, shutil, sys, urllib.request
R = pathlib.Path(__file__).resolve().parent; manque = []
POLICES = {"bahnschrift.ttf": "sous-titres et textes", "impact.ttf": "grands titres", "georgia.ttf": "documents", "segoeui.ttf": "secours", "segoesc.ttf": "ecriture a la main (video 3)", "seguisym.ttf": "symboles (video 2)"}
D = pathlib.Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
for f, u in POLICES.items():
    ok = (D / f).exists(); print("ok   " if ok else "ABSENT", f, "-", u); manque += [] if ok else [f]
chrome = pathlib.Path(os.environ.get("CHROME") or r"C:\Program Files\Google\Chrome\Application\chrome.exe")
for nom, ok in (("Chrome", chrome.exists()), ("ffmpeg", shutil.which("ffmpeg")), ("ffprobe", shutil.which("ffprobe"))):
    print("ok   " if ok else "ABSENT", nom); manque += [] if ok else [nom]
BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/"
for f, h in (("fr_FR-tom-medium.onnx", "bf65074ccdeeeeaa832e75edb1c0a513c01c9a972bdf085ff8a6e71ea234fd41"), ("fr_FR-tom-medium.onnx.json", "2f7f885ad5a0aad802e3cc24e4f57239febdcb142b4876de5d238094674361cc")):
    p = R / "modeles_piper" / f; p.parent.mkdir(exist_ok=True)
    if not p.exists(): print("telechargement", f); urllib.request.urlretrieve(BASE + f, p)
    if hashlib.sha256(p.read_bytes()).hexdigest() != h: p.unlink(); manque.append(f"{f} (fichier different de celui choisi)")
    else: print("ok   ", f)
if manque: sys.exit("Il manque : " + ", ".join(manque))
print("Tout est pret.")
