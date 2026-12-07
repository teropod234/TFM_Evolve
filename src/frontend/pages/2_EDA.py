from pathlib import Path
import sys

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from src.utils.data_processing import SILVER_DIR, load_data, validar_planes

st.set_page_config(page_title="EDA planes", layout="wide")
st.title("EDA de planes de pensiones")
st.caption("Misma muestra silver que usa el comparador.")

ruta = SILVER_DIR / "planes.csv"
if not ruta.exists():
    st.warning("No está el fichero silver. Ejecuta antes: uv run python -m src.scripts.data_processing")
    st.stop()

df = load_data(ruta)


def barras(serie, etiqueta):
    """Convierte un value_counts en una tabla simple para st.bar_chart."""
    datos = serie.reset_index()
    datos.columns = [etiqueta, "planes"]
    return datos


# Heatmap de correlación al principio
st.subheader("Correlación entre variables")

columnas = [
    "rentabilidad_1_anio",
    "rentabilidad_3_anios",
    "rentabilidad_5_anios",
    "rentabilidad_10_anios",
    "participes",
    "cuenta_posicion",
    "aportacion_neta",
]
columnas = [c for c in columnas if c in df.columns]

corr = df[columnas].corr().round(2).reset_index()
corr = corr.melt(id_vars="index", var_name="columna", value_name="valor")
corr.columns = ["fila", "columna", "valor"]

mapa = (
    alt.Chart(corr)
    .mark_rect()
    .encode(
        x=alt.X("columna:N", sort=None, title=None),
        y=alt.Y("fila:N", sort=None, title=None),
        color=alt.Color("valor:Q", scale=alt.Scale(scheme="redblue", domain=[-1, 1])),
        tooltip=["fila", "columna", "valor"],
    )
    .properties(width="container", height=360)
)
st.altair_chart(mapa)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Filas", len(df))
c2.metric("Columnas", df.shape[1])
c3.metric("Duplicados", int(df.duplicated().sum()))
c4.metric("Nulos", int(df.isna().sum().sum()))

resumen, categorias, numericas = st.tabs(["Resumen", "Categorías", "Numéricas"])

with resumen:
    st.subheader("Tipos y nulos por columna")
    tabla = pd.DataFrame(
        {
            "tipo": df.dtypes.astype(str),
            "nulos": df.isna().sum(),
            "nulos_%": (df.isna().mean() * 100).round(1),
        }
    )
    st.dataframe(tabla, width="stretch")

    st.subheader("Controles de calidad")
    st.json(validar_planes(df))

with categorias:
    st.subheader("Planes por categoría")
    st.bar_chart(
        barras(df["categoria"].value_counts(), "categoria"),
        x="categoria",
        y="planes",
    )

    st.subheader("Planes por plazo")
    st.bar_chart(
        barras(df["plazo"].value_counts(), "plazo"),
        x="plazo",
        y="planes",
    )

    st.subheader("Top 15 grupos financieros")
    st.bar_chart(
        barras(df["grupo_financiero"].value_counts().head(15), "grupo"),
        x="grupo",
        y="planes",
    )

with numericas:
    rent = df["rentabilidad_1_anio"].dropna()

    st.subheader("Rentabilidad a 1 año")
    cortes = pd.cut(rent, bins=20).value_counts().sort_index()
    cortes.index = cortes.index.astype(str)
    st.bar_chart(barras(cortes, "tramo"), x="tramo", y="planes")
    st.write(rent.describe().round(2))

    st.subheader("Patrimonio vs rentabilidad a 1 año")
    st.scatter_chart(
        df.dropna(subset=["cuenta_posicion", "rentabilidad_1_anio"]),
        x="cuenta_posicion",
        y="rentabilidad_1_anio",
        color="plazo",
    )
