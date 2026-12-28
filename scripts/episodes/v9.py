from outils import reperes, texte
NOM = "staline_photo_truquee"
DICO = {'puis exécuter': 'pyˈi ɛɡzekytˈe', 'trente-deux et': 'tʁɑ̃tdˈø e'}
TEXTE = texte(9, {4: .6, 5: .5, 7: .5, 10: .55, 11: .6, 12: .6, 13: .6, 15: .5, 16: .65, 17: .6}, .4)
LENT = {'s2': 0.76, 's5': 0.72, 's8': 0.75, 's10': 0.72, 's12': 0.74}
# Froid et menacant ; la famine et la Grande Terreur restent sobres : ni tambour, ni cuivre
MUSIQUE = dict(bpm=84, niveau=-16, accords=[(38, 53, 57), (36, 52, 55), (34, 53, 58), (33, 49, 57)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "npt"), (a(2), "nop"), (a(3), "nogm"), (z(3), ""), (a(4, .4), "nd"), (a(5, .3), "nogm"), (a(6), "noOGm"), (a(7, .3), "noGme"), (a(8), "nogme"), (a(9), "nop"),
        (a(10, .4), "ns"), (z(10), ""), (a(11, .4), "npr"), (a(12, .4), "nd"), (z(12), ""), (a(13, .4), "npt"), (a(14), "noOGmc"), (a(15, .3), "nop"), (a(16, .4), "nogm"), (a(17, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("papier", 0, .10), ("montee", d(3, .62), .06, 1.0), ("tampon", d(3, .44), .26), ("passage", d(3, .75), .10), ("impact", av(4, .16), .30)]
    r += [("tampon", d(5, .3) + i * .5, .16) for i in range(3)] + [("impact", av(7, .14), .24), ("tampon", d(8, .9), .24), ("cloche", av(10, .45), .06, 50), ("cloche", av(12, .45), .06, 50)]
    return r + [("papier", av(13, .4), .10), ("passage", d(13, .8), .09), ("impact", av(14, .14), .26), ("papier", av(15, .34), .10), ("papier", av(16, .4), .10)]
