import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Agente de Productividad", layout="wide")
st.title("📊 Agente Analista de Productividad")
st.write("Sube tu Excel y el agente te da el análisis + Dashboard")

# Subir archivo
archivo = st.file_uploader("Sube tu archivo Excel", type=["xlsx"])

if archivo is not None:
    df = pd.read_excel(archivo)
else:
    st.info("No has subido archivo, te muestro el de prueba")
    df = pd.read_excel("datos_prueba.xlsx")

df["Cumplimiento_%"] = (df["Realizado"] / df["Meta"] * 100).round(1)

# Indicadores
promedio = df["Cumplimiento_%"].mean()
col1, col2, col3 = st.columns(3)
col1.metric("Productividad Promedio", f"{promedio:.1f}%")
col2.metric("Total Errores", int(df["Errores"].sum()))
col3.metric("Total Realizado", int(df["Realizado"].sum()))

st.subheader("Tabla de datos")
st.dataframe(df)

# Por trabajador
st.subheader("Productividad por Trabajador")
resumen = df.groupby("Trabajador")["Cumplimiento_%"].mean().round(1)
st.bar_chart(resumen)

# Grafico de tendencia
st.subheader("Tendencia por Dia")
fig, ax = plt.subplots()
for trab in df["Trabajador"].unique():
    datos = df[df["Trabajador"] == trab]
    ax.plot(datos["Fecha"], datos["Cumplimiento_%"], marker="o", label=trab)
ax.axhline(100, color="green", linestyle="--", label="Meta 100%")
ax.set_ylabel("Cumplimiento %")
ax.legend()
ax.grid(True)
st.pyplot(fig)

# Analisis del agente
st.subheader("🤖 Análisis del Agente")
mejor = df.loc[df["Cumplimiento_%"].idxmax()]
peor = df.loc[df["Cumplimiento_%"].idxmin()]
st.write(f"**Mejor día:** {mejor['Fecha']} - {mejor['Trabajador']} con {mejor['Cumplimiento_%']}%")
st.write(f"**Peor día:** {peor['Fecha']} - {peor['Trabajador']} con {peor['Cumplimiento_%']}% y {peor['Errores']} errores")

if promedio >= 100:
    st.success("Recomendación: Excelente, van por encima de la meta. Mantener ritmo.")
elif promedio >= 90:
    st.warning("Recomendación: Buen nivel, revisar el día de menor rendimiento para corregir.")
else:
    st.error("Recomendación: Hay que mejorar, revisar errores y tiempos.")
