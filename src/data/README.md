# Datos

## Cómo obtener la muestra

1. Entrar en la sección de fondos de pensiones de INVERCO: <https://www.inverco.es/temas-estadistica/fondos-de-pensiones/>.
2. Descargar los informes del sistema individual de octubre de 2026 (PDF y CSV).
3. Guardar los PDF en `src/data/raw/`.

Los CSV originales que acompañan a los PDF también están en `src/data/raw/PSIoctubre26/`.
El PDF es la fuente que usa el pipeline, así que no hace falta editar los CSV a mano.

## Carpetas

| Carpeta | Contenido |
|---|---|
| `src/data/raw/` | PDF originales sin modificar (y el ZIP de INVERCO). |
| `src/data/clean/` | Un CSV por informe, generado desde el PDF. |
| `src/data/silver/` | `planes.csv`: tabla limpia que usan la app y el EDA. |

## Cómo se genera silver

```bash
uv run python -m src.scripts.data_processing
```

Pasos que hace el script:

1. Extrae la tabla de cada PDF de `raw/` y la guarda en `clean/`.
2. Junta todos los CSV y añade la columna `plazo` a partir de `categoria`.
3. Limpia textos, fechas, tipos y duplicados exactos, y vuelve a guardar `silver/planes.csv`.
4. Escribe la comparación antes/después en `docs/evidencias/antes_despues.md`.

## Variables principales

| Columna | Qué es |
|---|---|
| `nombre_plan` | Nombre del plan de pensiones. |
| `grupo_financiero` | Entidad gestora (BBVA, Santander, Mapfre...). |
| `categoria` | Categoría publicada por INVERCO (renta fija, variable, garantizados...). |
| `plazo` | Derivada de `categoria`: `corto`, `largo` o `garantizado`. |
| `rentabilidad_1_anio` | Rentabilidad a 1 año, en porcentaje. |
| `cuenta_posicion` | Patrimonio del plan, en miles de euros. |
| `participes`, `beneficiarios` | Número de personas. |
| `fecha_informe` | Fecha del informe (31 de octubre de 2026). |
| `fuente_pdf` | PDF del que sale la fila. |

Las rentabilidades de 30, 25 y 20 años suelen estar vacías porque el plan no tiene
esa antigüedad. Es un nulo esperado, no se imputa.

## Limitaciones

- Es un corte mensual, no datos en tiempo real.
- No incluye comisiones, riesgo ni condiciones de contratación.
- La extracción depende de la tabla del PDF; si INVERCO cambia el formato hay que
  revisar los índices de `COLS` en `src/utils/data_processing.py`.
- Antes de publicar la muestra completa hay que confirmar las condiciones de uso con INVERCO.
