from outils import reperes, texte
NOM = "vichy_la_devise_effacee"
DICO = {'pouvoirs au': 'puvwˈaʁ o', 'députés et': 'depytˈe e', 'assassinés à Auschwitz': 'asasinˈe a oʃvˈits'}
TEXTE = texte(18, {2: .6, 4: .6, 6: .55, 7: .55, 9: .75, 11: .6, 12: .55, 13: .5, 15: .65, 16: .6, 17: .6}, .4)
LENT = {'s4': 0.76, 's6': 0.76, 's9': 0.76}
# Tension, puis passage sobre (phrases 7 a 12) : ni tambour ni cuivre
MUSIQUE = dict(bpm=78, niveau=-16, accords=[(37, 52, 56), (33, 52, 57), (35, 54, 59), (32, 51, 56)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "nop"), (a(2, .3), "nogm"), (a(3), "nd"), (z(3), ""), (a(4, .2), "nogt"), (a(5), "npt"), (a(6, .3), "nop"), (a(7, .3), "n"), (a(8), "ns"), (a(9, .4), "n"), (a(10), "ns"), (z(10), ""), (a(11, .2), "ns"),
        (a(12, .3), "nos"), (a(13, .3), "nogt"), (a(14), "nogm"), (a(15, .4), "ns"), (a(16, .4), "nogm"), (a(17, .4), "npt")]
def SONS2(P):
    d, av, _ = reperes(P)
    r = [("passage", d(1, .74), .08), ("impact", av(2, .34), .28), ("papier", d(2, .52), .10), ("tampon", d(3, .6), .24)] + [("tampon", d(4, f), .20) for f in (.66, .78, .88)]
    r += [("tampon", d(5, f), .18) for f in (.2, .55, .88)] + [("impact", d(6, .53), .24), ("cloche", av(9, .55), .05, 50), ("cloche", av(11, .45), .05, 48), ("impact", av(13, .34), .20)]
    return r + [("impact", d(14, .58), .22), ("papier", av(16, .4), .10)]
