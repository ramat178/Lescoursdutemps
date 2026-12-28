from outils import reperes, texte
NOM = "1929_dominos"
DICO = {'dettes': 'dˈɛt', 'énormes': 'enˈɔʁm', 'démocraties ont': 'demɔkʁasˈi ɔ̃', 'banques et': 'bˈɑ̃k e', 'semblent': 'sˈɑ̃bl', 'extrémistes en': 'ɛkstʁemˈist ɑ̃'}
TEXTE = texte(8, {2: .55, 4: .5, 7: .6, 12: .5, 14: .5, 15: .65, 17: .6, 18: .6}, .4)
LENT = {'s14': 0.74}
# Tension qui monte : chaque domino qui tombe frappe un peu plus fort
MUSIQUE = dict(bpm=98, niveau=-16, accords=[(33, 52, 57), (29, 53, 57), (38, 53, 57), (28, 52, 56)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2, .4), "ns"), (a(3), "nop"), (a(4, .4), "nogm"), (a(5), "nop"), (a(6), "npt"), (d(6, .97), "p"), (a(7), "nd"), (d(7, .72), "noGr"), (a(8), "nogmt"),
        (a(10), "noGm"), (a(11), "noOgm"), (a(12, .4), "noOGmc"), (a(13), "nopt"), (a(14, .4), "noOGmr"), (z(14), ""), (a(15, .4), "ns"), (a(16), "nop"), (a(17, .4), "nogm"), (a(18, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("tic", .1 + i * .42, .06) for i in range(3)] + [("montee", d(7, .7), .07, 1.2), ("impact", d(7, .74), .40)]
    r += [("impact", av(i, .14), v) for i, v in ((9, .26), (10, .28), (11, .30), (12, .34), (14, .36))] + [("impact", av(8, .34), .20), ("tampon", d(4, .86), .28)]
    return r + [("papier", av(17, .4), .10), ("passage", av(2, .12), .08), ("passage", av(5, .12), .08), ("passage", av(13, .12), .08)]
