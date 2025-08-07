from abc import ABC, abstractmethod


class Evento(ABC):
    @abstractmethod
    def ComenzarEvento(self):
        pass
