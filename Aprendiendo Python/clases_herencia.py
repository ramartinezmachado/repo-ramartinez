class Vehiculo:           # clase padre
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

class Auto(Vehiculo):     # hereda de Vehiculo
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)  # toma marca y modelo del padre
        self.puertas = puertas           # agrega lo suyo

class Moto(Vehiculo):     # también hereda de Vehiculo
    def __init__(self, marca, modelo, manubrio):
        super().__init__(marca, modelo)
        self.manubrio = manubrio


class Empleado: #Clase padre
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def describir(self):
        print(f"Nombre: {self.nombre} Salario: {self.salario}")

e = Empleado("Ramiro",2100)
e.describir()

class Gerente(Empleado): #Clase hija
    def __init__(self, nombre, salario,departamento):
        super().__init__(nombre,salario) #Toma nombre y salario de la clase padre
        self.departamento = departamento #agrega su atributo propio

    def gestionar(self):
        print(f"{self.nombre} gestiona el departamento de {self.departamento}")

    def describir(self):
        print(f"Gerente: {self.nombre} - Salario: {self.salario} - Depto: {self.departamento}")

e = Gerente("Ramiro",2100,"Sistemas")
e.gestionar()
e.describir()

class Figura: #Clase padre
    def __init__(self,color):
        self.color = color

    def describir(self):
        print(f"Color: {self.color}")

class Rectangulo(Figura): #Clase hija
    def __init__(self, color, ancho, alto):
        super().__init__(color) #Toma color de la clase padre
        self.ancho = ancho
        self.alto  = alto

    def describir(self):
        print(f"Color: {self.color} area {self.ancho * self.alto}")

f = Figura("Azul")
f.describir()
r = Rectangulo("Verde",2,5)
r.describir()

        