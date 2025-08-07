from abc import ABC
from models.eventos.Evento import Evento
import typing

if typing.TYPE_CHECKING:
    from models.armas.Arma import Arma


class Monstruo(ABC):
    def __init__(self, VidaMax: int, arma: "Arma", nombre: str):
        self.VidaMax = VidaMax
        self.arma = arma
        self.nombre = nombre
        self.VidaActual = VidaMax  # Para tener en memoria la vida inicial
        self.EventoObservable: 

    def PuntosDeAtaque(
        self,
    ) -> int:  # No es abstracto ya que puede ser llamado por mounstros o jugadores
        return self.arma.PuntosDeAtaque()

    def RecibirDano(self, monstruo: "Monstruo") -> None:
        # Quien recibe daño (self) lo recibe de Monstruo
        self.VidaActual -= monstruo.PuntosDeAtaque()
        if self.VidaActual < 0:
            self.VidaActual = 0  # La vida no queda en negativo

    def Atacar(self, MonstruoRecibe: "Monstruo") -> None:
        MonstruoRecibe.RecibirDano(self)  # El mounstruo recibe el método recibirdano
