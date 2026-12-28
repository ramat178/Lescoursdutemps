from outils import texte
NOM = "arriere_tient_le_front_v2"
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
