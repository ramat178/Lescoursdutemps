from outils import texte
NOM = "dans_la_tranchee_v2"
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
