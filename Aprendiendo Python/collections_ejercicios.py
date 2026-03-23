from collections import Counter

from collections import defaultdict

palabras = ["manzana", "banana", "manzana", "pera", "banana", "manzana"]

conteo = Counter(palabras)
print(conteo)
# Counter({'manzana': 3, 'banana': 2, 'pera': 1})

ventas = defaultdict(list) # "si la clave no existe, creá una lista vacía"

ventas["Madrid"].append("Laptop") # ✅ crea "Madrid" con [] y agrega "Laptop"
ventas["Madrid"].append("Mouse") # ✅ ya existe, solo agrega
ventas["Barcelona"].append("Monitor") # ✅ crea "Barcelona" con [] y agrega

print(dict(ventas))
# {'Madrid': ['Laptop', 'Mouse'], 'Barcelona': ['Monitor']}

palabras = ["manzana", "banana", "manzana", "pera", "banana", "manzana"]
conteo = Counter(palabras)

# Las 2 más comunes
print(conteo.most_common(2))
# [('manzana', 3), ('banana', 2)]

# Sumar dos conteos
extra = Counter(["banana", "pera", "pera"])
print(conteo + extra)
# Counter({'manzana': 3, 'banana': 3, 'pera': 3})

texto = "el gato come pescado y el perro come carne y el gato duerme"
palabras = texto.split()
conteo = Counter(palabras)
print(conteo)
print(conteo.most_common(3))

