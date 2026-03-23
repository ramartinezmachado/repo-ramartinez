from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

class Pelicula(BaseModel):
    titulo: str
    director: str
    anio: int
    calificacion: float

app = FastAPI()

def get_conexion():
    conexion = sqlite3.connect("mi_base.db")
    conexion.row_factory = sqlite3.Row
    return conexion

def crear_tabla():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS peliculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT,
            director TEXT,
            anio INTEGER,
            calificacion FLOAT
        )
    """)
    conexion.commit()

@app.on_event("startup")
def startup():
    crear_tabla()

@app.get("/peliculas")
def obtener_peliculas():
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM peliculas")
    peliculas = cursor.fetchall()
    if peliculas:
        return [dict(pelicula) for pelicula in peliculas]
    else:
        return {"mensaje": "No hay peliculas insertadas!"}

@app.get("/peliculas/{id}")
def obtener_pelicula_especifica(id: int):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM peliculas WHERE id = ?",(id,))
    pelicula = cursor.fetchone()
    if pelicula:
        return dict(pelicula)
    else:
        return {"mensaje": "No existe la pelicula con el id ingresado!"}

@app.post("/peliculas")
def insertar_pelicula(pelicula: Pelicula):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO peliculas (titulo,director,anio,calificacion) values(?,?,?,?)",
                   (pelicula.titulo,pelicula.director,pelicula.anio,pelicula.calificacion))   
    conexion.commit()
    return {"mensaje": f"Pelicula {pelicula.titulo} ingresada!"}

@app.put("/peliculas/{id}")
def actualizar_pelicula(id: int, pelicula: Pelicula):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("UPDATE peliculas SET titulo = ?, director = ?, anio = ?, calificacion = ? WHERE id = ?",
                   (pelicula.titulo, pelicula.director, pelicula.anio, pelicula.calificacion,id))
    if cursor.rowcount:
        conexion.commit()
        return {"mensaje": f"Pelicula de id {id} actualizada!"}
    else:
        return {"mensaje": "No existe ninguna película con el id ingresado!"}
    
@app.delete("/peliculas/{id}")
def eliminar_pelicula(id: int):
    conexion = get_conexion()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM peliculas WHERE id = ?",(id,))
    if cursor.rowcount:
        conexion.commit()
        return {"mensaje": f"Pelicula de id {id} eliminada!"}
    else:
        return {"mensaje": "No existe ninguna película con el id ingresado!"}


