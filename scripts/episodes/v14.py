from outils import reperes, texte
NOM = "6_ans_de_guerre_6_dates"
DICO = {'entrent en guerre': 'ˈɑ̃tʁ ɑ̃ ɡˈɛʁ'}
TEXTE = texte(14, {2: .55, 4: .55, 7: .6, 10: .6, 11: .55, 12: .55, 13: .5, 14: .7, 15: .6, 16: .6}, .4)
LENT = {'s4': 0.74, 's9': 0.74, 's6': 0.76, 's12': 0.76}
# Guerre mondiale : un rouleau de tambour par date, tout s'arrete au bilan
MUSIQUE = dict(bpm=92, niveau=-16, accords=[(38, 53, 57), (34, 53, 58), (31, 55, 58), (33, 52, 57)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2, .3), "nogm"), (a(3), "nogmr"), (a(4, .3), "noOGmr"), (a(5), "ns"), (a(6), "nsr"), (a(7, .3), "noOgm"), (a(8), "noOGmc"), (a(9), "nop"), (a(10, .3), "noOgmr"), (a(11, .3), "noOGmc"),
        (a(12, .3), "nop"), (a(13), "nopt"), (d(13, .6), "nogm"), (z(13), ""), (a(14, .4), "ns"), (a(15, .4), "nogm"), (a(16, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("impact", av(i, .34), .28) for i in (2, 4, 7, 10, 11, 12)] + [("tic", d(1, .78) + k * .18, .06) for k in range(6)]
    r += [("tampon", d(3, .62), .24), ("obus", d(4, .75), .08), ("obus", d(7, .6), .09), ("obus", d(7, .85), .08), ("tampon", d(12, .7), .26), ("cloche", d(13, .8), .06, 55), ("cloche", av(14, .5), .06, 48)]
    return r
