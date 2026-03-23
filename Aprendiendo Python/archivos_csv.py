import csv

personas = [
    ["nombre", "edad", "ciudad"],
    ["Ramiro", 31, "Montevideo"],
    ["Ana", 16, "Buenos Aires"],
    ["Carlos", 25, "Madrid"]
]

with open("personas.csv", "w", newline="") as archivo:
    writer = csv.writer(archivo)
    writer.writerows(personas)

print("CSV guardado!")

with open("personas.csv","r") as archivo:
    reader = csv.reader(archivo)
    for fila in reader:
        print(fila)

with open("personas.csv","r") as archivo:
    reader = csv.DictReader(archivo)
    for fila in reader:
        if int(fila["edad"]) > 18:
            print(fila)

productos = [
    ["nombre", "precio", "stock"],
    ["Notebook", 600, 10],
    ["Mouse", 10, 6],
    ["Monitor", 200, 4]
]
with open("productos.csv","w") as archivo:
    writer = csv.writer(archivo)
    writer.writerows(productos)

with open("productos.csv","r") as archivo:
    reader = csv.DictReader(archivo)
    for fila in reader:
        if int(fila["stock"]) > 5:
            print(fila)