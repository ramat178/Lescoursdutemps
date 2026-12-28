from outils import texte
NOM = "arriere_tient_le_front_v3_musique"
Q = {1: 2, 3: 4, 10: 11, 12: 13, 14: 15}     # question -> reponse
TEXTE = texte(4, {**{r: .95 for r in Q.values()}, **{q: .45 for q in Q if q > 1}, 16: .5, 17: .5, 18: .6})
LENT = {"s2": .75, "s8": .73, "s13": .71, "s18": .76}
CALME = ["s18"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = []
    for q, a in Q.items():
        r += [("bulle", d(q)), ("tic", d(q, 1) + .15), ("tic", d(q, 1) + .42), ("tic", d(q, 1) + .69), ("tampon", d(a) + .02)] + ([("juste", d(a) + .1)] if a == 11 else [])
    r += [("souffle", d(*x)) for x in ((2, .2), (4, .2), (5,), (6,), (7,), (9,), (13, .2), (15, .2), (16,), (17,))] + [("tic", d(8, .45) + i * .13, .06) for i in range(16)]
    return r + [("bulle", d(9, f)) for f in (.38, .55, .72)] + [("papier", d(11, .3) + i * .22) for i in range(4)] + [("choc", d(16, .1)), ("choc", d(17, .6))]
# L'usine de guerre : question = tic-tac et pulsation, reponse = machines (enclume, cordes, marche). Fin grave : elle annonce la video 5
MUSIQUE = dict(bpm=104, niveau=-16, accords=[(31, 55, 58), (39, 55, 58), (36, 51, 55), (38, 54, 57)],
    plan=lambda P: (lambda a, z: [(0, "npt"), (a(2), "nogm"), (a(3, .3), "npt"), (a(4), "nogm"), (a(6), "nogme"), (a(7), "noOgme"), (a(9), "noGe"), (a(10, .3), "npt"), (a(11), "nogm"),
        (a(12, .3), "npt"), (a(13), "nop"), (a(14, .3), "npt"), (a(15), "nogm"), (a(16, .3), "ns"), (a(17, .3), "noOGmec"), (z(17), ""), (a(18, .4), "nd")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = []
    for q, a in Q.items(): r += [("tic", d(q, 1) + .13 + .24 * k, .08) for k in range(3)] + [("tampon", d(a) - .06, .30)]
    r += [("message", max(0, av(q, .2)), .08) for q in Q] + [("passage", av(i, .12), .08) for i in (5, 7, 16)] + [("tic", d(8, .45) + i * .13, .03) for i in range(16)]
    return r + [("papier", d(11, .3) + i * .22, .05) for i in range(4)] + [("impact", av(17, .14), .32), ("impact", d(17, .6), .28)]
