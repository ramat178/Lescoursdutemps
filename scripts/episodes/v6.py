from outils import texte
NOM = "1917_tout_craque_v2"
TEXTE = texte(6, {2: .5, 6: .55, 9: .55, 12: .5, 14: .6, 17: .5, 19: .55, 20: .5})
LENT = {"s3": .74, "s11": .74, "s17": .75}
CALME = ["s11"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("papier", d(i) - .2, .22) for i in (2, 6, 9, 14, 17)] + [("choc", max(0, d(i) - .32)) for i in (1, 9, 14)] + [("choc", d(4, .75)), ("tampon", d(8, .8)), ("choc", d(16, .5))]
    r += [("souffle", d(i) - .1) for i in (3, 5, 7, 8, 12, 18, 19)] + [("bulle", d(*a)) for a in ((10, .15), (10, .45), (10, .72), (15, .35), (15, .55), (15, .8), (13, .5))]
    return r + [("obus", d(8) + i * .5, .08) for i in range(4)]
