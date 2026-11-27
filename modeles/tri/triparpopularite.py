from modeles.tri.strategietri import StrategieTri
from models import ProduitNumerique, Bundle

class TriParPopularité(StrategieTri):
    def triage(self, produits):
        for i in produits:
            if produits.key == "popularite":
                produits = sorted(produits, key=lambda p: p.nb_ventes, reverse=True)
            return produits