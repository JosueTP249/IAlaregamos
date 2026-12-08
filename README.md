# IAlaregamos 🚇

Pronóstico y análisis de la afluencia del Metro de la Ciudad de México.

## Resumen

IAlaregamos es un proyecto de ciencia de datos que usa los datos abiertos de afluencia diaria del Sistema de Transporte Colectivo Metro de la CDMX para responder cuatro preguntas:

1. ¿Cuánta gente usará cada estación y cada línea en los próximos días y meses?
2. ¿Cuánto cambian esas cifras por festivos, vacaciones, lluvia y eventos masivos?
3. ¿Qué estaciones se parecen entre sí por su patrón de uso?
4. ¿Cómo pueden usarse esos grupos para mejorar el pronóstico?

Los datos vienen del portal de datos abiertos de la Ciudad de México ([datos.cdmx.gob.mx](https://datos.cdmx.gob.mx/dataset/afluencia-diaria-del-metro-cdmx)) y cubren del 1 de enero de 2021 al 31 de octubre de 2026.

## Contexto y motivación

El Metro es la columna vertebral del transporte público de la ciudad, y su demanda cambió mucho en los últimos años: la pandemia, los cierres prolongados de tramos de la Línea 12 y de la Línea 1, la reapertura de esos tramos y el cambio en las formas de pago dejaron una serie de tiempo con quiebres fuertes. Entender esos cambios y anticipar la demanda sirve para planear mantenimiento en temporadas de baja afluencia, reforzar el servicio cuando se espera más gente y evaluar el efecto real de obras, eventos y calendario sobre el uso del sistema.

## Objetivos

**Objetivo general.** Pronosticar la afluencia diaria y mensual del Metro de la CDMX por estación y por línea, y explicar qué factores la mueven.

**Objetivos específicos.**

1. Construir un pronóstico de la afluencia diaria y mensual por estación y por línea, comparando varios modelos contra una referencia sencilla.
2. Medir el efecto de los días festivos, los puentes, las vacaciones escolares, la temporada de lluvias y los partidos y conciertos sobre la demanda.
3. Agrupar las estaciones por patrón de uso (por ejemplo dormitorio, laboral, comercial, turística o de transbordo) y describir cada grupo.
4. Usar esos grupos como estructura para mejorar el pronóstico.

## Alcance

El proyecto cubre las cuatro partes anteriores. Se descartó el perfil horario de cada grupo (hora pico de entrada frente a la de salida): los datos son diarios y solo registran entradas, sin hora ni salidas, así que esa pregunta no se puede responder con ellos. En su lugar, cada grupo se describirá con perfiles semanales y estacionales.

Queda fuera del alcance actual el histórico de 2010 a 2020, que el portal ofrece como otro archivo con estructura distinta (sin tipo de pago). Se podría incorporar más adelante para series más largas.

## Datos

| Archivo | Contenido |
|---|---|
| Afluencia simple (octubre de 2026) | Entradas diarias por estación. Columnas: `fecha`, `anio`, `mes`, `linea`, `estacion`, `afluencia`. 415,350 filas, del 2021-01-01 al 2026-10-31. |
| Afluencia desglosada (octubre de 2026) | Lo mismo, separado por tipo de pago (`tipo_pago`: boleto, prepago y gratuidad). 1,246,050 filas, tres por cada fila del archivo simple. |
| Diccionarios de datos | Describen las columnas de otros dos conjuntos del portal. No coinciden exactamente con las columnas de los archivos usados. |

La variable medida es el número de personas que entran a cada estación en un día. No se registran salidas.

Los dos archivos de datos son consistentes entre sí: las 415,350 combinaciones de fecha, línea y estación coinciden, y la suma de boleto, prepago y gratuidad iguala la afluencia total en todas las filas (6,417,223,013 entradas en el periodo).

## Calidad de los datos y limpieza

**Problemas encontrados y cómo se resolvieron**

- **Codificación mezclada.** Algunas filas traen texto mal decodificado (por ejemplo `LÃ­nea 1`) y otras `Linea 1` sin acento. Se reparó y normalizó el texto: las líneas pasaron de 24 variantes a las 12 reales (1 a 9, 12, A y B).
- **Nombres de estación duplicados.** Había 218 nombres por variantes de escritura. Tras normalizar quedan 163 estaciones únicas, de las cuales 28 aparecen en más de una línea (los transbordos: Pantitlán en 4 líneas, Tacubaya y Chabacano en 3, entre otras).
- **Cobertura completa.** Cada día tiene 195 combinaciones línea-estación, sin huecos ni duplicados.

**Los ceros son sobre todo cierres reales.** El archivo tiene 29,767 registros con afluencia cero. De ellos, 29,402 forman rachas de siete días seguidos o más (cierres de estaciones o tramos) y 365 son ceros cortos. Las rachas más largas son de la Línea 12 (de mayo de 2021 a enero de 2024, por tramos) y de varias estaciones de la Línea 1 (entre 2022 y 2025). También hay cierres menores en las líneas 2, 3, 7 y 9.

El script añade tres marcas: `cero`, `cierre` (racha de siete días o más) y `cero_corto` (racha menor a siete días, por verificar). Los cierres no se deben tratar como demanda baja: se excluyen del entrenamiento o se modelan aparte. Los 365 ceros cortos requieren revisión (por ejemplo, hay un cero el 2021-01-09 en 34 estaciones y grupos de ceros en marzo, mayo y septiembre de 2026; todavía no se sabe qué los causó).

**Cambio estructural en el tipo de pago.** El boleto prácticamente desaparece en 2024. Participación aproximada de cada tipo en las entradas:

| Año | Boleto | Prepago | Gratuidad |
|---|---|---|---|
| 2021 | 30% | 61% | 9% |
| 2022 | 28% | 60% | 11% |
| 2023 | 21% | 67% | 12% |
| 2024 | 0.2% | 87% | 13% |
| 2025 | 0% | 81% | 19% |
| 2026 | 0% | 87% | 13% |

Por este quiebre, el pronóstico principal usa el total (boleto, prepago y gratuidad sumados) y el desglose por tipo se analiza aparte.

## Primeras observaciones

- **Tendencia.** El promedio diario de entradas en toda la red pasó de unos 2.2 millones en 2021 a unos 3.45 millones en 2026. Parte de la subida se debe a la reapertura de tramos cerrados y no solo a la recuperación de la demanda.
- **Patrón semanal.** Entre semana hay de 3.2 a 3.4 millones de entradas diarias, el sábado unos 2.7 millones y el domingo unos 1.8 millones.
- **Extremos.** Los días más bajos de la serie caen en enero de 2021 y los más altos en noviembre de 2025.

## Metodología

### Pronóstico por estación y por línea

- Varios modelos, por ejemplo uno estacional sencillo, Prophet, SARIMA y gradient boosting con variables de calendario.
- Enfoque jerárquico (estación, línea y red) para que los totales cuadren.
- Validación con *rolling origin* (varios cortes en el tiempo). Toda comparación incluye una referencia ingenua estacional, como «mismo día de la semana anterior», y se mide con MAE y WAPE.
- Los cierres se excluyen del entrenamiento o se modelan por separado.

### Efecto de calendario, clima y eventos

Regresión con efectos fijos por estación, día de la semana y tendencia, o bien el pronóstico anterior usando estas variables como regresores. Los partidos y conciertos se miden en las estaciones cercanas al recinto, comparadas con estaciones parecidas. El Mundial de 2026 cae dentro del periodo de los datos y es un caso de estudio especialmente interesante.

### Agrupación de estaciones por patrón de uso

Como los datos registran entradas y no salidas, categorías como dormitorio o laboral se aproximan con características de cada estación:

- Razón entre fin de semana y entre semana.
- Caída en vacaciones frente a periodo escolar.
- Estacionalidad mensual.
- Proporción de gratuidad y prepago.
- Tamaño y volatilidad.

Se aplica k-means o clustering jerárquico y cada grupo se nombra después de revisar sus perfiles y su ubicación en el mapa. Para marcar transbordos y estaciones turísticas se necesita el catálogo de estaciones con coordenadas.

### Pronóstico con la estructura de grupos

Los grupos se usan como estructura para pronosticar (compartir información entre estaciones parecidas, o pronosticar por grupo y distribuir hacia las estaciones). Por eso el clustering va antes del modelo final.

## Datos externos necesarios

| Variable | Fuente prevista |
|---|---|
| Festivos y puentes | Calendario oficial |
| Vacaciones escolares | Calendario de la SEP por ciclo escolar |
| Lluvia | Precipitación diaria histórica de CDMX (Open-Meteo, NASA POWER o SMN) |
| Partidos y conciertos | Lista armada a mano por recinto: Estadio Azteca, Foro Sol, Palacio de los Deportes y Estadio Olímpico |
| Catálogo de estaciones | Portal de datos abiertos de la CDMX e IDEGEO/CentroGeo, con coordenadas |
| Población, empleo y uso de suelo del entorno | INEGI (complemento opcional) |

No hay una fuente única para los eventos masivos, así que esa lista será un trabajo manual y es la parte con más incertidumbre del proyecto.

## Riesgos y limitaciones

- **Solo entradas y solo datos diarios.** No hay salidas ni hora.
- **Cierres y reaperturas.** Cambian la demanda por razones operativas y pueden confundirse con efectos de calendario si no se controlan.
- **Quiebre del tipo de pago en 2024.** Limita los análisis por boleto y prepago a periodos comparables.
- **Ceros cortos sin explicar.** Hay que averiguar su causa antes de imputarlos o excluirlos.
- **Calidad de la lista de eventos.** Los resultados de partidos y conciertos dependerán de qué tan completa y precisa sea.
- **Tendencia fuerte.** Parte del crecimiento viene de reaperturas, lo que dificulta separar tendencia y recuperación.

## Plan de trabajo

| Paso | Actividad | Estado |
|---|---|---|
| 1 | Limpieza: líneas, estaciones y ceros | Hecho |
| 2 | Exploración: totales diarios, por línea y día de la semana, quiebres | En curso |
| 3 | Calendario y variables externas | Pendiente |
| 4 | Clustering de estaciones | Pendiente |
| 5 | Modelo de pronóstico y medición de efectos | Pendiente |

## Uso

Requiere Python con `pandas` y `unidecode`:

```bash
pip install pandas unidecode
python 01_limpieza_metro.py afluenciastc_simple_10_2026.csv afluenciastc_desglosado_10_2026.csv afluencia_limpia.csv.gz
```

El script genera `afluencia_limpia.csv.gz`, con una fila por fecha, línea y estación y las columnas `fecha`, `linea`, `estacion`, `afluencia`, `boleto`, `prepago`, `gratuidad`, `cero`, `racha_dias`, `cierre`, `cero_corto` y `dia_semana`.

Al leer el archivo limpio, conviene cargar `linea` como texto, porque mezcla números y letras:

```python
import pandas as pd
df = pd.read_csv("afluencia_limpia.csv.gz", parse_dates=["fecha"], dtype={"linea": str})
```

## Siguientes pasos

1. Armar el calendario de festivos, puentes y vacaciones SEP, y descargar la lluvia diaria.
2. Revisar los 365 ceros cortos.
3. Obtener el catálogo de estaciones con coordenadas.
4. Hacer el clustering de estaciones y luego el modelo de pronóstico.

## Estructura del repositorio y entorno de desarrollo

```
IAlaregamos/
├── data/        # CSV crudos y limpios (no se suben a Git)
├── notebooks/   # Exploración y modelado en Jupyter
├── api/         # API con FastAPI que sirve el modelo
├── web/         # App web (frontend)
├── pyproject.toml, uv.lock, .python-version   # Definición del entorno
└── verificar_entorno.py                       # Prueba rápida del entorno
```

Los datos no se versionan: cada quien descarga los CSV del portal y los guarda en `data/`. Los modelos entrenados (`*.joblib`, `*.pkl`) tampoco se suben.

### Levantar el entorno en otra computadora

1. Instala [uv](https://docs.astral.sh/uv/). En Windows (PowerShell):

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   En macOS o Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`

2. Clona el repositorio y entra a la carpeta:

   ```bash
   git clone https://github.com/JosueTP249/IAlaregamos.git
   cd IAlaregamos
   ```

3. Crea el entorno con las versiones exactas de `uv.lock` (uv descarga Python si hace falta):

   ```bash
   uv sync
   ```

4. Comprueba que todo funciona; debe terminar con `Entorno OK`:

   ```bash
   uv run python verificar_entorno.py
   ```

5. En VS Code: `Ctrl+Shift+P` → **Python: Select Interpreter** → elige el de `.venv` (`.venv\Scripts\python.exe` en Windows). En los notebooks, selecciona ese mismo kernel.

Para agregar una librería usa `uv add nombre` (o `uv add --dev nombre` si solo sirve para desarrollo) y sube los cambios de `pyproject.toml` y `uv.lock`.

## Fuente de los datos

Portal de datos abiertos de la Ciudad de México: [Afluencia diaria del Metro CDMX](https://datos.cdmx.gob.mx/dataset/afluencia-diaria-del-metro-cdmx). Revisa la licencia vigente en el portal antes de redistribuir los datos.
