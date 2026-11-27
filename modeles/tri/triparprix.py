from modeles.tri.strategietri import StrategieTri
from models import ProduitNumerique, Bundle

class TriParPrix(StrategieTri):
    def triage(self, produits):
        for i in produits:
            produits = sorted(produits, key=lambda p: p.prix_total())
        return produits