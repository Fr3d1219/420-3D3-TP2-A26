from abc import ABC, abstractmethod

class StrategieAffichage(ABC):
    
    @abstractmethod
    def afficher(self, afficage: str) -> dict:
        pass