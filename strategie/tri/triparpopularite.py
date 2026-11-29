from strategie.tri.strategietri import StrategieTri

class TriParPopularité(StrategieTri):
    def triage(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)