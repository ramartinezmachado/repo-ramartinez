
#Ejercicio 1
nombre = 'Ramiro'
edad = 31

print(f"Hola soy {nombre} y tengo {edad} años")

#Ejercicio 2
temperatura = 14

if temperatura > 30:
    print("Hace Calor")
elif temperatura >=20 and temperatura <=30:
    print("Temperatura Agradable")
elif temperatura >10 and temperatura <=20:
    print("Fresco")
elif temperatura <=10:
    print("Hace frio")

#Ejercicio 3
ciudades = ["Madrid","Barcelona","Sevilla","Valencia","Granada"]

for ciudad in ciudades:
    if ciudad == "Madrid":
        print("La Capital")
    elif ciudad == "Barcelona":
        print("Ciudad del mar")
    else:
        print("Hermosa Ciudad")

#Ejercicio 3
personas = [
    {"nombre": "Ramiro", "edad": 31},
    {"nombre": "Ana", "edad": 16},
    {"nombre": "Carlos", "edad": 25},
    {"nombre": "Lucía", "edad": 15}
]

for persona in personas:
    if persona["edad"] >=18:
        print(f"{persona['nombre']} es mayor de edad")
    else:
        print(f"{persona['nombre']} es menor de edad")


