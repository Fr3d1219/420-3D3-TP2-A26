from abc import ABC, abstractmethod

class StrategieTri(ABC):
    
    @abstractmethod
    def triage(self, tri: str) -> str:
        pass 