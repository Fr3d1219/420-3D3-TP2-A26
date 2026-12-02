from strategie.tri.strategietri import StrategieTri

class TriParPrix(StrategieTri):
    def triage(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.prix_total())