import pandas as pd  # Importamos pandas con el alias "pd" (convención universal)

print("Versión de pandas:", pd.__version__)

# Un diccionario: cada llave es una columna y cada lista son sus valores
ventas = {
    "producto": ["Laptop", "Mouse", "Teclado"],
    "monto": [15000, 350, 800],
    "cantidad": [2, 5, 3]
}

df = pd.DataFrame(ventas)  # Convertimos el diccionario en una tabla
print(df)