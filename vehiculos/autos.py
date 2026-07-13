class Auto:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def arrancar(self):
        return f"🚗 El vehículo {self.marca} {self.modelo} está en funcionamiento."
    
    def apagar(self):
        return f"🚗 El vehículo {self.marca} {self.modelo} se ha apagado."