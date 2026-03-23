import pandas as pd

datos = {
    "nombre": ["Ramiro", "Ana", "Carlos", "Messi"],
    "edad": [31, 16, 25, 37],
    "ciudad": ["Montevideo", "Buenos Aires", "Madrid", "Barcelona"]
}

df = pd.DataFrame(datos)
print(df)

#print(df["nombre"])        # una columna
#print(df.head(2))          # primeras s2 filas
#print(df.tail(2))          # últimas 2 filas
#print(df.shape)            # filas y columnas
#print(df.describe())       # estadísticas básicas

print(df[df["edad"] > 18])


df = pd.read_csv("productos.csv")
print(df.head())
print(df.columns)

# Filtrar productos con stock mayor a 5
print(df[df["stock"] > 5])

# Ordenar por precio de mayor a menor
print(df.sort_values("precio", ascending=False))

# Total de stock
print(df["stock"].sum())

# Precio promedio
print(df["precio"].mean())

df["total"] = df["precio"] * df["stock"] #Esto realiza la accion para todas las filas del data frame.

print(df)
df.to_csv("productos.csv", index=False)

ventas = {
    "vendedor": ["Ana", "Carlos", "Ana", "Pedro", "Carlos"],
    "producto": ["Laptop", "Mouse", "Monitor", "Laptop", "Monitor"],
    "precio": [1000, 25, 200, 1000, 200],
    "cantidad": [2, 5, 3, 1, 4]
}

df = pd.DataFrame(ventas)
print(df)

df2 = df[df["precio"] > 100]
print(df2["vendedor"].unique())
print(df2["precio"].max())
print(len(df2))

df["total"] = df["precio"] * df["cantidad"]

print(df.groupby("vendedor")["total"].sum())

df["total"] = df["precio"] * df["cantidad"]

resumen = df.groupby("vendedor").agg(
    total_ventas=("total", "sum"),
    cantidad_operaciones=("cantidad", "count"),
    precio_promedio=("precio", "mean")
)

print(resumen)