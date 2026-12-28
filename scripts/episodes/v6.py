from outils import texte
NOM = "1917_tout_craque_v3_musique"
TEXTE = texte(6, {2: .5, 6: .55, 9: .55, 12: .5, 14: .6, 17: .5, 19: .55, 20: .5})
LENT = {"s3": .74, "s11": .74, "s17": .75}
CALME = ["s11"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("papier", d(i) - .2, .22) for i in (2, 6, 9, 14, 17)] + [("choc", max(0, d(i) - .32)) for i in (1, 9, 14)] + [("choc", d(4, .75)), ("tampon", d(8, .8)), ("choc", d(16, .5))]
    r += [("souffle", d(i) - .1) for i in (3, 5, 7, 8, 12, 18, 19)] + [("bulle", d(*a)) for a in ((10, .15), (10, .45), (10, .72), (15, .35), (15, .55), (15, .8), (13, .5))]
    return r + [("obus", d(8) + i * .5, .08) for i in range(4)]
# Le calendrier de 1917 : tic-tac entre les mois, marche qui se casse aux mutineries, violoncelle pour les fusilles, puis revolution en novembre
MUSIQUE = dict(bpm=88, niveau=-16, accords=[(35, 50, 54), (31, 50, 55), (40, 55, 59), (30, 49, 58)],
    plan=lambda P: (lambda a, z: [(0, "nopt"), (a(2, .3), "npt"), (a(3), "nop"), (a(4), "nogm"), (a(6, .4), "nogmt"), (a(8), "noGr"), (z(8), ""), (a(9, .3), "pt"), (a(10), "nop"), (a(11), "ns"), (a(12, .3), "nogt"),
        (a(13), "nog"), (z(13), ""), (a(14, .3), "noOGmc"), (a(15), "noOgm"), (a(16), "noGc"), (a(17, .3), "ns"), (a(18), "nogm"), (a(19, .3), "noOGm"), (a(20, .3), "npt")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = [("papier", av(i, .4), .12) for i in (2, 6, 9, 14, 17)] + [("impact", av(i, .14), v) for i, v in ((4, .24), (9, .30), (14, .40), (16, .26))] + [("impact", d(4, .75), .24), ("tampon", d(8, .8), .28)]
    r += [("obus", d(8) + i * .7, .08) for i in range(3)] + [("message", d(*a), .06) for a in ((10, .15), (10, .45), (10, .72), (15, .35), (15, .55), (15, .8))]
    return r + [("montee", av(14, .05), .07, 1.0)] + [("passage", av(i, .12), .08) for i in (5, 7, 12, 18, 19)]
