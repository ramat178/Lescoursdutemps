from outils import reperes, texte
NOM = "deux_voix_a_la_radio"
DICO = {"s'arrêtent en": 'saʁˈɛt ɑ̃'}
TEXTE = texte(17, {2: .5, 5: .65, 7: .7, 10: .6, 13: .5, 14: .55, 15: .6, 16: .6}, .4)
LENT = {'s14': 0.76}
# Deux couleurs : grave pour Petain, elan de cordes pour de Gaulle ; parasites entre les stations
MUSIQUE = dict(bpm=88, niveau=-16, accords=[(33, 52, 57), (36, 55, 60), (38, 53, 57), (31, 50, 55)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "n"), (d(1, .3), "npt"), (a(2, .3), "noOGmr"), (a(3), "nd"), (a(4), "ns"), (a(5, .4), "np"), (a(6), "nd"), (z(6), ""), (a(7, .1), "nt"), (d(7, .3), "nop"), (a(8), "noOgm"), (a(9), "ns"),
        (a(10, .3), "nd"), (a(11), "nop"), (a(13, .3), "nogmc"), (a(14, .3), "npt"), (a(15, .4), "nogm"), (a(16, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("tic", d(1, .31), .12), ("impact", av(2, .34), .30), ("impact", av(5, .4), .22), ("tampon", d(6, .52), .22), ("tic", av(7, .3), .12), ("clavier", d(7, .04), .05, 6), ("impact", d(7, .27), .22)]
    r += [("impact", av(8, .34), .28), ("papier", d(9, .48), .10), ("papier", d(9, .62), .08), ("papier", d(9, .8), .08), ("tampon", d(10, .4), .24), ("impact", d(11, .2), .22)]
    return r + [("impact", av(13, .34), .26), ("impact", d(14, .3), .20), ("impact", d(14, .68), .22)]
