"""Lit textes_recus/videoN_script.txt : une phrase = (s1, texte lu, sous-titre, pause avant)."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2] / "textes_recus"
def texte(n, pauses={}, defaut=.38):
    t = (R / f"video{n}_script.txt").read_text(encoding="utf-8"); out = []
    for k, lu, st in re.findall(r"^\[(\d+)\]\s*\nTexte lu : (.*?)\s*\nSous-titre : (.*?)\s*\n", t, re.M):
        st = st.replace("'", "’"); st = re.sub(r" ([:;?!%»])", "\u00a0\\1", st).replace("« ", "«\u00a0")
        st = re.sub(r"(\d) (?=\d{3}\b)", "\\1\u00a0", st); st = re.sub(r"\b(\d+|1er) (janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|millions?|semaines|ans|%|heures|kilos|mètres|mois)(?!\w)", "\\1\u00a0\\2", st)
        out.append((f"s{k}", lu, st, pauses.get(int(k), .15 if k == "1" else defaut)))
    assert len(out) == t.count("Texte lu :") and [int(o[0][1:]) for o in out] == list(range(1, len(out) + 1))
    return out
# d(i, f) : instant dans la phrase i (0 debut, 1 fin) ; av(i, s) : s secondes avant la phrase i
def reperes(P):
    d = lambda i, f=0: P[f"s{i}"]["start"] + (P[f"s{i}"]["end"] - P[f"s{i}"]["start"]) * f
    return d, lambda i, s=.24: max(0, P[f"s{i}"]["start"] - s), lambda i, s=.1: P[f"s{i}"]["end"] + s
