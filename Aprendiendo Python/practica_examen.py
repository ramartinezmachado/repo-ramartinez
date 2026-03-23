from collections import Counter

import re

# re.sub()      # limpiar el texto con expresion regular
# .split()      # convertir a lista
# Counter()     # contar

palabras = ["python", "java", "python", "javascript", "java", "python", "ruby"]
conteo = Counter(palabras)
print(conteo)
print(conteo.most_common(1))
for palabra, cantidad in conteo.items():
    if cantidad > 1:
        print(palabra)


texto = "Hola me llamo Ramiro y vivo en Montevideo. Ramiro tiene 31 años y Montevideo es una ciudad"
texto_limpio = re.sub(r'[^\w\s]', '', texto)
palabras = texto_limpio.split()

conteo = Counter(palabras)

print(conteo)
print(conteo.most_common(3))
print(len(conteo))