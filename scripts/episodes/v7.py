from outils import texte
NOM = "gagner_la_guerre_rater_la_paix_v2"
TEXTE = texte(7, {4: .55, 9: .55, 11: .45, 16: .5, 17: .5, 19: .55, 20: .6})
LENT = {"s5": .73, "s7": .75, "s12": .75, "s14": .75, "s15": .77}
CALME = ["s5", "s6"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("obus", d(1) + i * .45, .09) for i in range(int((d(4) - d(1)) / .45))] + [("cloche", d(4, .25), .11), ("cloche", d(4, .6), .11)]
    r += [("papier", d(*a), .2) for a in ((9, .3), (20,), (20, .72))] + [("souffle", d(i) - .1) for i in (2, 5, 8, 17, 18, 19)] + [("souffle", d(i) - .12, .14) for i in (11, 12, 14, 15)]
    return r + [("choc", d(7, .4 + i * .14), .25) for i in range(4)] + [("choc", d(3, .7)), ("tampon", d(16, .45)), ("choc", d(17, .85)), ("choc", d(18, .55))]
