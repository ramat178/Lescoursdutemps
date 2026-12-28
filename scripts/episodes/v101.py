from outils import texte
NOM = "actu_cuba_etats_unis_essai1"
TEXTE = texte(101, {2: .45, 5: .4, 6: .5, 8: .4, 12: .4, 14: .45, 15: .4, 16: .55, 19: .45}, .32)
DICO = {"Trump": "tʁˈœmp", "Washington": "waʃiŋtˈɔn", "les entreprises américaines": "le-z ɑ̃tʁəpʁˈiz ameʁikˈɛn"}
# Alerte grave sur les faits du jour, violoncelle pour l'histoire, tension pleine en 1962, puis presque rien sous les questions
MUSIQUE = dict(bpm=92, niveau=-16, accords=[(38, 53, 57), (34, 53, 58), (43, 58, 62), (33, 52, 57)],
    plan=lambda P: (lambda a, z: [(0, "nop"), (a(2), "nogm"), (a(3), "nop"), (a(4), "nogm"), (z(4), ""), (a(5, .1), "nt"), (a(6), "nogm"), (a(7), "nop"), (a(8, .3), "noOgm"), (a(9), "nop"), (a(10), "nogmr"), (z(10), "n"),
        (a(11), "nogt"), (a(12, .3), "noOGmc"), (a(13), "ns"), (a(14, .3), "ns"), (a(15), "nogm"), (z(15), ""), (a(16, .3), "npt"), (a(17), "nopt"), (a(18), "nopt"), (a(19, .3), "nogm")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    r = [("impact", av(i, .14), v) for i, v in ((2, .32), (6, .26), (8, .26), (10, .24), (12, .40), (15, .28), (16, .30))]
    r += [("montee", av(5, .02), .05, .8), ("montee", av(12, .05), .07, 1.2), ("tampon", d(4, .55), .26), ("tampon", d(7, .49), .22), ("tampon", d(9, .11), .24), ("tampon", d(10, .86), .28)]
    r += [("tic", d(5, i / 9), .05) for i in range(9)] + [("horloge", d(12, .1) + i * .72, .05) for i in range(3)]
    r += [("papier", av(i, .34), .10) for i in (3, 11, 13)] + [("passage", av(i, .12), .08) for i in (9, 14, 17, 18)]
    return r + [("clavier", d(19, .3), .05, 9), ("recu", d(19, 1) + .25, .10)]
