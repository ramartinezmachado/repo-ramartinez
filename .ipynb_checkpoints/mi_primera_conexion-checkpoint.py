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
def actualizar_persona(id, nombre_nuevo):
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
def eliminar_persona(id):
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

# Acá decidís qué ejecutar
crear_tabla()
# limpiar_tabla()
# insertar_persona("Ramiro", 31)
# insertar_persona("Ana", 16)
# insertar_persona("Carlos", 25)
actualizar_persona(1, "Ramiro Martinez")
eliminar_persona(2)
consultar_personas()