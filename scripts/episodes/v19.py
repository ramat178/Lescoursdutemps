from outils import reperes, texte
NOM = "resistance_message_code"
DICO = {'faut unir': 'fo ynˈiʁ'}
TEXTE = texte(19, {2: .5, 3: .55, 4: .5, 6: .5, 7: .5, 8: .55, 9: .55, 10: .5, 12: .6, 13: .5, 14: .6, 16: .6, 17: .6}, .4)
LENT = {'s3': 0.75, 's4': 0.75, 's6': 0.75, 's7': 0.75, 's13': 0.75, 's14': 0.75}
# Clandestin : tic de montre et pouls ; un bruit de telegraphe a chaque morceau decode
MUSIQUE = dict(bpm=98, niveau=-16, accords=[(40, 55, 59), (36, 55, 60), (38, 54, 57), (35, 54, 59)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2, .3), "nt"), (a(3, .3), "npt"), (a(4, .3), "nopt"), (a(5), "nop"), (a(6, .3), "nogt"), (a(7, .3), "nopt"), (a(8, .3), "nd"), (z(8), ""), (a(9, .2), "nogm"), (a(10, .3), "nop"), (a(11), "noOgm"),
        (a(12, .4), "ns"), (a(13, .3), "noOgm"), (a(14, .3), "npt"), (a(15), "noOGmc"), (a(16, .4), "nogm"), (a(17, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("clavier", d(i, .9), .07, 8) for i in (3, 4, 6, 7)] + [("impact", av(i, .34), .22) for i in (3, 4, 6, 7)]
    r += [("papier", d(3, .5), .07), ("obus", d(6, .55), .11), ("tampon", d(7, .51), .22), ("feu", d(9, .7), .04, 1.6), ("impact", d(10, .62), .24), ("impact", av(11, .34), .24), ("cloche", av(12, .5), .05, 48)]
    return r + [("clavier", d(1, .3), .05, 10), ("impact", d(15, .7), .30)]
