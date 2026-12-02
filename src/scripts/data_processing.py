from pathlib import Path

from src.utils.data_processing import (
    SILVER_DIR,
    juntar_csvs,
    limpiar_planes,
    load_data,
    transform_pdfs_to_csv,
    validar_planes,
)

ROOT = Path(__file__).resolve().parents[2]
EVIDENCIAS = ROOT / "docs" / "evidencias"


def escribir_antes_despues(antes, despues):
    """Guarda una tabla sencilla con el efecto de la limpieza."""
    controles = [
        ("Filas", "filas"),
        ("Columnas", "columnas"),
        ("Duplicados exactos", "duplicados_exactos"),
        ("Nulos totales", "nulos_totales"),
        ("Rentabilidad 1 año nula", "rentabilidad_1_anio_nula"),
        ("Rentabilidad fuera de rango", "rentabilidad_fuera_rango"),
        ("Importes negativos", "importes_negativos"),
    ]
    a = validar_planes(antes)
    d = validar_planes(despues)

    lineas = ["| Control | Antes | Después |", "|---|---|---|"]
    for nombre, clave in controles:
        lineas.append(f"| {nombre} | {a[clave]} | {d[clave]} |")

    EVIDENCIAS.mkdir(parents=True, exist_ok=True)
    (EVIDENCIAS / "antes_despues.md").write_text("\n".join(lineas), encoding="utf-8")


if __name__ == "__main__":
    # 1) PDF de raw -> CSV en clean
    transform_pdfs_to_csv()
    # 2) todos los CSV -> una tabla con plazo
    juntar_csvs()

    # 3) limpieza y validación de la tabla (silver)
    ruta = SILVER_DIR / "planes.csv"
    antes = load_data(ruta)
    despues = limpiar_planes(antes)

    despues.to_csv(ruta, index=False, encoding="utf-8-sig")
    escribir_antes_despues(antes, despues)

    print("Antes:", validar_planes(antes))
    print("Después:", validar_planes(despues))
