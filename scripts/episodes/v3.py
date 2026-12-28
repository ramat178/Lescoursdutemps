from outils import texte
NOM = "dans_la_tranchee_v3_musique"
LETTRE = [1, 3, 6, 8, 10, 13, 16]
TEXTE = texte(3, {**{i: .45 for i in LETTRE[1:]}, 2: .35, 19: .5, 20: .5})
EFFET = {f"s{i}": ",highpass=f=190,lowpass=f=4300" for i in LETTRE}   # voix de la lettre, un peu etouffee
LENT = {**{f"s{i}": .76 for i in LETTRE}, "s10": .86, "s11": .8, "s12": .73, "s15": .76, "s17": .74}
CALME = ["s15", "s17"]
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    r = [("papier", d(i) - .2) for i in LETTRE] + [("souffle", d(i) - .15, .14) for i in (2, 4, 7, 9, 11, 14, 17)] + [("choc", d(i) - .1) for i in (2, 11, 14, 17)]
    t = d(11)
    while t < d(12, .5): r.append(("obus", t, .10)); t += .55
    return r + [("tampon", d(18, .7)), ("souffle", d(19) - .2)] + [("tic", d(9, .1) + i * .3, .05) for i in range(9)]
# La lettre = violoncelle seul et doux. « En vrai » = tambours et canons au loin, de plus en plus forts jusqu'a Verdun et au gaz
MUSIQUE = dict(bpm=76, niveau=-16, accords=[(40, 55, 59), (36, 55, 60), (33, 52, 57), (35, 51, 54)],
    plan=lambda P: (lambda a, z: [(0, "ns"), (a(2), "npr"), (a(3, .3), "ns"), (a(4), "nopr"), (a(6, .3), "ns"), (a(7), "nogr"), (a(8, .3), "ns"), (a(9), "nogr"),
        (a(10, .3), "ns"), (a(11), "noOGrc"), (a(12), "noGr"), (a(13, .3), "ns"), (a(14), "nopc"), (z(15), ""), (a(16, .3), "ns"), (a(17), "nd"), (a(18), "nop"), (a(19, .3), "nogmr"), (a(20, .3), "nop")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = [("papier", max(0, av(i, .34)), .10) for i in LETTRE] + [("passage", av(i, .12), .08) for i in (4, 7, 9)] + [("impact", av(2, .14), .26), ("impact", av(11, .14), .40), ("impact", av(14, .14), .30)]
    r += [("obus", d(11, .15 + .2 * k), .10) for k in range(5)] + [("tic", d(9, .1) + i * .3, .025) for i in range(9)]
    return r + [("montee", av(11, .05), .06, 1.0), ("tampon", d(18, .7), .28), ("passage", av(19, .12), .09)]
