from pathlib import Path
import sys

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.utils.data_processing import SILVER_DIR, load_data, filtrar_planes

st.title("Comparador de planes de pensiones")
st.caption("Datos de INVERCO. Responde las preguntas para ver planes que encajen.")

ruta = SILVER_DIR / "planes.csv"
if not ruta.exists():
    st.warning("No está el fichero silver. Ejecuta antes: uv run python -m src.scripts.data_processing")
    st.stop()

df = load_data(ruta)

bancos = ["Todos"] + sorted(df["grupo_financiero"].dropna().unique().tolist())

banco = st.selectbox("¿Qué banco utilizas actualmente?", bancos)
# plazo = st.selectbox("¿A qué plazo te gustaría invertir?", ["Todos", "corto", "largo"])
plazo = st.selectbox("¿A qué plazo te gustaría invertir?", ["Todos", "corto", "largo", "garantizado"])
rent = st.number_input("¿Qué rentabilidad mínima quieres a 1 año (%)?", value=0.0, step=0.5)

resultado = filtrar_planes(
    df,
    banco=None if banco == "Todos" else banco,
    plazo=None if plazo == "Todos" else plazo,
    rentabilidad_min=None if rent == 0 else rent,
)

columnas = [
    "nombre_plan",
    "grupo_financiero",
    "categoria",
    "plazo",
    "rentabilidad_1_anio",
    "cuenta_posicion",
    "participes",
]

st.write(f"{len(resultado)} planes")
if resultado.empty:
    st.info("No hay planes con esos filtros. Prueba a bajar la rentabilidad mínima.")
st.dataframe(resultado[columnas], use_container_width=True)
