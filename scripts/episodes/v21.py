from outils import reperes, texte
NOM = "1945_les_unes_du_monde"
DICO = {'américain lâche': 'ameʁikˈɛ̃ lˈaʃ'}
TEXTE = texte(21, {2: .5, 3: .65, 5: .55, 6: .55, 7: .7, 8: .6, 10: .55, 11: .55, 13: .55, 15: .65, 16: .6}, .4)
LENT = {'s8': 0.76, 's11': 0.76, 's13': 0.76}
# Joie coupee net, Hiroshima presque en silence, puis un espoir prudent
MUSIQUE = dict(bpm=86, niveau=-16, accords=[(36, 55, 60), (33, 52, 57), (34, 53, 58), (31, 55, 59)], plan=lambda P: plan(P, *reperes(P)))
def plan(P, d, a, z):
    return [(0, "nogmc"), (d(1, .7), "npt"), (a(2, .3), "nopr"), (a(3, .4), "nt"), (z(3), ""), (d(4, .5), "n"), (a(5, .3), "n"), (a(6, .3), "ns"), (z(6), ""), (a(7, .3), "nop"), (d(7, .6), "nogm"), (a(8, .3), "nd"), (a(9), "ns"),
        (a(10, .3), "n"), (a(11, .3), "npt"), (a(12), "nogt"), (a(13, .3), "nop"), (a(14), "noOg"), (a(15, .4), "nogm"), (a(16, .4), "npt")]
def SONS2(P):
    d, av, z = reperes(P)
    r = [("impact", .12, .24), ("tampon", d(1, .76), .26), ("papier", av(3, .34), .14), ("impact", av(3, .3), .22), ("cloche", z(3, .2), .06, 43), ("cloche", av(5, .4), .05, 43), ("papier", av(7, .34), .14), ("impact", av(7, .3), .22)]
    return r + [("tampon", d(7, .74), .24), ("cloche", av(8, .4), .05, 48), ("papier", d(11, .27), .14), ("impact", d(12, .48), .18), ("impact", d(12, .78), .20), ("papier", d(13, .29), .14), ("impact", av(14, .3), .22)]
