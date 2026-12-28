from outils import texte
NOM = "genocide_des_armeniens_v4_musique"
DICO = {"l'est": "lˈɛst"}
TEXTE = texte(5, {1: .5, 7: .6, 8: .5, 13: .6, 14: .7, 15: .75, 18: .7, 19: .7}, .45)
LENT = {**{f"s{i}": .75 for i in range(1, 20)}, "s2": .8, "s6": .79, "s13": .79, "s14": .8}     # ton pose
CALME = [f"s{i}" for i in range(7, 14)]
FIN = 3
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    return [("cloche", d(1) - .3, .06), ("cloche", d(7) - .2, .07), ("cloche", d(13) - .2, .06), ("cloche", d(14, .82), .08)] + [("souffle", d(i) - .2, .05) for i in (2, 4, 9, 12, 16, 18)]
# Sobre, par respect : ni tambour, ni cuivre, ni bruitage. Nappe grave, violoncelle seul, quelques cloches, et silence autour du bilan
MUSIQUE = dict(bpm=60, niveau=-16, accords=[(33, 52, 60), (41, 53, 57), (38, 53, 57), (40, 56, 59)],
    plan=lambda P: (lambda a, z: [(0, "n"), (a(2), "ns"), (a(4), "n"), (a(7, .3), "nd"), (a(8), "n"), (a(9), "ns"), (z(12), ""), (a(14, .3), "n"), (a(15, .3), "ns"), (a(18, .3), "n"), (a(19, .3), "ns")])(lambda i, s=.2: P[f"s{i}"]["start"] - s, lambda i, s=.1: P[f"s{i}"]["end"] + s))
def SONS2(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f; av = lambda i, s=.24: P[f"s{i}"]["start"] - s
    return [("cloche", av(1, .4), .05, 57), ("cloche", av(13, .45), .06, 57), ("cloche", d(14, .82), .05, 57)]
