from outils import reperes, texte
NOM = "stalingrad_l_immeuble"
DICO = {}
TEXTE = texte(15, {2: .5, 5: .55, 8: .5, 9: .8, 11: .5, 13: .7, 14: .5, 16: .65, 17: .6}, .4)
LENT = {'s13': 0.76}
# Siege : cordes graves, puis froid presque silencieux
MUSIQUE = dict(bpm=84, niveau=-16, accords=[(36, 51, 55), (32, 51, 56), (34, 53, 58), (31, 50, 55)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2, .3), "nogt"), (a(3), "nogm"), (a(4), "nogmr"), (a(5, .3), "noOGmr"), (a(6), "nopr"), (a(7), "npt"), (a(8, .3), "ns"), (a(9, .4), "noOgm"), (a(10), "noOGmc"), (z(10), "n"), (a(11, .3), "nt"),
        (a(12), "nop"), (a(13, .4), "nogm"), (a(14), "ns"), (a(15), "nds"), (z(15), ""), (a(16, .4), "nogm"), (a(17, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("impact", d(1, .4), .20), ("impact", d(1, .76), .20), ("impact", av(2, .34), .26), ("tampon", d(4, .76), .24), ("obus", d(5, .22), .12), ("feu", d(5, .3), .05, 1.6)]
    r += [("obus", d(6, .5), .06), ("montee", av(9, .1), .06, 1.0), ("impact", av(9, .34), .34), ("impact", d(10, .5), .34), ("papier", av(12, .34), .10), ("papier", d(12, .34), .10), ("tampon", d(12, .5), .26)]
    return r + [("impact", av(13, .34), .24), ("cloche", av(14, .45), .05, 48)]
