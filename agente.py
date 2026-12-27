import pandas as pd

# 1. El agente lee el Excel
df = pd.read_excel("datos_prueba.xlsx")

# 2. Calcula el indicador principal: % Cumplimiento
df["Cumplimiento_%"] = (df["Realizado"] / df["Meta"] * 100).round(1)

print("=== ANALISIS DE PRODUCTIVIDAD ===")
print()
print(df)
print()

# 3. Resumen general
promedio = df["Cumplimiento_%"].mean()
print(f"Productividad promedio: {promedio:.1f}%")
print(f"Total errores: {df['Errores'].sum()}")
print()

# 4. Por trabajador
print("=== POR TRABAJADOR ===")
resumen = df.groupby("Trabajador")["Cumplimiento_%"].mean().round(1)
print(resumen)
print()

# 5. Analisis del agente
mejor = df.loc[df["Cumplimiento_%"].idxmax()]
peor = df.loc[df["Cumplimiento_%"].idxmin()]

print(f"Mejor dia: {mejor['Fecha']} - {mejor['Trabajador']} con {mejor['Cumplimiento_%']}%")
print(f"Peor dia: {peor['Fecha']} - {peor['Trabajador']} con {peor['Cumplimiento_%']}% y {peor['Errores']} errores")

if promedio >= 100:
    print("Recomendacion: Excelente, van por encima de la meta. Mantener ritmo.")
elif promedio >= 90:
    print("Recomendacion: Buen nivel, revisar el dia de menor rendimiento para corregir.")
else:
    print("Recomendacion: Hay que mejorar, revisar errores y tiempos.")
