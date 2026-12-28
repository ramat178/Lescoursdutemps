from outils import reperes, texte
NOM = "les_portes_se_ferment"
DICO = {'pays aussi': 'pɛˈi osˈi'}
TEXTE = texte(11, {2: .6, 4: .6, 6: .5, 7: .6, 9: .65, 10: .5, 13: .75, 14: .6, 15: .55, 16: .7, 17: .8, 18: .7}, .4)
LENT = {'s7': 0.74, 's12': 0.74}
# Sobre, par respect : ni tambour, ni cuivre. Nappe grave, violoncelle seul, une porte etouffee, et silence apres le bilan
MUSIQUE = dict(bpm=58, niveau=-16, accords=[(38, 53, 57), (34, 53, 58), (31, 55, 58), (33, 52, 57)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "n"), (a(2, .3), "ns"), (a(4, .3), "n"), (a(7, .3), "ns"), (a(9, .3), "n"), (a(10), "np"), (a(12), "nop"), (a(13, .4), "nd"), (a(14, .3), "n"), (z(15), ""),
        (a(16, .4), "ns"), (a(17, .4), "n"), (a(18, .4), "ns")]
def SONS2(P):
    d, av, _ = reperes(P)
    portes = ((4, .72), (5, .7), (6, .75), (7, .8), (8, .7))
    return [("impact", d(i, f) + .4, .13) for i, f in portes] + [("cloche", av(1, .1), .04, 50), ("cloche", av(13, .5), .06, 50), ("cloche", av(17, .55), .05, 50)]
