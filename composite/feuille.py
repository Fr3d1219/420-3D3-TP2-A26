from abc import ABC

from composite.composant import Composant


class Feuille(Composant, ABC):
    """Classe de base abstraite pour les produits sans enfants."""
    pass