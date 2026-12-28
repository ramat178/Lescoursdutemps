"""Musique de fond et effets sonores, entierement calcules ici : aucun son telecharge, donc aucun droit a payer.
Un episode l'active avec MUSIQUE = dict(bpm, accords, plan) et SONS2 = fonction(P) -> [(type, seconde, volume)].
plan = [(seconde, "couches")] ; couches : c clavier, b basse, a arpege, r rythme, t tension, vide = silence."""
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

def clavier(m, d):
    """Piano electrique doux."""
    x = T(d + .5); f = hz(m); e = np.minimum(x / .008, 1) * np.exp(-x * 1.5) * np.clip((d + .5 - x) / .5, 0, 1)
    return e * (np.sin(TAU * f * x + 1.1 * np.exp(-x * 5) * np.sin(TAU * f * x)) + .10 * np.sin(TAU * f * 4 * x) * np.exp(-x * 12)) * (1 + .12 * np.sin(TAU * 4.6 * x))
def basse(m, d):
    x = T(d); f = hz(m); return np.minimum(x / .01, 1) * np.clip((d - x) / .08, 0, 1) * np.exp(-x * .9) * np.tanh(1.5 * (np.sin(TAU * f * x) + .28 * np.sin(TAU * 2 * f * x)))
def pince(m):
    x = T(.7); f = hz(m); return np.minimum(x / .003, 1) * (np.sin(TAU * f * x) * np.exp(-x * 9) + .35 * np.sin(TAU * 3 * f * x) * np.exp(-x * 22) + .12 * np.sin(TAU * 6.2 * f * x) * np.exp(-x * 45))
def grosse(): x = T(.32); return np.sin(TAU * (46 * x + 3.2 * (1 - np.exp(-x * 34)))) * np.exp(-x * 11)
def claire(R): x = T(.2); return filtre(R.normal(size=len(x)), 900, 6500) * np.exp(-x * 26) + .3 * np.sin(TAU * 190 * x) * np.exp(-x * 30)
def cymbale(R, k=70): x = T(.1); return filtre(R.normal(size=len(x)), 7000, 14000) * np.exp(-x * k)

def musique(dur, bpm, accords, plan, graine=11):
    R = np.random.default_rng(graine); b = 60 / bpm; p, sec = Piste(dur), Piste(dur)
    def couches(t):
        c = ""
        for a, k in plan:
            if t >= a - 1e-3: c = k
        return c
    for i in range(int(dur / (4 * b)) + 1):
        t0 = i * 4 * b; ac = accords[i % len(accords)]; bas = ac[0]
        for q in range(16):
            t = t0 + q * b / 4 + (b * .035 if q % 2 else 0) ; c = couches(t)
            if "c" in c and q in (0, 10):
                for j, m in enumerate(ac[1:]): p.add(t + j * .018, clavier(m, b * (2.4 if q == 0 else 1.4)), .085 * (1 if q == 0 else .7), (-.35, 0, .35, .15)[j % 4])
            if "b" in c and q in (0, 6, 10): sec.add(t, basse(bas, b * (1.3 if q == 0 else .8)), .20 if q == 0 else .14)
            if "a" in c and q % 2 == 0: p.add(t, pince(ac[1 + (q // 2 * 2 + i) % (len(ac) - 1)] + 12), .05 * R.uniform(.7, 1), .5 * (-1) ** (q // 2))
            if "r" in c:
                if q in (0, 7, 10): sec.add(t, grosse(), .30 if q == 0 else .2)
                if q in (4, 12): p.add(t, claire(R), .075)
                if q % 2 == 0 or R.random() < .25: sec.add(t, cymbale(R), .045 * R.uniform(.5, 1), .3)
            if "t" in c:
                sec.add(t, basse(bas + (12 if q % 4 == 2 else 0), b * .2), .13 if q % 4 == 0 else .085)
                if q == 0:
                    x = T(4 * b + .6)
                    for m, pan in ((bas + 24, -.5), (bas + 31, .5)): p.add(t, filtre(sum(np.sin(TAU * hz(m) * k * z * x) / k for k in (1, 2, 3, 4, 5) for z in (1, 1.004)), None, 900) * np.minimum(x / .5, 1) * np.clip((4 * b + .6 - x) / .6, 0, 1), .020, pan)
    y = echo(p.x) + sec.x; t = np.arange(y.shape[1]) / SR
    return y * np.clip(t / .8, 0, 1) * np.clip((dur - t) / 1.8, 0, 1)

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

def mixer(tl, voix, cfg, sons):
    """Renvoie (stereo, musique seule). La musique baisse d'elle-meme sous la voix."""
    dur = tl["dur"]; n = int(dur * SR); v = np.zeros(n)
    for s, w in zip(tl["segs"], voix): a = int(s["start"] * SR); w = np.asarray(w, float)[:n - a] / 32768 * .95; v[a:a + len(w)] += w
    mu = musique(dur, cfg["bpm"], cfg["accords"], cfg["plan"])[:, :n]; ef = Effets(dur)
    for nom, *a in sons: getattr(ef, nom)(*a)
    k = int(.25 * SR); cs = np.cumsum(np.pad(v ** 2, (k // 2 + 1, k // 2))); env = np.sqrt(np.maximum(cs[k // 2 * 2 + 1:] - cs[:-(k // 2 * 2 + 1)], 0) / k); env = np.pad(env, (0, n - len(env)), "edge") if len(env) < n else env[:n]; baisse = 1 - .45 * np.clip(env / .05, 0, 1)
    mu = mu * baisse * cfg.get("volume", 1.0); return v + mu + echo(ef.x, 1.0, .12)[:, :n], v, mu
