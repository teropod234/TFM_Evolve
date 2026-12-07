"""EDA sencillo de la muestra silver de planes de pensiones.

    Execute: 'uv run python -m src.scripts.eda_planes'
"""

from src.utils.data_processing import SILVER_DIR, load_data, validar_planes


def main():
    df = load_data(SILVER_DIR / "planes.csv")

    print("Dimensiones:", df.shape)
    print("\nTipos de datos:\n", df.dtypes)
    print("\nNulos por columna:\n", df.isna().sum())
    print("\nFilas duplicadas:", df.duplicated().sum())
    print("\nCategorías de plazo:\n", df["plazo"].value_counts(dropna=False))
    print("\nPlanes por categoría:\n", df["categoria"].value_counts(dropna=False))
    print("\nResumen de variables numéricas:\n", df.select_dtypes("number").describe().round(2))

    # Una rentabilidad negativa puede ser real; se informa, no se elimina.
    rent = df["rentabilidad_1_anio"]
    print("\nRentabilidad a 1 año negativa:", (rent < 0).sum())
    print("Rentabilidad a 1 año ausente:", rent.isna().sum())

    # Controles añadidos para la actividad 1
    print("\nControles de calidad:", validar_planes(df))
    print("\nTop 10 grupos financieros:\n", df["grupo_financiero"].value_counts().head(10))
    print("\nTipos de plan por plazo:\n", df.groupby("plazo")["nombre_plan"].count())
    print("\nRentabilidad 1 año (resumen):\n", rent.describe().round(2))
    print("\nFecha del informe:", df["fecha_informe"].dropna().unique())


if __name__ == "__main__":
    main()
