def mayor_max(*args):
    return max(args)

def mayor_for(*args):
    mayor = args[0]
    for i in args:
        if i > mayor:
            mayor = i
    return mayor

print(mayor_for(3,7,2,9,1))
print(mayor_max(3,7,2,9,1))
print(mayor_for(-5, -3, -8))
print(mayor_max(-5,-3,-8))

def analizar_frase(frase: str):
    frasemayuscula = frase.upper()
    fraseseparada = frase.split(" ")
    cantpalabras  = len(fraseseparada)
    contienepalabra = "Python" in frase

    print(f"Frase Original: {frase} Mayuscula: {frasemayuscula}, Cantidad de palabras: {cantpalabras}  Contiene Python?: {contienepalabra}!")

analizar_frase("me gusta Phyton y programar")

def crear_perfil(**kwargs):
    print(kwargs)

crear_perfil(nombre="Ramiro", edad=31, ciudad="Montevideo")

def resumen(titulo: str, *args,**kwargs):
    tags = ", ".join(args)
    
    print(f"Titulo: {titulo}")
    print(f"Tags: {tags}")
    print(f"Datos:")
    for clave, valor in kwargs.items():
        print(f"  {clave}: {valor}")

resumen("Mi Perfil","python", "programador", nombre = "Ramiro", ciudad = "Juan Lacaze")