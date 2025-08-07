from models.enemigos.Monstruo import Monstruo
from models.armas.Espada import Espada


class Jugador(Monstruo):
    def __init__(
        self, nombre: str
    ):  # Se pasa el nombre ya que se debe elegir por el jugador
        super().__init__(20, Espada(), nombre)

    def recuperarse(self) -> None:  # No retorna nada
        self.VidaActual += 3
        if self.VidaActual > self.VidaMax:
            self.VidaActual = self.VidaMax
            # Al recuperarse no supera su vida máxima
