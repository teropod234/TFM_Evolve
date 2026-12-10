from io import BytesIO
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile
import pandas as pd

url_zip = (
    "https://www.inverco.es/files/estadisticas/fondos_inversion/"
    "2610_Octubre-2026/informacion+publica+fondos+inversion-311026.zip"
)

carpeta_descarga = Path(
    r"C:\Users\twist\Desktop\Máster en Data Science\TFM\datos_inverco"
)
carpeta_descarga.mkdir(parents=True, exist_ok=True)

ruta_zip = carpeta_descarga / "informacion+publica+fondos+inversion-311026.zip"

# Descargar el ZIP
solicitud = Request(url_zip, headers={"User-Agent": "Mozilla/5.0"})
with urlopen(solicitud, timeout=60) as respuesta:
    ruta_zip.write_bytes(respuesta.read())

print(f"ZIP descargado en: {ruta_zip}")

# Importar solamente los CSV de la carpeta "Categorias Fondos"
dataframes = {}

with ZipFile(ruta_zip, "r") as archivo_zip:
    miembros = []

    for miembro in archivo_zip.namelist():
        partes = miembro.replace("\\", "/").split("/")
        esta_en_categorias_fondos = any(
            parte.casefold() == "categorias fondos"
            for parte in partes
        )

        if miembro.lower().endswith(".csv") and esta_en_categorias_fondos:
            miembros.append(miembro)

    if not miembros:
        print(
            'No se encontraron CSV dentro de una carpeta llamada '
            '"Categorias Fondos" en el ZIP.'
        )

    for miembro in miembros:
        nombre = Path(miembro).stem
        contenido = archivo_zip.read(miembro)

        try:
            df = pd.read_csv(
                BytesIO(contenido),
                sep=";",
                encoding="utf-8-sig",
                header=1,
                thousands=".",
                decimal=","
            )
        except UnicodeDecodeError:
            df = pd.read_csv(
                BytesIO(contenido),
                sep=";",
                encoding="cp1252",
                header=1,
                thousands=".",
                decimal=","
            )

        df = df.iloc[:-2].reset_index(drop=True)
        df["tipo"] = nombre
        dataframes[nombre] = df

print(f"DataFrames cargados: {len(dataframes)}")
print(list(dataframes.keys()))

##Unirlos todos en una sola tabla

df_completo = pd.concat(dataframes.values(), ignore_index=True)

print(df_completo.head())
print(df_completo.shape)

print("Dimensiones:", df_completo.shape)

renombrar_columnas = {
    "Ranking": "ranking",
    "ISIN": "isin",
    "Número CNMV": "numero_cnmv",
    "Nombre del Fondo": "nombre_fondo",
    "V. Liquidat": "valor_liquidativo",
    "Rentabilidad mes": "rentabilidad_mes",
    "Rentabilidad año": "rentabilidad_anio",
    "Rent. 1 año": "rentabilidad_1_anio",
    "Rent. 3 años": "rentabilidad_3_anios",
    "Rent. 5 años": "rentabilidad_5_anios",
    "Rent. 10 años": "rentabilidad_10_anios",
    "Rent. 15 años": "rentabilidad_15_anios",
    "Rent. 20 años": "rentabilidad_20_anios",
    "Rent. 25 años": "rentabilidad_25_anios",
    "Partícipes": "participes",
    "Suscripciones": "suscripciones",
    "Suscripciones año": "suscripciones_anio",
    "Reembolsos": "reembolsos",
    "Reembolsos año": "reembolsos_anio",
    "Suscripciones netas": "suscripciones_netas",
    "Suscripciones netas año": "suscripciones_netas_anio",
    "Patrimonio": "patrimonio",
    "Var. patrimonio mes": "variacion_patrimonio_mes",
    "Var. patrimonio año": "variacion_patrimonio_anio",
    "Grupo Financiero": "grupo_financiero",
    "Código gestora": "codigo_gestora",
    "Nombre gestora": "nombre_gestora",
    "tipo": "tipo_fondo",
}

df_completo = df_completo.rename(columns=renombrar_columnas)

print(df_completo.columns.tolist())


# Número de filas y columnas
filas, columnas = df_completo.shape
print(f"Número de filas: {filas}")
print(f"Número de columnas: {columnas}")

# Tipos de datos y valores ausentes por columna
resumen = pd.DataFrame({
    "tipo_dato": df_completo.dtypes.astype(str),
    "valores_ausentes": df_completo.isna().sum(),
    "porcentaje_ausentes": (
        df_completo.isna().mean() * 100
    ).round(2)
})

print("\nResumen por columna:")
print(resumen)

# Número de filas duplicadas
duplicados = df_completo.duplicated().sum()
print(f"\nFilas duplicadas: {duplicados}")