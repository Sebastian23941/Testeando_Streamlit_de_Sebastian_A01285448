import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Es necesario en la terminal -> pip install openpyxl

st.title("Dashboard de Vendedores")

#Cargar archivo de xlsx a csv
archivo_excel = "vendedores.xlsx"

# Leer el archivo Excel
df = pd.read_excel(archivo_excel)

# Convertirlo automáticamente a CSV (solo referencia, no se usa en la app)
df.to_csv("vendedores.csv", index=False, encoding="utf-8")

#Filtración de regiones con la tabla total-------------------------------

st.subheader("Filtrar tabla por región")

# Lista de regiones únicas
regiones = df["REGION"].unique()

# Menú desplegable
region_seleccionada = st.selectbox(
    "Selecciona una región:",
    ["Todas"] + list(regiones)
)

# Filtrar los datos según la región elegida
if region_seleccionada == "Todas":
    df_filtrado = df
else:
    df_filtrado = df[df["REGION"] == region_seleccionada]

# Mostrar la tabla filtrada
st.write(f"### Datos mostrados: {region_seleccionada}")
st.dataframe(df_filtrado, use_container_width=True)

#Grafica de ventas------------------------------------------------
st.subheader("Gráficas de desempeño de vendedores (total)")

# Crear tres columnas iguales
col1, col2, col3 = st.columns(3)

#Grafica de unidades vendidas
with col1:
    st.markdown("### Unidades Vendidas", unsafe_allow_html=True)
    fig1, ax1 = plt.subplots(figsize=(4, 3))
    ax1.bar(df["NOMBRE"], df["UNIDADES VENDIDAS"], color="skyblue")
    ax1.set_xticklabels(df["NOMBRE"], rotation=90, fontsize=8)
    plt.tight_layout()
    st.pyplot(fig1)

#Grafica de ventas totales
with col2:
    st.markdown("### Ventas Totales de ventas", unsafe_allow_html=True)
    fig2, ax2 = plt.subplots(figsize=(4, 3))
    ax2.bar(df["NOMBRE"], df["VENTAS TOTALES"], color="lightgreen")
    ax2.set_xticklabels(df["NOMBRE"], rotation=90, fontsize=8)
    plt.tight_layout()
    st.pyplot(fig2)

#Grafica de porcentaje de ventas
with col3:
    st.markdown("### Porcentaje de Ventas", unsafe_allow_html=True)
    fig3, ax3 = plt.subplots(figsize=(4, 3))
    ax3.bar(df["NOMBRE"], df["PORCENTAJE DE VENTAS"], color="salmon")
    ax3.set_xticklabels(df["NOMBRE"], rotation=90, fontsize=8)
    plt.tight_layout()
    st.pyplot(fig3)

#Identificar vendedor especifico ---------------------------------------
st.subheader("Buscar información de un vendedor específico")

# Lista de nombres de vendedores
nombres_vendedores = df["NOMBRE"].unique()

# Menú desplegable para seleccionar un vendedor
vendedor_seleccionado = st.selectbox("Selecciona un vendedor:", nombres_vendedores)

# Filtrar los datos del vendedor elegido
info_vendedor = df[df["NOMBRE"] == vendedor_seleccionado]

# Mostrar los datos del vendedor
st.write("#### Datos del vendedor seleccionado:")
st.dataframe(info_vendedor, use_container_width=True)
