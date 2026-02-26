class Tomate:
    def __init__(self, vida, cuchillo):
        self.vida = vida
        self.resistencia = 1
        self.cuchillo = cuchillo

        print("Proceso de corte tomate")

        while self.vida > 0:
            self.cuchillo.daño(self)

        print("Tomate listo para la olla")


class Cebolla:
    def __init__(self, vida, cuchillo):
        self.vida = vida
        self.resistencia = 2
        self.cuchillo = cuchillo

        print("Proceso de corte cebolla")

        while self.vida > 0:
            self.cuchillo.daño(self)

        print("Cebolla lista para la sarten")