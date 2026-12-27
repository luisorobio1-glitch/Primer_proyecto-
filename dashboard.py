import pandas as pd
import matplotlib.pyplot as plt

# 1. Leer Excel
df = pd.read_excel("datos_prueba.xlsx")
df["Cumplimiento_%"] = (df["Realizado"] / df["Meta"] * 100).round(1)

# 2. Configurar el dashboard
plt.figure(figsize=(10, 6))

# Grafico 1: Cumplimiento por dia
plt.subplot(2, 1, 1)
for trabajador in df["Trabajador"].unique():
    datos = df[df["Trabajador"] == trabajador]
    plt.plot(datos["Fecha"], datos["Cumplimiento_%"], marker="o", label=trabajador)

plt.axhline(100, color="green", linestyle="--", label="Meta 100%")
plt.title("DASHBOARD DE PRODUCTIVIDAD")
plt.ylabel("Cumplimiento %")
plt.legend()
plt.grid(True)

# Grafico 2: Errores por dia
plt.subplot(2, 1, 2)
for trabajador in df["Trabajador"].unique():
    datos = df[df["Trabajador"] == trabajador]
    plt.bar(datos["Fecha"] + " " + trabajador, datos["Errores"], label=trabajador)

plt.title("Errores por dia y trabajador")
plt.ylabel("Errores")
plt.xticks(rotation=30)
plt.grid(True)

plt.tight_layout()
plt.savefig("dashboard.png")
print("Dashboard creado: dashboard.png")
print("Abre el archivo dashboard.png para verlo")
