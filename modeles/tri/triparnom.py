from modeles.tri.strategietri import StrategieTri
from models import ProduitNumerique, Bundle

class TriParNom(StrategieTri):
    def triage(self, produits):
        for i in produits:
            if produits.key == "nom":
                produits = sorted(produits, key=lambda p: p.nom.lower())
            return produits
