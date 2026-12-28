from outils import reperes, texte
NOM = "18_mois_pour_eteindre"
DICO = {}
TEXTE = texte(10, {2: .55, 4: .45, 5: .5, 6: .6, 8: .65, 9: .65, 10: .65, 11: .65, 12: .7, 13: .5, 14: .6, 15: .9, 16: .6, 17: .6}, .4)
LENT = {'s9': 0.74}
# L'orchestre se vide avec les fenetres : apres chaque « Clic », un court silence, et a la fin il ne reste qu'une nappe
MUSIQUE = dict(bpm=90, niveau=-16, accords=[(36, 51, 55), (34, 50, 53), (32, 51, 56), (31, 50, 55)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    clics = [(z(i, .02), "") for i in (7, 8, 9, 10, 11)]
    return sorted([(0, "nopt"), (a(2, .3), "nogm"), (a(3), "nop"), (a(4), "nogm"), (a(5, .3), "noOGmc"), (a(6, .3), "noOGr"), (a(7), "noOgm"), (a(8, .3), "nogm"), (a(9, .3), "nGmc"),
        (a(10, .3), "nogm"), (a(11, .3), "ngm"), (a(12, .3), "ngr"), (a(13), "nd"), (a(14, .3), "nt"), (z(14, .02), ""), (a(15, .3), "ns"), (a(16, .4), "nogm"), (a(17, .4), "npt")] + clics)
def SONS2(P):
    d, av, z = reperes(P)
    r = [x for i in (7, 8, 9, 10, 11, 14) for x in (("tic", z(i, .02), .12), ("impact", z(i, .05), .20 if i < 14 else .36))]
    r += [("impact", av(5, .14), .28), ("allumette", av(6, .5), .09), ("feu", d(6, .1), .04, 3.0), ("feu", d(10, .5), .035, 1.8), ("papier", av(7, .34), .08), ("papier", av(11, .34), .09)]
    return r + [("tampon", d(3, .55), .22), ("montee", av(12, .05), .05, 1.0), ("tampon", d(15, .8), .26), ("papier", av(16, .4), .10)]
