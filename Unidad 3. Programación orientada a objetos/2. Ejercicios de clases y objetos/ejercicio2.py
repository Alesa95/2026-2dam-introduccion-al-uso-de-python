import math

class Punto:
    def __init__ (self, coordenadaX = 0, coordenadaY = 0):
        if coordenadaX < -100 or coordenadaX > 100 or coordenadaY < -100 or coordenadaY > 100:
            raise ValueError("Las coordenadas deben estar entre -100 y 100")
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __eq__ (self, otroPunto : Punto):
        son_iguales = False
        if self.coordenadaX == otroPunto.coordenadaX and self.coordenadaY == otroPunto.coordenadaY:
            son_iguales = True
        return son_iguales

    def __str__ (self):
        return f"Punto({self.coordenadaX},{self.coordenadaY})"

class Segmento:
    def __init__ (self, puntoA : Punto = Punto(0,0), puntoB : Punto = Punto(1,1)):
        self.puntoA = puntoA
        self.puntoB = puntoB

    def __eq__ (self, otroSegmento : Segmento):
        son_iguales = False
        if otroSegmento.puntoA == self.puntoA and otroSegmento.puntoB == self.puntoB:
            son_iguales = True
        return son_iguales

    def longitud (self):
        distX = self.puntoB.coordenadaX - self.puntoA.coordenadaX
        distY = self.puntoB.coordenadaY - self.puntoA.coordenadaY
        return math.sqrt(distX**2 + distY**2)

    def __str__ (self):
        return f"Segmento[{self.puntoA},{self.puntoB}]"

"""
1. Crea los puntos (3,4) y (3,-3).
2. Crea un segmento que una ambos puntos.
3. Calcula la longitud del segmento.
"""
puntoA = Punto(3,4)
puntoB = Punto(3,-3)
segmento = Segmento(puntoA, puntoB)
print(segmento.longitud())