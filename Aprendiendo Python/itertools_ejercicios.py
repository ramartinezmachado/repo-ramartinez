from itertools import combinations, permutations, product

# Combinaciones - el orden NO importa
print(list(combinations([1,2,3], 2)))
# [(1,2), (1,3), (2,3)]

# Permutaciones - el orden SÍ importa
print(list(permutations([1,2,3], 2)))
# [(1,2), (1,3), (2,1), (2,3), (3,1), (3,2)]

# Producto cartesiano - todas las combinaciones posibles
print(list(product([1,2], [3,4])))
# [(1,3), (1,4), (2,3), (2,4)]

letras = ["a", "b", "c"]

print(list(combinations(letras,2))) #No importa el orden , (a,b) es lo mismo que (b,a).

print(list(permutations(letras,2))) #Importa el orden, (a,b) y (b,a) son elementos distintos.



