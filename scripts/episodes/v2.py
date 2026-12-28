from outils import texte
NOM = "1914_engrenage_v2"
TEXTE = texte(2, {13: .3, 14: .3, 15: .5, 16: .45, 18: .5, 19: .5})
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("bulle", d(*a)) for a in ((1, .5), (2, .1), (2, .35), (2, .6), (3,), (4,), (4, .5), (6, .02), (8, .1), (14, .3))]
    r += [("ping", d(*a)) for a in ((7,), (9,), (10,), (11,), (12,), (13,), (13, .62), (14, .72))]
    r += [("choc", d(*a)) for a in ((7,), (11,), (13,), (13, .62), (14, .72), (16, .5))]
    r += [("tic", d(9, .55) + i * .22, .08) for i in range(8)] + [("souffle", d(17) - .1), ("souffle", d(18) - .1), ("souffle", d(18, .18), .2), ("souffle", d(19) - .2)]
    return r
# Musique : calme et cool au debut (le groupe de messages), tension apres l'attentat, silence quand tout bascule, puis retour au calme
MUSIQUE = dict(bpm=84, volume=.5, accords=[(33, 57, 60, 64, 67), (29, 57, 60, 64, 65), (36, 55, 60, 64, 67), (31, 55, 59, 62, 65)],
    plan=lambda P: [(0, "ca"), (P["s3"]["start"] - .2, "cabr"), (P["s6"]["end"] - .1, ""), (P["s8"]["start"] - .2, "t"), (P["s11"]["start"] - .2, "tr"), (P["s14"]["end"] + .1, ""), (P["s15"]["start"], "c"), (P["s15"]["end"], ""), (P["s17"]["start"] - .2, "tr"), (P["s17"]["end"], ""), (P["s18"]["start"] + 1.6, "ca"), (P["s19"]["start"] - .2, "cabr")])
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = [("clavier", av(3, .36), .05, 4), ("clavier", av(6, .36), .05, 4), ("clavier", av(15, .46), .05, 5)]
    r += [("message", d(*a), .10) for a in ((1, .5), (2, .1), (2, .35), (2, .6), (4, .5), (6, .02), (8, .1), (14, .3))]
    r += [("message", av(15), .10)] + [("recu", av(i), .11) for i in (8, 10, 12)] + [("vibreur", av(i, .34), .12) for i in (7, 9, 11, 13)]
    r += [("montee", av(7, .05), .07, 1.3), ("montee", av(16, .02), .08, 1.2), ("impact", av(7, .12), .40), ("impact", av(11, .14), .34), ("impact", av(13, .14), .34), ("impact", d(13, .6), .26), ("impact", d(14, .66), .26), ("impact", d(16, 1) + .04, .42)]
    r += [("horloge", d(9, .6) + i * .72, .06) for i in range(3)] + [("passage", av(i, .12), .10) for i in (5, 17, 19)]
    return r + [("allumette", av(18, .42), .10), ("feu", d(18, .45), .035, 2.6)]
