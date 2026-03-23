import sqlite3

# Conexión
conexion = sqlite3.connect("mi_base.db")
conexion.row_factory = sqlite3.Row
cursor = conexion.cursor()

def limpiar_tabla():
    cursor.execute("DELETE FROM personas")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='personas'")
    conexion.commit()
    print("Tabla limpia!")

# Crear tabla
def crear_tabla():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            edad INTEGER
        )
    """)
    conexion.commit()
    print("Tabla creada!")

# Insertar
def insertar_persona(nombre, edad):
    try:
        cursor.execute("""
            INSERT INTO personas (nombre, edad) VALUES (?, ?)
        """, (nombre, edad))
        conexion.commit()
        print(f"{nombre} insertado!")
    except Exception as e:
        conexion.rollback()
        print(f"Error: {e}")

#Actualizar
def actualizar_persona():

    id = int(input("¿Qué ID querés actualizar? "))
    nombre_nuevo = input("Ingresá el nuevo nombre: ")
    try:
        cursor.execute("""
            UPDATE personas SET nombre = ? WHERE id = ?
        """, (nombre_nuevo, id))
        conexion.commit()
        print(f"Persona {id} actualizada!")
    except Exception as e:
        conexion.rollback()
        print(f"Error: {e}")

#Eliminar
def eliminar_persona():
    id = int(input("¿Qué ID querés eliminar? "))
    try:
        cursor.execute("DELETE FROM personas WHERE id = ?", (id,))
        conexion.commit()
        print(f"Persona {id} eliminada!")
    except Exception as e:
        conexion.rollback()
        print(f"Error: {e}")

# Consultar
def consultar_personas():
    cursor.execute("SELECT * FROM personas")
    resultados = cursor.fetchall()
    for persona in resultados:
        print(f"ID: {persona['id']} - Nombre: {persona['nombre']} - Edad: {persona['edad']}")

#Funcion que busca persona por nombre 
def buscar_persona_por_nombre(nombre):
    cursor.execute("SELECT * FROM personas WHERE nombre = ?", (nombre,))
    resultado = cursor.fetchone()
    if resultado:
        print(f"ID: {resultado['id']} - Nombre: {resultado['nombre']} - Edad: {resultado['edad']}")
    else:
        print("Persona no encontrada")

# Acá decidís qué ejecutar
#crear_tabla()
#limpiar_tabla()
#insertar_persona("Ramiro", 31)
#insertar_persona("Ana", 16)
#insertar_persona("Carlos", 25)
#consultar_personas()
#eliminar_persona()
#actualizar_persona()
#buscar_persona_por_nombre("Vladimiro")
#buscar_persona_por_nombre("Pedro")
        
while True:
    print("\n¿Qué querés hacer?")
    print("1 - Ver personas")
    print("2 - Buscar persona")
    print("3 - Actualizar persona")
    print("4 - Eliminar persona")
    print("5 - Salir")

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        consultar_personas()
    elif opcion == "2":
        buscar_persona_por_nombre(input("¿Qué nombre querés buscar? "))
    elif opcion == "3":
        actualizar_persona()
    elif opcion == "4":
        eliminar_persona()
    elif opcion == "5":
        break


