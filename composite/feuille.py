from composite.composant import Composant

class ProduitNumerique(Composant):
    """Un jeu ou un DLC individuel."""
    
    def __init__(self, id: int, nom: str, description: str, prix: float,
                     nb_ventes: int, image_url: str):
            self.id = id
            self.nom = nom
            self.description = description
            self.prix = prix
            self.nb_ventes = nb_ventes
            self.image_url = image_url
    
    def prix_total(self) -> float:
            return self.prix
    
    def nb_items(self) -> int:
            return 1
    
    def est_bundle(self) -> bool:
            return False