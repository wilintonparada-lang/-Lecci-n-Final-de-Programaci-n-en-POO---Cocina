from cuchillo import Cuchillo
from fruta import Tomate, Cebolla
from sarten import sarten


class Cocina:
    def __init__(self, tomate, cebolla, sarten):
        self.tomate = tomate
        self.cebolla = cebolla
        self.sarten = sarten

    def verificar_ingredientes(self):
        if self.tomate and self.cebolla:
            return "Los ingredientes están listos para cocinar"
        else:
            return "Faltan ingredientes"

mi_cuchillo = Cuchillo(30, 5)
mi_cuchillo.atributos()

mi_tomate = Tomate(80, mi_cuchillo)
mi_cebolla = Cebolla(100, mi_cuchillo)

print("Estado del cuchillo después de los cortes:")
mi_cuchillo.atributos()

mi_sarten = sarten("pasta")
mi_sarten.cocinar()