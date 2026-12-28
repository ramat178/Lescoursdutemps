NOM = "essai"
TEXTE = [("e1", "En dix-neuf cent quatorze, tout commence à Sarajevo. Un attentat.", "En 1914, tout commence à Sarajevo. Un attentat.", .2), ("e2", "À toi ! Réponds en commentaire.", "À toi ! Réponds en commentaire.", .4)]
SONS = lambda P: [("choc", P["e1"]["start"]), ("cloche", P["e2"]["start"]), ("obus", 1.0), ("tic", 2.0), ("souffle", 3.0)]
CALME = ["e2"]
