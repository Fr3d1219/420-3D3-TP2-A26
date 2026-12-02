from strategie.tri.strategietri import StrategieTri

class TriParNom(StrategieTri):
    def triage(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nom.lower())
