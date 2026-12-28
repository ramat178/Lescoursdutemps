from outils import reperes, texte
NOM = "ete_1936_album"
DICO = {'communistes et': 'kɔmynˈist e', 'patrons et': 'patʁˈɔ̃ e', 'salaires augmentent': 'salˈɛʁ oɡmˈɑ̃t', 'attaques antisémites': 'atˈak ɑ̃tisemˈit', 'grèves éclatent': 'ɡʁˈɛv eklˈat'}
TEXTE = texte(12, {2: .5, 3: .6, 6: .6, 8: .6, 10: .5, 12: .6, 13: .5, 14: .7, 16: .6, 17: .6, 18: .6}, .4)
LENT = {'s3': 0.74, 's5': 0.76, 's9': 0.74}
# Le chapitre le plus lumineux : accords majeurs, tambour de cortege ; la derniere page redevient sombre
MUSIQUE = dict(bpm=102, niveau=-16, accords=[(31, 55, 59), (36, 55, 60), (40, 55, 59), (38, 54, 57)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "nop"), (a(2, .3), "npt"), (a(3, .3), "nogr"), (a(4), "nogm"), (a(5), "noOgm"), (a(6, .3), "noOGmc"), (a(7), "nop"), (a(8, .3), "noGme"), (a(9), "nogm"), (a(10, .3), "noOgm"),
        (a(11), "nop"), (a(12, .3), "npt"), (d(12, .5), "ns"), (a(13, .3), "nop"), (a(14, .4), "nd"), (a(15), "ns"), (z(15), ""), (a(16, .4), "nop"), (a(17, .4), "nogm"), (a(18, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("papier", av(i, .4), .12) for i in (2, 3, 4, 6, 8, 9, 12, 13, 14, 17)] + [("tampon", d(5, f), .20) for f in (.24, .5, .72)]
    r += [("tampon", d(9, .78), .24), ("tampon", d(10, .24), .22), ("tampon", d(10, .8), .22), ("impact", av(6, .14), .24), ("impact", av(14, .14), .26)]
    return r + [("tampon", d(12, .7), .22), ("passage", av(16, .12), .09), ("montee", d(18, .5), .05, 1.2)]
