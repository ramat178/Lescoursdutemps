from outils import texte
NOM = "genocide_des_armeniens_v3"
DICO = {"l'est": "lˈɛst"}
TEXTE = texte(5, {1: .5, 7: .6, 8: .5, 13: .6, 14: .7, 15: .75, 18: .7, 19: .7}, .45)
LENT = {**{f"s{i}": .75 for i in range(1, 20)}, "s2": .8, "s6": .79, "s13": .79, "s14": .8}     # ton pose
CALME = [f"s{i}" for i in range(7, 14)]
FIN = 3
def SONS(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    return [("cloche", d(1) - .3, .06), ("cloche", d(7) - .2, .07), ("cloche", d(13) - .2, .06), ("cloche", d(14, .82), .08)] + [("souffle", d(i) - .2, .05) for i in (2, 4, 9, 12, 16, 18)]
