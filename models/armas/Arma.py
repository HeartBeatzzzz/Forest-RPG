from abc import ABC, abstractmethod

class Arma(ABC):
    @abstractmethod
    def PuntosDeAtaque(self) -> int: #-> indica el tipo de dato que se retorna
        pass
    @abstractmethod
    def __str__(self) -> str:
        pass
    