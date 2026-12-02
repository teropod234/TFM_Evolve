# AGENTS.md

## Comandos

- Instalar dependencias: `uv sync`
- Pipeline completo (PDF → clean → silver): `uv run python -m src.scripts.data_processing`
- EDA por consola: `uv run python -m src.scripts.eda_planes`
- App Streamlit: `uv run streamlit run src/frontend/app.py`
- No hay tests ni linter configurados.

## Estructura y datos

- Los datos **no** están en `data/`, sino en `src/data/{raw,clean,silver}`.
  `raw` = PDF originales, `clean` = un CSV por informe, `silver/planes.csv` = tabla limpia.
- `src/utils/` tiene la lógica reutilizable; `src/scripts/` solo son ejecutables (`python -m`);
  `src/frontend/` es Streamlit y `pages/` se carga automáticamente.
- El pipeline depende del layout de los PDF de INVERCO: `COLS` en
  `src/utils/data_processing.py` mapea columnas por índice. Si cambia el PDF, revisar `COLS`
  antes de tocar el resto.
- `plazo` se deriva de `categoria`: `corto`, `largo` o `garantizado`. No volver a meter
  “garantizado” dentro de `largo`.
- Los CSV se escriben en `utf-8-sig` y los números del PDF vienen en formato español
  (`1.409,50`); usar `_numero()` / `_texto()`, no conversiones directas.

## Convenciones

- No imputar nulos de rentabilidad: los históricos vacíos son esperados.
- Mantener las versiones anteriores de código comentadas cuando se corrige algo
  (petición del usuario).
- No versionar `prompt.md`.
