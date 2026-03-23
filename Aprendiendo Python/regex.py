
import re

texto = "Mi email es ramiro@gmail.com y tengo 31 años"

# search → busca si existe un patrón
re.search(r"\d+", texto)        # busca números

# findall → devuelve todos los que coincidan
re.findall(r"\d+", texto)       # ["31"]

# sub → reemplaza el patrón
re.sub(r"\d+", "XX", texto)     # reemplaza números por XX

## Los patrones básicos

# \d  → cualquier dígito (0-9)
# \w  → cualquier letra o número
# \s  → espacio
# .   → cualquier caracter
# +   → uno o más
# *   → cero o más
# ^   → empieza con
# $   → termina con

texto = "Hoy es 17/03/2026 y mañana es 18/03/2026"

fechas = re.findall(r"\d+/\d+/\d+", texto)
print(fechas)  # ['17/03/2026', '18/03/2026']

texto = "Contactos: ramiro@gmail.com, ana@hotmail.com, carlos123@empresa.com.uy"
emails = re.findall(r"\w+@\w+(?:\.\w+)+",texto)
print(emails) 