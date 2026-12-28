# Práctica de ETL · Producción ofensiva en LaLiga 2026-27

Trabajo grupal de la asignatura **Programación Orientada al Análisis de Datos** (Máster en Análisis de Datos Deportivos, URJC).

**Autores:** Alejandro Fernández Fraile, Ivan Liu Chang y Ronald Snayder Correa Roncancio.

El proyecto reúne un proceso ETL reproducible en Python y Quarto que combina datos de **Transfermarkt** (vía *web scraping* en `extraer.py`) y **Football-Data** (`SP1.csv`) sobre el corte de **LaLiga 2026-27** extraído el **26/11/2026**.

## Estructura del repositorio

- `extraer.py`: script de extracción de los 20 clubes, plantillas y clasificación desde Transfermarkt, más la descarga de resultados, tiros y `xG` desde Football-Data.
- `Analisis_LaLiga.qmd` y `Analisis_LaLiga.html`: memoria técnica completa con limpieza, cruces, métricas (`GA90`, `xG_tiro`, `Balance_xG`, `Balance_gol_xG`), gráficos interactivos/estáticos, consultas directas y anexo de código.
- `Resumen_Ejecutivo_LaLiga.qmd` y `Resumen_Ejecutivo_LaLiga.pdf`: resumen ejecutivo de 3 páginas orientado a cuerpo técnico (sin bloques de código).
- `data/`: copia local de los datos descargados el 26/11/2026 (`clubes.xlsx`, `jugadores.csv`, `clasificacion.parquet`, `partidos.csv` y `consulta.txt`).
- `resultados/`: tablas consolidadas y resúmenes exportados (`consolidado.csv`, `consolidado.parquet`, `resumen_equipos.csv`, `resumen_jugadores.csv`, `xg_equipos.csv` y `distribucion_edades.csv`).

## Cómo reproducirlo

Desde la raíz del proyecto:

1. `python extraer.py` para refrescar los datos en `data/` (no hace falta repetirlo para reproducir el corte del 26/11/2026).
2. `quarto render Analisis_LaLiga.qmd` para generar el informe completo en HTML autocontenido y exportar las tablas a `resultados/`.
3. `quarto render Resumen_Ejecutivo_LaLiga.qmd` para generar el resumen ejecutivo en PDF (requiere Typst, incluido en Quarto).
