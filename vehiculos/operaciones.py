from vehiculos.autos import Auto

def probar_auto(marca, modelo):
    mi_auto = Auto(marca, modelo)
    return mi_auto.arrancar()