from models.enemigos.Monstruo import Monstruo
from models.armas.Espada import Espada


class Duende(Monstruo):
    def __init__(self):
        super().__init__(5, Espada(), "Duende")
