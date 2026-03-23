import json

# Diccionario Python
persona = {"nombre": "Ramiro", "edad": 31, "ciudad": "Montevideo"}

# Escribir JSON a un archivo
with open("persona.json", "w") as archivo:
    json.dump(persona, archivo)

print("JSON guardado!")

with open("persona.json", "r") as archivo:
    datos = json.load(archivo)

print(datos)
print(type(datos))

personas = [
    {"nombre": "Ramiro", "edad": 31},
    {"nombre": "Ana", "edad": 16},
    {"nombre": "Carlos", "edad": 25}
]

with open("personas.json", "w") as archivo:
    json.dump(personas, archivo, indent=4) #Escribe el archivo, 

with open("personas.json", "r") as archivo:
    personas = json.load(archivo)
    for persona in personas:
        if persona["edad"] > 18:
            print(persona)

peliculas = [
    {"titulo": "Titanic", "director": "James Cameron", "anio": 1997},
    {"titulo": "Tonto y Retonto", "director": "Carrely","anio": 1994},
    {"titulo": "Rapido y Furioso 9", "director": "Justin Lin","anio": 2020}
]
with open("peliculas.json","w") as archivo:
    json.dump(peliculas,archivo,indent=4)

with open("peliculas.json","r") as archivo:
    peliculas = json.load(archivo)
    for pelicula in peliculas:
        if pelicula["anio"] > 2000:
            print(pelicula)