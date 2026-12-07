## DESCARGA DE LOS ARCHIVOS DESDE LA WEB DE INVERCO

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
    r"C:\Users\twist\Desktop\Máster en Data Science\TFM\TFM_Evolve\Actividad 1\datos_bronze"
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
                header=1
            )
        except UnicodeDecodeError:
            df = pd.read_csv(
                BytesIO(contenido),
                sep=";",
                encoding="cp1252",
                header=1
            )

        df = df.iloc[:-2].reset_index(drop=True)
        df["tipo"] = nombre
        dataframes[nombre] = df

print(f"DataFrames cargados: {len(dataframes)}")
print(list(dataframes.keys()))

######Unirlos todos en una sola tabla

df_completo = pd.concat(dataframes.values(), ignore_index=True)

print(df_completo.head())
print(df_completo.shape)

## Exportar a sql

import sqlite3

ruta_sql = (
    r"C:\Users\twist\Desktop\Máster en Data Science\TFM\TFM_Evolve\Actividad 1"
    r"\iic_nacionales.db"
)

with sqlite3.connect(ruta_sql) as conexion:
    df_completo.to_sql(
        name="fondos",
        con=conexion,
        if_exists="replace",
        index=False
    )

print(f"Base de datos exportada a: {ruta_sql}")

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