from pathlib import Path
import sys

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
    st.dataframe(tabla, use_container_width=True)

    st.subheader("Controles de calidad")
    st.json(validar_planes(df))

with categorias:
    st.subheader("Planes por categoría")
    st.bar_chart(df["categoria"].value_counts())

    st.subheader("Planes por plazo")
    st.bar_chart(df["plazo"].value_counts())

    st.subheader("Top 15 grupos financieros")
    st.bar_chart(df["grupo_financiero"].value_counts().head(15))

with numericas:
    rent = df["rentabilidad_1_anio"].dropna()

    st.subheader("Rentabilidad a 1 año")
    st.bar_chart(pd.cut(rent, bins=20).value_counts().sort_index())
    st.write(rent.describe().round(2))

    st.subheader("Patrimonio vs rentabilidad a 1 año")
    st.scatter_chart(
        df.dropna(subset=["cuenta_posicion", "rentabilidad_1_anio"]),
        x="cuenta_posicion",
        y="rentabilidad_1_anio",
        color="plazo",
    )
