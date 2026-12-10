# Actividad 1: fuentes, EDA y preparación de datos

## Idea candidata y datos necesarios

Continuamos provisionalmente con el comparador de planes de pensiones de la propuesta 1. La muestra permite comparar planes por entidad gestora, categoría/plazo y rentabilidad histórica. No mide riesgo futuro ni permite recomendar una inversión adecuada a una persona; el MVP solo facilita comparar datos publicados.

Ya tenemos una muestra de planes del sistema individual, con rentabilidades, partícipes, patrimonio y categoría. Para una versión completa faltan datos actualizados de comisiones, riesgo, condiciones de contratación y perfil del usuario.

## Fuente: INVERCO, fondos de pensiones

- **Origen y acceso:** INVERCO, [estadística de fondos de pensiones](https://www.inverco.es/temas-estadistica/fondos-de-pensiones/) e [IIC Nacionales](https://www.inverco.es/temas-estadistica/iic-nacionales/). Probando dos metodos, descarga manual de informes PDF para los fondos de pensiones y de ZIP con los CSV para los IIC Nacionales; los ficheros de Fondos de Pensiones usados están en `src/data/raw/PSIoctubre26/` y los de IIC en `datos_bronze/`. Muestra con fecha de informe 31 de octubre de 2026.
- **Método de obtención:** descargar los informes de la misma sección, conservar los PDF en `src/data/raw/` y ejecutar los pasos descritos en [`src/data/README.md`](../../src/data/README.md).
- **Condiciones de uso:** la página identifica a INVERCO como proveedor, pero no se ha localizado en el material descargado una licencia explícita que autorice redistribuir los ficheros o republicar tablas. Por prudencia, no se afirma que la redistribución esté permitida; antes de publicar los datos completos o muestras se debe confirmar con INVERCO. La transformación para análisis local queda documentada.
- **Privacidad:** los registros describen planes y agregados, no personas físicas. No se incorporan respuestas personales del cuestionario a esta fuente. No hay credenciales.
- **Frecuencia y cobertura:** informe mensual identificado como octubre de 2026; cobertura de planes de pensiones del sistema individual en España y categorías publicadas por INVERCO. La publicación puede ir después del periodo informado. Un corte mensual sirve para una comparación orientativa, pero requiere actualizarlo para mostrar datos vigentes.
- **Granularidad:** una fila representa un plan dentro de una categoría/informe. `nombre_plan` identifica el producto de forma descriptiva; `grupo_financiero` y `categoria` permiten agrupar. Rentabilidades son porcentajes, `cuenta_posicion` y flujos se publican en miles de euros y `participes`/`beneficiarios` son recuentos. No se fusionan fuentes externas.

## EDA y controles

El código [eda_planes.py](../../src/scripts/eda_planes.py) inspecciona la salida silver disponible: dimensiones, tipos, nulos, duplicados exactos, distribuciones de categoría y plazo, resumen numérico y rentabilidades negativas o ausentes. Ejecutarlo con `uv run python -m src.scripts.eda_planes` después de generar silver. No se anotan cifras no verificadas mediante ejecución.

Las rentabilidades negativas no son necesariamente errores y se conservan. Los nulos se informan porque pueden reflejar ausencia de dato publicado; no se imputan. La comprobación de duplicados exactos no sustituye a una clave de negocio: un mismo plan puede aparecer en informes o categorías distintas.

### Controles y página de EDA

Además de las cifras por consola, la app tiene una página de EDA en
[`src/frontend/pages/2_EDA.py`](../../src/frontend/pages/2_EDA.py). Muestra dimensiones,
tipos, nulos, duplicados, controles de rango, frecuencias de categoría/plazo y la
distribución de la rentabilidad a 1 año. Se abre con:

```bash
uv run streamlit run src/frontend/app.py
```

### Corrección de `plazo`

La primera versión asignaba `largo` a todo lo que no fuera “corto”, así que los planes
garantizados aparecían como largo plazo. Ahora `plazo` toma tres valores: `corto`,
`largo` y `garantizado`. El cambio está en `_plazo()` y la versión anterior quedó
comentada en el código.


## Pipeline y decisiones

El pipeline existente en [data_processing.py](../../src/utils/data_processing.py) extrae tablas de los PDF, normaliza números con separador decimal español, añade metadatos del informe y combina CSV en `src/data/silver/planes.csv`. Conserva las columnas de detalle; `plazo` se deriva de la categoría. La extracción depende de la estructura de las tablas PDF, por lo que debe revisarse si INVERCO cambia su formato.

Para repetir desde los PDF: `uv run python -m src.scripts.data_processing`. Para diagnosticar silver: `uv run python -m src.scripts.eda_planes`. La comparación cuantitativa antes/después y la validación final deben completarse con la salida de esos comandos; no se han ejecutado en esta sesión.

### Limpieza aplicada

- Normalización de espacios en las columnas de texto.
- `fecha_informe` pasa de texto (“31 de octubre del 2026”) a fecha.
- `posicion` a entero y el resto de columnas a numéricas.
- Eliminación de duplicados exactos.
- `plazo` recalculado con las tres categorías.
- No se imputan nulos ni se borran rentabilidades negativas: ambos pueden ser válidos.

## Comparación antes/después

El pipeline genera la tabla de control en
[`docs/evidencias/antes_despues.md`](../evidencias/antes_despues.md) cada vez que se
ejecuta. Incluye filas, columnas, duplicados exactos, nulos totales, nulos de
rentabilidad a 1 año, valores fuera del rango −100/100 e importes negativos.

La muestra inicial tiene 1.347 filas y 26 columnas. Las cifras de después y los
duplicados eliminados se completan con esa evidencia al ejecutar el pipeline.


## Conclusión provisional

La fuente parece adecuada para demostrar un comparador descriptivo de planes y preparar silver. No basta para recomendaciones financieras personalizadas ni para evaluar riesgo, costes o adecuación. La viabilidad final depende de confirmar las condiciones de reutilización y de revisar los resultados del EDA y la extracción sobre los ficheros originales.
