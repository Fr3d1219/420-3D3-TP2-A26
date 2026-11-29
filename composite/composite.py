from abc import ABC, abstractmethod

from composite.composant import Composant


class Composite(Composant, ABC):
    """Classe de base abstraite pour les regroupements avec enfants."""

    @abstractmethod
    def ajouter(self, enfant: Composant) -> None:
        pass