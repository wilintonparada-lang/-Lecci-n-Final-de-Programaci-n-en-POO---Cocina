class Cuchillo:
    def __init__(self, fuerza, filo):
        self.fuerza = fuerza
        self.filo = filo
        self.filo_maximo = 5 
    
    def atributos(self):
        print("Fuerza del cuchillo:", self.fuerza)
        print("Filo del cuchillo:", self.filo)
    
    def afilar(self):
        print("Afilando cuchillo")
        self.filo = self.filo_maximo
        print("Filo del cuchillo restaurado a", self.filo)
    
    def daño(self, vegetal):
        if self.filo > 0:
            daño_total = self.fuerza * self.filo
            vegetal.vida -= daño_total // vegetal.resistencia
            self.filo -= 1
            print(f"El cuchillo ha causado {daño_total} de daño al vegetal. Vida restante del vegetal: {vegetal.vida}")
        else:
            print("El cuchillo está sin filo, no puede causar daño. Considera afilarlo.")   