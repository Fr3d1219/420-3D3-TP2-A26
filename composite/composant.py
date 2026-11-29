from abc import ABC, abstractmethod

class Composant(ABC):

    @abstractmethod
    def prix_total(self):
        pass

    @abstractmethod
    def nb_items(self):
        pass

    @abstractmethod
    def est_bundle(self):
        pass