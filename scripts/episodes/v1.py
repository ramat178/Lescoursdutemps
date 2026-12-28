"""Musique et effets de la video 1 (textes : script_video1.py, images : video1.js)."""
# Les trois objets : pelle = canons au loin, obus = enclume d'usine, cle = violoncelle seul. Tout se rejoint sur « guerre totale »
MUSIQUE = dict(bpm=92, niveau=-16, accords=[(36, 51, 55), (32, 51, 56), (41, 53, 56), (31, 50, 59)],
    plan=lambda P: (lambda a, z: [(0, "np"), (a("i3"), "nop"), (z("i3", -1.6), "nogm"), (z("p1"), "p"), (a("p2"), "nor"), (a("p3"), "noGr"), (z("p3"), "np"), (z("o1"), "p"), (a("o2"), "nogme"),
        (a("k1", .4), "ns"), (a("k2", .4), "nd"), (z("k2"), ""), (a("r1", .3), "nogm"), (a("a1", .3), "nd"), (a("a2"), "ns"), (a("f1", .45), "noOGmc"), (a("f2", .4), "nop")])(lambda i, s=.2: P[i]["start"] - s, lambda i, s=.1: P[i]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[i]["start"] + (P[i]["end"] - P[i]["start"]) * f; av = lambda i, s=.24: P[i]["start"] - s
    r = [("impact", max(0, d("i1", f) - .1), .26) for f in (0, .36, .68)] + [("impact", av(i, .2), .32) for i in ("p1", "o1", "k1")]
    r += [("tic", d(i, 1) + .15 + j * .42, .07) for i in ("p1", "o1") for j in range(3)] + [("passage", av(i, .12), .09) for i in ("i3", "p2", "o2", "f2")] + [("papier", av("o3", .2), .08)]
    return r + [("montee", av("f1", .1), .07, 1.2), ("impact", av("f1", .14), .34), ("impact", d("f1", .76), .36), ("cloche", av("a1", .3), .07)]
