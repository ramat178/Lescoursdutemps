from outils import reperes, texte
NOM = "jour_j_compte_a_rebours"
DICO = {'moins un': 'mwˈɛ̃ ˈœ̃', 'navires attendent': 'navˈiʁ atˈɑ̃d', 'Britanniques et': 'bʁitanˈik e', 'reculent lentement': 'ʁəkˈyl lɑ̃tmˈɑ̃', 'Jour J plus': 'ʒˈuʁ ʒˈi plˈys'}
TEXTE = texte(20, {2: .4, 3: .5, 4: .7, 6: .5, 8: .55, 9: .6, 12: .6, 13: .55, 14: .7, 15: .6, 16: .6}, .4)
LENT = {'s7': 0.76}
# Compte a rebours : horloge, assaut, puis liberation
MUSIQUE = dict(bpm=104, niveau=-17, accords=[(38, 53, 57), (36, 55, 60), (34, 53, 58), (33, 52, 57)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2), "nopt"), (a(3, .3), "nogt"), (a(4, .5), "noOGm"), (a(5), "noOgm"), (a(6, .3), "noOGmr"), (a(7), "nd"), (d(7, .5), "nogm"), (a(8, .3), "nogmr"), (a(9, .3), "noOgm"), (a(10, .3), "nogm"),
        (d(10, .42), "noOGmc"), (a(11), "nogc"), (a(12, .3), "nop"), (a(13, .3), "nogmr"), (a(14, .4), "noOGmc"), (z(14), ""), (a(15, .4), "nogm"), (a(16, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("clavier", t, .06, 6) for t in (.05, av(4, .3), av(9, .3), d(10, .42), av(12, .3), av(14, .35))] + [("montee", av(4, .15), .06, 1.1), ("impact", av(4, .34), .36)]
    r += [("obus", d(6, .1), .10), ("obus", d(6, .5), .09), ("obus", d(6, .85), .09), ("cloche", d(7, .03), .05, 48), ("impact", d(9, .5), .22), ("impact", d(10, .62), .30)]
    return r + [("cloche", d(10, .7) + k * .5, .05, 67) for k in range(3)] + [("papier", d(12, .5), .08), ("tampon", d(14, .72), .26)]
