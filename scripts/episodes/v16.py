from outils import reperes, texte
NOM = "un_point_mille_vies"
DICO = {'dirigeants organisent': 'diʁiʒˈɑ̃ ɔʁɡanˈiz', 'décident alors': 'desˈid alˈɔʁ', 'trois en Europe': 'tʁwˈa ɑ̃n øʁˈɔp'}
TEXTE = texte(16, {2: .55, 3: .6, 5: .6, 7: .6, 9: .6, 11: .5, 13: .85, 14: .75, 15: .55, 16: .7, 17: .75, 18: .7}, .4)
LENT = {f's{i}': .75 for i in range(1, 19)} | {'s4': .79, 's14': .82}
# Sobre, par respect : ni tambour, ni cuivre, presque pas d'effet. Silence apres le total
MUSIQUE = dict(bpm=54, niveau=-16, accords=[(38, 53, 57), (33, 52, 57), (34, 53, 58), (31, 55, 58)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "n"), (a(2, .3), "ns"), (a(3, .3), "n"), (a(4, .3), "ns"), (a(5, .3), "no"), (a(6), "ns"), (a(7, .3), "nd"), (a(8), "n"), (a(9, .3), "no"), (a(10), "ns"), (a(11), "n"), (a(12), "ns"), (z(12), ""),
        (a(13, .1), "n"), (z(13), ""), (a(14, .3), "ns"), (a(15), "n"), (a(16, .4), "nos"), (a(17, .4), "n"), (a(18, .4), "ns")]
def SONS2(P):
    d, av, z = reperes(P)
    return [("impact", d(3, .75), .13), ("cloche", av(4, .3), .04, 50), ("cloche", av(7, .3), .05, 48), ("cloche", z(13, .15), .06, 45), ("cloche", av(17, .5), .05, 50)]
