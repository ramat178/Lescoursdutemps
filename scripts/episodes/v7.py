from outils import texte
NOM = "gagner_la_guerre_rater_la_paix_v3_musique"
TEXTE = texte(7, {4: .55, 9: .55, 11: .45, 16: .5, 17: .5, 19: .55, 20: .6})
LENT = {"s5": .73, "s7": .75, "s12": .75, "s14": .75, "s15": .77}
CALME = ["s5", "s6"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("obus", d(1) + i * .45, .09) for i in range(int((d(4) - d(1)) / .45))] + [("cloche", d(4, .25), .11), ("cloche", d(4, .6), .11)]
    r += [("papier", d(*a), .2) for a in ((9, .3), (20,), (20, .72))] + [("souffle", d(i) - .1) for i in (2, 5, 8, 17, 18, 19)] + [("souffle", d(i) - .12, .14) for i in (11, 12, 14, 15)]
    return r + [("choc", d(7, .4 + i * .14), .25) for i in range(4)] + [("choc", d(3, .7)), ("tampon", d(16, .45)), ("choc", d(17, .85)), ("choc", d(18, .55))]
# Dernier assaut a pleine force, puis tout s'arrete a l'armistice. Le traite avance clause par clause, et la menace revient a la fin
MUSIQUE = dict(bpm=100, niveau=-16, accords=[(41, 56, 60), (37, 56, 61), (34, 53, 58), (36, 52, 55)],
    plan=lambda P: (lambda a, z: [(0, "noOGmr"), (a(3), "noOGmc"), (a(4, .45), ""), (z(4, -1.2), "n"), (a(5), "ns"), (a(7), "ncg"), (a(8), "ns"), (a(9, .3), "npt"), (a(11, .3), "nop"), (a(12), "nopt"), (a(14), "nogt"), (a(15), "nogm"),
        (a(16, .3), "nogc"), (a(17, .3), "ns"), (a(18), "nogm"), (a(19, .3), "nd"), (a(20, .4), "noOgm"), (z(20, -1.2), "nc")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = [("obus", d(1) + i * .9, .09) for i in range(int((d(3, .9) - d(1)) / .9))] + [("cloche", d(4, .25), .08), ("cloche", d(4, .6), .08)] + [("impact", d(7, .4 + i * .14), .18) for i in range(4)]
    r += [("papier", av(i, .34), .10) for i in (9, 11, 12, 14, 15, 20)] + [("passage", av(i, .12), .08) for i in (8, 17)] + [("tampon", d(16, .45), .30), ("impact", d(17, .85), .22), ("impact", d(18, .55), .28)]
    return r + [("montee", d(20, 1), .06, 1.4)]
