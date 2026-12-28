"""Musique de fond et effets sonores, entierement calcules ici : aucun son telecharge, donc aucun droit a payer.
Un episode l'active avec MUSIQUE = dict(bpm, accords, plan) et SONS2 = fonction(P) -> [(type, seconde, volume)].
plan = [(seconde, "couches")] ; les lettres des couches sont expliquees dans musique()."""
import re, subprocess, wave
import numpy as np
SR = 44100; TAU = 6.283185307
T = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def filtre(x, bas=None, haut=None, pente=2):
    """Garde les frequences entre bas et haut (Hz)."""
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6; h = np.ones_like(f)
    if haut: h /= np.sqrt(1 + (f / haut) ** (2 * pente))
    if bas: h /= np.sqrt(1 + (bas / f) ** (2 * pente))
    return np.fft.irfft(np.fft.rfft(x) * h, len(x))

def echo(st, duree=1.6, part=.2, graine=5):
    """Petite salle : adoucit les sons calcules et leur donne de la largeur."""
    R = np.random.default_rng(graine); n = st.shape[1]; k = T(duree); m = 1 << int(np.ceil(np.log2(n + len(k)))); out = st.copy()
    for c in (0, 1):
        ri = filtre(R.normal(size=len(k)), 180, 4200, 1) * np.exp(-k * 5.5 / duree); ri[:int(.012 * SR)] = 0; ri /= np.sqrt((ri ** 2).sum())
        out[c] += part * np.fft.irfft(np.fft.rfft(st[c], m) * np.fft.rfft(ri, m), m)[:n]
    return out

class Piste:
    def __init__(s, dur): s.x = np.zeros((2, int(dur * SR)))
    def add(s, t0, y, v=1.0, pan=0.0):
        a = int(t0 * SR); y = y[max(0, -a):]; a = max(0, a); y = y[:max(0, s.x.shape[1] - a)]
        for c, g in ((0, np.cos((pan + 1) * np.pi / 4)), (1, np.sin((pan + 1) * np.pi / 4))): s.x[c, a:a + len(y)] += v * g * 1.414 * y

def _cordes(m, d, voix=5, vib=.0035, coupe=1500, graine=1):
    """Pupitre de cordes : plusieurs archets legerement desaccordes."""
    R = np.random.default_rng(graine + m); x = T(d); y = np.zeros(len(x)); f0 = hz(m)
    for _ in range(voix):
        f = f0 * (1 + R.normal(0, .0028)); ph = TAU * f * x + f / 5.4 * vib * TAU * np.sin(TAU * R.uniform(4.8, 5.8) * x + R.uniform(0, 6)) + R.uniform(0, 6)
        y += 1.57 * (1 - 2 * np.mod(ph / TAU, 1))
    return filtre(y / voix, 60, coupe, 1)
def tenue(m, d, coupe=900): x = T(d); return _cordes(m, d, 5, .004, coupe) * np.minimum(x / .9, 1) ** 1.5 * np.clip((d - x) / .9, 0, 1)
def archet(m, fort):                    # note courte et nerveuse
    x = T(.34); R = np.random.default_rng(m); y = _cordes(m, .34, 4, 0, 1500 + 1300 * fort) + .35 * filtre(R.normal(size=len(x)), 700, 3500) * np.exp(-x * 60)
    return y * np.minimum(x / .012, 1) * np.exp(-x * 9)
def cuivre(m, d):                       # cuivres graves qui enflent
    x = T(d); e = np.minimum(x / (.45 * d), 1) ** 1.4 * np.clip((d - x) / (.3 * d), 0, 1); y = np.zeros(len(x))
    for k in (-.004, 0, .0045):
        for h in range(1, 13): y += np.sin(TAU * hz(m) * (1 + k) * h * x + h * k * 900) / h ** .8 * e ** (1 + .28 * h)
    return np.tanh(.7 * filtre(y / 3, 50, 1700, 1))
def tambour(R, fort=1.0):               # gros tambour de guerre
    x = T(1.1); return (np.sin(TAU * (58 * x + 2.6 * (1 - np.exp(-x * 26)))) + .45 * np.sin(TAU * (97 * x + 2 * (1 - np.exp(-x * 30)))) * np.exp(-x * 5)) * np.exp(-x * 5.2) + .5 * fort * filtre(R.normal(size=len(x)), 120, 1100) * np.exp(-x * 24)
def caisse(R, k=20):                    # caisse claire militaire
    x = T(.26); return filtre(R.normal(size=len(x)), 1100, 7000, 1) * np.exp(-x * k) + .55 * np.sin(TAU * (186 * x + .5 * (1 - np.exp(-x * 60)))) * np.exp(-x * 26)
def glas(m): x = T(4.5); return sum(a * np.sin(TAU * hz(m) * r * x) * np.exp(-x * k) for r, a, k in ((.5, .5, .7), (1, 1, 1), (1.19, .55, 1.4), (1.5, .35, 1.8), (2, .5, 2.2), (2.74, .22, 3.4), (4.07, .12, 5))) * np.minimum(x / .004, 1)

def solo(m, d):                         # violoncelle seul, qui chante
    x = T(d); return _cordes(m, d, 2, .006, 1500) * np.minimum(x / .16, 1) ** 1.3 * np.clip((d - x) / .35, 0, 1) * (.8 + .2 * np.sin(np.pi * x / d))
def enclume(m):                         # metal frappe, bruit d'usine
    x = T(.7); return sum(a * np.sin(TAU * hz(m) * r * x) * np.exp(-x * k) for r, a, k in ((1, 1, 9), (2.76, .6, 13), (5.4, .35, 20), (8.9, .15, 32))) * np.minimum(x / .001, 1)
def canon(R):                           # artillerie au loin
    x = T(2.4); return filtre(R.normal(size=len(x)), 35, 260) * np.minimum(x / .05, 1) * np.exp(-x * 2.1) * 2.2
def bois(f): x = T(.09); return np.sin(TAU * f * x) * np.exp(-x * 75)
# Melodie du violoncelle : (temps de depart, duree en temps, note de l'accord 0 basse 1 tierce 2 quinte), une phrase de 4 mesures
CHANT = [[(0, 3, 2), (3, 1, 1)], [(0, 2, 1), (2, 2, 2)], [(0, 1.5, 2), (1.5, .5, 1), (2, 2, 0)], [(0, 4, 1)]]

def musique(dur, bpm, accords, plan, graine=11):
    """accords = [(basse, tierce, quinte)] en notes MIDI. couches : n nappe grave, o cordes nerveuses, O pareil une octave plus haut,
    g gros tambours, G rythme de guerre complet, m caisse claire de marche, c cuivres, d glas, p pulsation,
    s violoncelle seul, e enclume d'usine, r canons au loin, t tic-tac de bois, vide = silence."""
    R = np.random.default_rng(graine); b = 60 / bpm; p, sec = Piste(dur), Piste(dur); memo = {}
    def garde(cle, f):
        if cle not in memo: memo[cle] = f()
        return memo[cle]
    def couches(t):
        c = ""
        for a, k in plan:
            if t >= a - .06: c = k
        return c
    def fin(t): return min([a for a, _ in plan if a > t + .06] + [dur])
    for i in range(int(dur / (4 * b)) + 1):
        t0 = i * 4 * b; bas, ti, qu = accords[i % len(accords)]
        for q in range(16):
            t = t0 + q * b / 4; c = couches(t); h = R.uniform(-.006, .006); fo = 1 if q % 8 == 0 else .72 if q % 4 == 0 else .5
            if not c: continue
            if ("n" in c or "c" in c) and (q == 0 or couches(t - b / 4) != c):
                d = min((16 - q) * b / 4 + .7, fin(t) - t + .5)
                if d > 1:
                    if "n" in c:
                        for m, pan, v in ((bas, 0, .075), (bas + 12, -.4, .05), (qu, .4, .035), (ti, .1, .03)): p.add(t, tenue(m, d), v, pan)
                    if "c" in c:
                        for m, pan in ((bas, 0), (bas + 7, -.25), (bas + 12, .25)): p.add(t, cuivre(m, min(d, 4 * b)), .055, pan)
            for L, o, v in (("o", 0, .15), ("O", 12, .11)):
                if L in c and q % 2 == 0:
                    n = (bas + 12, bas + 12, qu, bas + 12, ti, bas + 12, qu, ti)[q // 2] + o; ac = 1.0 if q in (0, 6, 12) else .62
                    p.add(t + h, garde(("a", n, ac), lambda: archet(n, ac)), v * ac, -.35 if o == 0 else .35)
            if "p" in c and q in (0, 2): sec.add(t, garde("pouls", lambda: filtre(tambour(R, 0), None, 160)), .16 if q == 0 else .09)
            if "g" in c and q in (0, 10, 12): p.add(t + h, tambour(R), .20 * (1 if q == 0 else .6), -.15)
            if "G" in c and q in (0, 3, 6, 8, 11, 12, 14): p.add(t + h, tambour(R), .23 * (1, .45, .6, .9, .45, .7, .5)[(0, 3, 6, 8, 11, 12, 14).index(q)], .2 * (-1) ** q)
            if "m" in c:
                if q in (4, 7, 8, 10, 12, 14, 15): p.add(t + h, caisse(R), .10 * (1 if q in (4, 12) else .5), .12)
                if q == 15 and i % 2:            # petit roulement avant la mesure suivante
                    for k in range(6): p.add(t - b / 2 + k * b / 8, caisse(R, 34), .022 + .011 * k, .12)
            if "d" in c and fin(t) - t > 2 and (couches(t - b / 4) != c or (q == 0 and i % 2 == 0 and t - max(a for a, _ in plan if a <= t + .06) > 2)): p.add(t, glas(bas + 24), .10, .1)
            if "s" in c:
                for k, l, v in CHANT[i % 4]:
                    if q == 4 * k:
                        m = (bas, ti, qu)[v]; m += 12 * int(np.ceil(max(0, 50 - m) / 12)); l = min(l * b + .25, fin(t) - t + .3)
                        if l > .4: p.add(t, solo(m, l), .10, .15)
            if "e" in c and q in (0, 6, 8, 14): p.add(t + h, garde(("e", q), lambda: enclume(74 if q in (0, 8) else 69)), .045 * (1 if q in (0, 8) else .55), .45)
            if "r" in c and q in ((2, 11) if i % 2 else (7,)): p.add(t + R.uniform(0, .2), canon(R), .13, R.uniform(-.6, .6))
            if "t" in c and q % 4 == 0: sec.add(t, garde(("t", q % 8), lambda: bois(1250 if q % 8 else 1650)), .05, -.3)
    y = echo(p.x, 2.6, .34) + sec.x; t = np.arange(y.shape[1]) / SR
    return y * np.clip(t / .3, 0, 1) * np.clip((dur - t) / 1.8, 0, 1)

class Effets(Piste):
    """Chaque effet est place juste avant le mot, jamais dessus."""
    def __init__(s, dur): super().__init__(dur); s.R = np.random.default_rng(21)
    def bruit(s, d, bas, haut): return filtre(s.R.normal(size=int(d * SR)), bas, haut)
    def passage(s, t, v=.10):           # glissement d'air, de gauche a droite
        x = T(.5); e = np.sin(np.pi * np.minimum(x / .5, 1)) ** 2.5; w = np.minimum(x / .5, 1); y = (s.bruit(.5, 300, 1500) * (1 - w) + s.bruit(.5, 1200, 5000) * w) * e
        s.add(t - .25, y * (1 - w), v, -.6); s.add(t - .25, y * w, v, .6)
    def montee(s, t, v=.10, d=1.6):     # tension qui monte puis s'arrete net
        x = T(d); w = x / d; s.add(t - d, (s.bruit(d, 800, 6000) * .5 + .5 * np.sin(TAU * (180 * x + 260 * x * x / d))) * w ** 2.6, v)
    def impact(s, t, v=.42):
        x = T(1.3); s.add(t, np.sin(TAU * (38 * x + 5 * (1 - np.exp(-x * 18)))) * np.exp(-x * 4.2) * np.minimum(x / .002, 1), v); s.add(t, s.bruit(.5, 120, 2200) * np.exp(-T(.5) * 13), v * .16)
    def message(s, t, v=.12):           # bulle envoyee
        x = T(.11); s.add(t, np.sin(TAU * (520 * x + 2400 * x * x)) * np.sin(np.pi * x / .11) ** 1.3, v, .15)
    def recu(s, t, v=.12):              # notification a deux notes, son de bois
        for k, m in ((0, 76), (.11, 83)): x = T(.55); s.add(t + k, np.sin(TAU * hz(m) * x) * np.exp(-x * 13) + .3 * np.sin(TAU * hz(m) * 3.93 * x) * np.exp(-x * 38), v, -.1)
    def vibreur(s, t, v=.10):
        for k in (0, .19): x = T(.14); s.add(t + k, np.tanh(2 * np.sin(TAU * 155 * x)) * np.sin(np.pi * x / .14) ** .5 * (1 + .4 * np.sin(TAU * 31 * x)), v * .6)
    def clavier(s, t, v=.05, n=5):      # frappe sur un telephone
        for i in range(n): x = T(.03); s.add(t + i * .085 + s.R.uniform(0, .02), s.bruit(.03, 1500, 7000) * np.exp(-x * 160) + .5 * np.sin(TAU * 1900 * x) * np.exp(-x * 220), v, .2)
    def horloge(s, t, v=.07):
        for k, f in ((0, 2300), (.36, 1750)): x = T(.05); s.add(t + k, np.sin(TAU * f * x) * np.exp(-x * 130) + .4 * s.bruit(.05, 2500, 9000) * np.exp(-x * 250), v)
    def allumette(s, t, v=.10):
        x = T(.9); s.add(t, s.bruit(.9, 1800, 9000) * (np.exp(-((x - .10) / .05) ** 2) + .45 * np.exp(-((x - .32) / .16) ** 2)), v)
    def feu(s, t, v=.05, d=3.0):
        x = T(d); s.add(t, s.bruit(d, 90, 700) * np.sin(np.pi * x / d), v)
        for _ in range(int(d * 9)): s.add(t + s.R.uniform(0, d), s.bruit(.02, 1500, 8000) * np.exp(-T(.02) * 260), v * s.R.uniform(.5, 2), s.R.uniform(-.6, .6))

    def tic(s, t, v=.06): x = T(.05); s.add(t, np.sin(TAU * 1400 * x) * np.exp(-x * 110) * np.minimum(x / .001, 1), v)
    def papier(s, t, v=.10):            # feuille que l'on tourne
        x = T(.3); s.add(t, s.bruit(.3, 900, 8000) * np.sin(np.pi * x / .3) ** 2 * (.6 + .4 * np.sin(TAU * 23 * x)), v, .1)
    def tampon(s, t, v=.30): s.impact(t, v); s.add(t, s.bruit(.06, 300, 4000) * np.exp(-T(.06) * 70), v * .4)
    def obus(s, t, v=.10): s.add(t, canon(s.R), v, s.R.uniform(-.5, .5))
    def cloche(s, t, v=.08, m=62): s.add(t, glas(m), v)

def mixer(tl, voix, cfg, sons):
    """Renvoie (stereo, musique seule). La musique baisse d'elle-meme sous la voix."""
    dur = tl["dur"]; n = int(dur * SR); v = np.zeros(n)
    for s, w in zip(tl["segs"], voix): a = int(s["start"] * SR); w = np.asarray(w, float)[:n - a] / 32768 * .95; v[a:a + len(w)] += w
    mu = musique(dur, cfg["bpm"], cfg["accords"], cfg["plan"])[:, :n]; ef = Effets(dur)
    for nom, *a in sons: getattr(ef, nom)(*a)
    k = int(.25 * SR); cs = np.cumsum(np.pad(v ** 2, (k // 2 + 1, k // 2))); env = np.sqrt(np.maximum(cs[k // 2 * 2 + 1:] - cs[:-(k // 2 * 2 + 1)], 0) / k); env = np.pad(env, (0, n - len(env)), "edge") if len(env) < n else env[:n]; baisse = 1 - .45 * np.clip(env / .05, 0, 1)
    mu = mu * baisse; par = np.abs(v) > 0; db = lambda x: 20 * np.log10(np.sqrt((filtre(x, 150, 4000) ** 2)[par].mean()) + 1e-9)
    niv = cfg.get("niveau", -16); mu *= 10 ** ((niv + db(v) - db(mu.mean(0))) / 20)
    fm, fv = filtre(mu.mean(0), 150, 4000), filtre(v, 150, 4000); xs, ys = [0], [1.0]     # phrase dite plus bas : la musique baisse aussi
    for s in tl["segs"]:
        a, b = int(s["start"] * SR), min(n, int(s["end"] * SR)); g = min(1, 10 ** ((niv + 1.5) / 20) * np.sqrt((fv[a:b] ** 2).mean() / ((fm[a:b] ** 2).mean() + 1e-12))); xs += [a, b]; ys += [g, g]
    mu *= np.interp(np.arange(n), xs, ys); mu = .16 * np.tanh(mu / .16); return v + mu + echo(ef.x, 1.0, .12)[:, :n], v, mu

def piste(tl, voix, ep, travail):
    """Ecrit le son complet d'un episode (voix, musique, effets) et renvoie le fichier.
    Volume regle d'un seul coup : la musique ne remonte pas dans les pauses."""
    P = {s["id"]: s for s in tl["segs"]}; cfg = dict(ep.MUSIQUE); cfg["plan"] = cfg["plan"](P); m, v, mu = mixer(tl, voix, cfg, ep.SONS2(P))
    db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); par = np.abs(v) > 0
    print("musique sous la voix : %.1f dB" % (db(mu.mean(0)[par]) - db(v[par])))
    b, c = travail / "son2_brut.wav", travail / "son2.wav"
    with wave.open(str(b), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m * .5, -1, 1).T * 32767).astype("<i2").tobytes())
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(b), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    g = -15 - float(re.findall(r"I:\s+(-[\d.]+) LUFS", e)[-1])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(b), "-af", f"volume={g:.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false", "-ar", "48000", str(c)], check=True); return c

def remplacer_son(images, son, sortie):
    """Nouveau son sur des images deja montees, sans les recompresser."""
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(images), "-i", str(son), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sortie)], check=True)
