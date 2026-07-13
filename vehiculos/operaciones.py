from vehiculos.autos import Auto

def probar_auto(marca, modelo):
    mi_auto = Auto(marca, modelo)
    return mi_auto.arrancar()

def probar_auto_2(marca, modelo):
    mi_auto = Auto(marca, modelo)
    return mi_auto.apagar()