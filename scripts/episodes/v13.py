from outils import reperes, texte
NOM = "duel_des_cartes"
DICO = {'usines et': 'yzˈin e'}
TEXTE = texte(13, {2: .55, 8: .65, 9: .55, 10: .55, 11: .6, 13: .55, 15: .65, 16: .8, 17: .6}, .4)
LENT = {'s3': 0.76, 's6': 0.74, 's13': 0.75}
# Duel tendu, puis marche vers la guerre : les couches s'ajoutent jusqu'a l'invasion de la Pologne
MUSIQUE = dict(bpm=94, niveau=-16, accords=[(40, 55, 59), (38, 54, 57), (36, 55, 60), (35, 51, 54)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "nogm"), (a(2, .3), "npt"), (a(4), "nopt"), (a(6), "nogt"), (a(8, .3), "noOGm"), (a(9, .3), "nop"), (a(10, .3), "ns"), (a(11, .3), "nogm"), (a(12), "noOgm"), (a(13, .3), "npt"),
        (d(13, .45), "nogm"), (a(14), "nd"), (a(15, .4), "noOGmcr"), (z(15), ""), (a(16, .5), "ns"), (a(17, .4), "npt")]
def SONS2(P):
    d, av, z = reperes(P)
    r = [("papier", d(1, .74), .12)] + [("tampon", z(i, .04), .24) for i in (2, 3, 4, 5, 6, 7)]
    r += [("impact", av(8, .14), .28), ("papier", av(9, .34), .12), ("impact", av(11, .14), .28), ("impact", av(12, .14), .28), ("papier", av(13, .34), .10), ("impact", d(13, .4), .24)]
    return r + [("montee", av(15, .05), .07, 1.2), ("impact", av(15, .14), .40)] + [("obus", d(15, .35) + i * .8, .09) for i in range(4)] + [("papier", av(16, .4), .10)]
