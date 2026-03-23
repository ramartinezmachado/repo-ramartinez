from fastapi import FastAPI

from pydantic import BaseModel

from typing import List

class Persona(BaseModel):
    nombre: str
    edad: int

app = FastAPI()

@app.get("/personas")
def obtener_personas():
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM personas")
    personas = cursor.fetchall()
    return [dict(persona) for persona in personas]

@app.post("/personas")
def crear_persona(persona: Persona):
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO personas (nombre, edad) VALUES (?, ?)", 
                  (persona.nombre, persona.edad))
    conexion.commit()
    return {"mensaje": f"{persona.nombre} insertado!"}

@app.delete("/personas/{id}")
def eliminar_persona(id: int):
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))
    conexion.commit()
    return {"mensaje": f"Persona {id} eliminada!"}

@app.put("/personas/{id}")
def actualizar_persona(id: int, persona: Persona):
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    cursor = conexion.cursor()
    cursor.execute("UPDATE personas SET nombre = ?, edad = ? WHERE id = ?",
                  (persona.nombre, persona.edad, id))
    conexion.commit()
    return {"mensaje": f"Persona {id} actualizada!"}

@app.get("/personas/mayores")
def obtener_personas_mayores():
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM personas WHERE edad > 18")
    personas = cursor.fetchall()
    return [dict(persona) for persona in personas]

@app.get("/personas/total")
def obtener_cantidad_personas():
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT COUNT(*) as total FROM personas")
    total = cursor.fetchone()
    if total:
        return dict(total)
    
@app.get("/personas/edad/{edad}")
def obtener_mayores_de(edad: int):
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM personas WHERE edad >= ?",(edad,))
    personas = cursor.fetchall()
    if personas:
        return [dict(persona) for persona in personas]
    else:
        return({"mensaje": "No hay personas con esa edad"})
    
@app.post("/personas/lote")
def insertar_lote(personas: List[Persona]):
    import sqlite3
    conexion = sqlite3.connect("mi_base.db")
    cursor = conexion.cursor()
    insertados = 0
    try:
        for persona in personas:
            cursor.execute("INSERT INTO personas (nombre, edad) VALUES (?, ?)", 
                    (persona.nombre, persona.edad))
            insertados += 1
        conexion.commit()
        return {"mensaje": f"Se insertaron {insertados} personas!"}
    except Exception as e:
        conexion.rollback()
        return {"error": f"Falló la inserción: {e}"}
        

    
    