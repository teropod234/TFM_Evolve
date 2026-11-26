from src.utils.data_processing import SILVER_DIR, load_data, filtrar_planes


if __name__ == "__main__":
    df = load_data(SILVER_DIR / "planes.csv")

    # banco, plazo (corto/largo) y rentabilidad mínima a 1 año
    resultado = filtrar_planes(
        df,
        banco="BBVA",
        plazo="largo",
        rentabilidad_min=3,
    )
    print(resultado.head(10))
