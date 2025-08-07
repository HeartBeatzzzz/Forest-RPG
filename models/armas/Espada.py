from models.armas.Arma import Arma


class Espada(Arma):

    def PuntosDeAtaque(self) -> int:  # -> indica el tipo de dato que se retorna
        return 5

    def __str__(self) -> str:
        return "Espada"
