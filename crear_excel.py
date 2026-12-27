import pandas as pd

datos = {
    "Fecha": ["2026-12-21","2026-12-21","2026-12-22","2026-12-22","2026-12-23","2026-12-23","2026-12-24","2026-12-24"],
    "Trabajador": ["Carlos","Ana","Carlos","Ana","Carlos","Ana","Carlos","Ana"],
    "Area": ["Produccion","Produccion","Produccion","Produccion","Produccion","Produccion","Produccion","Produccion"],
    "Meta": [100,100,100,100,100,100,100,100],
    "Realizado": [92,105,88,98,75,102,95,110],
    "Errores": [3,1,5,2,8,1,2,0],
    "Tiempo_horas": [8,7.5,8,8,8.5,7,8,7]
}

df = pd.DataFrame(datos)
df.to_excel("datos_prueba.xlsx", index=False)
print("Excel creado: datos_prueba.xlsx")
print(df)
