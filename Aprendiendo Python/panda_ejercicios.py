import pandas as pd

datos = {
    "ciudad": ["Madrid", "Barcelona", "Madrid", "Valencia", "Barcelona", "Madrid"],
    "producto": ["Laptop", "Mouse", "Monitor", "Laptop", "Laptop", "Mouse"],
    "ventas": [1000, 25, 200, 1000, 950, 25]
}

df = pd.DataFrame(datos)

print(df[df["ciudad"]=="Madrid"]) #Imprimio las ventas de Madrid

print(df.groupby("ciudad")["ventas"].sum()) #Imprimo suma de ventas por ciudad

print(df[df["ciudad"]=="Barcelona"]["ventas"].max()) #Maxima venta en la ciudad de Barcelona