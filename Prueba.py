import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🎮 Análisis Steam")

df = pd.read_csv("steam_store_data_2024.csv")

# -----------------------
# 1. EXPLORACIÓN
# -----------------------
st.subheader("Exploración")

st.write("Dimensiones:", df.shape)
st.write("Columnas:", df.columns.tolist())
st.dataframe(df.head(6))
st.dataframe(df.describe())

# -----------------------
# 3. FILTROS
# -----------------------
st.subheader("Filtros")

precio = st.slider("Precio mínimo", 0.0, float(df["price"].max()))
filtro_precio = df[df["price"] > precio]

descuento = st.slider("Descuento máximo (%)", 0, 100)
filtro_desc = df[df["salePercentage"] < descuento]

st.write("Juegos con precio mayor a", precio)
st.dataframe(filtro_precio)

st.write("Juegos con descuento menor a", descuento)
st.dataframe(filtro_desc)

# -----------------------
# 4. VARIABLE CATEGÓRICA
# -----------------------
st.subheader("Categoría de juegos")

def gama(precio):
    if precio < 10:
        return "Baja"
    elif precio <= 24:
        return "Media"
    else:
        return "Alta"

df["GamaJuego"] = df["price"].apply(gama)

conteo = df["GamaJuego"].value_counts()
st.write("Conteo:")
st.write(conteo)

# Gráfico
fig, ax = plt.subplots()
conteo.plot(kind="bar", ax=ax)
plt.title("Cantidad de juegos por gama")
st.pyplot(fig)

# -----------------------
# ANÁLISIS AGRUPADO
# -----------------------
st.subheader("Análisis agrupado")

grupo = df.groupby("GamaJuego").agg({
    "price": ["mean", "std"],
    "salePercentage": "mean"
})

st.dataframe(grupo)

# -----------------------
# 5. PREGUNTAS
# -----------------------
st.subheader("Preguntas")

# Convertir reviews a número (si se puede)
st.write("Promedio de reviews por gama:")
st.write(df.groupby("GamaJuego")["allReviews"].count())

# Juegos mejor valorados
top = df.sort_values(by="allReviews", ascending=False).head(10)
st.write("Top 10 juegos mejor valorados:")
st.dataframe(top[["title", "price", "allReviews"]])

# -----------------------
# 6. GUARDAR
# -----------------------
if st.button("Guardar"):
    df.to_csv("steam_store_data_2024_Actualizado.csv", index=False)
    st.success("Guardado ✅")