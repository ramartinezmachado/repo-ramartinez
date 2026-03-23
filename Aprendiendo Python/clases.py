
import math

class Rectangulo:
    def __init__(self,ancho,alto):
        self.ancho  = ancho
        self.alto   = alto

    def area(self):
        area = self.ancho * self.alto
        return area
    
    def perimetro(self):
        perimetro = 2 * (self.ancho + self.alto)
        return perimetro
    
rect = Rectangulo(5,3)
print(rect.area())
print(rect.perimetro())

class Circulo:
    def __init__(self,radio):
        self.radio = radio

    def area(self):
        area = math.pi * self.radio ** 2
        return area
    
    def perimetro(self):
        perimetro = 2 * math.pi * self.radio
        return perimetro
    
circ = Circulo(5)
print(circ.area())
print(circ.perimetro())