# IAlaregamos 🚇

Pronóstico y análisis de la afluencia del Metro de la Ciudad de México · Proyecto de ciencia de datos · Noviembre de 2026
1. Resumen
IAlaregamos es un proyecto de ciencia de datos que usa los datos abiertos de afluencia diaria del Sistema de Transporte Colectivo Metro de la CDMX para responder cuatro preguntas: cuánta gente usará cada estación y cada línea en los próximos días y meses, cuánto cambian esas cifras por festivos, vacaciones, lluvia y eventos masivos, qué estaciones se parecen entre sí por su patrón de uso, y cómo pueden usarse esos grupos para mejorar el pronóstico.
La base son tres archivos descargados del portal de datos abiertos de la Ciudad de México (datos.cdmx.gob.mx): dos con datos, que cubren del 1 de enero de 2021 al 31 de octubre de 2026, y un diccionario de datos por cada uno. Ya se limpiaron y se unieron en un solo archivo de trabajo, con una fila por fecha, línea y estación.
2. Contexto y motivación
El Metro es la columna vertebral del transporte público de la ciudad, y su demanda cambió mucho en los últimos años: la pandemia, los cierres prolongados de tramos de la Línea 12 y de la Línea 1, la reapertura de esos tramos y el cambio en las formas de pago dejaron una serie de tiempo con quiebres fuertes. Entender esos cambios y poder anticipar la demanda sirve para planear mantenimiento en temporadas de baja afluencia, reforzar el servicio cuando se espera más gente y evaluar el efecto real de obras, eventos y calendario sobre el uso del sistema.
Proyectos académicos previos han usado estos mismos datos abiertos junto con calidad del aire y otros sistemas de transporte para predecir la concurrencia y definir temporadas viables de mantenimiento. IAlaregamos sigue esa línea, pero se centra en la estación como unidad de análisis y en medir el efecto del calendario y de los eventos.
3. Objetivos
Objetivo general. Pronosticar la afluencia diaria y mensual del Metro de la CDMX por estación y por línea, y explicar qué factores la mueven.
Objetivos específicos.
1.  Construir un pronóstico de la afluencia diaria y mensual por estación y por línea, comparando varios modelos contra una referencia sencilla.
2.  Medir el efecto de los días festivos, los puentes, las vacaciones escolares, la temporada de lluvias y los partidos y conciertos sobre la demanda.
3.  Agrupar las estaciones por patrón de uso (por ejemplo dormitorio, laboral, comercial, turística o de transbordo) y describir cada grupo.
4.  Usar esos grupos como estructura para mejorar el pronóstico.
4. Alcance
El proyecto cubre las cuatro partes anteriores. Se descartó un quinto componente que se había considerado: el perfil horario de cada grupo, es decir, la hora pico de entrada frente a la de salida. Los datos disponibles son diarios y solo registran entradas, sin hora ni salidas, por lo que esa pregunta no se puede responder con ellos. En su lugar, cada grupo se describirá con perfiles semanales y estacionales, que sí salen de los datos.
Queda fuera del alcance actual el histórico de 2010 a 2020. El portal lo ofrece como otro archivo, con estructura distinta (sin tipo de pago), y se podría incorporar más adelante si se quieren series más largas, por ejemplo para estudiar el sismo de 2017 o el periodo previo a la pandemia.
5. Datos
5.1 Archivos utilizados
Archivo
Contenido
Afluencia simple (octubre de 2026)
Entradas diarias por estación. Seis columnas: fecha, año, mes, línea, estación y afluencia. 415,350 filas, del 2021-01-01 al 2026-10-31.
Afluencia desglosada (octubre de 2026)
Lo mismo, separado por tipo de pago: boleto, prepago y gratuidad. 1,246,050 filas, tres por cada fila del archivo simple.
Dos diccionarios de datos
Describen las columnas de dos conjuntos del portal. Uno corresponde al histórico 2010 a 2020 y el otro a una versión por línea del desglose; ninguno coincide exactamente con las columnas de los archivos recibidos, que son las que se usan.
La fuente es el conjunto «Afluencia diaria del Metro CDMX» del portal de datos abiertos de la Ciudad de México. La variable medida es el número de personas que entran a cada estación en un día; no se registran salidas.
5.2 Consistencia entre archivos
Los dos archivos de datos son consistentes entre sí: las 415,350 combinaciones de fecha, línea y estación coinciden, y la suma de boleto, prepago y gratuidad iguala la afluencia total en todas las filas. El total de entradas del periodo es de 6,417,223,013 en ambos.
6. Calidad de los datos y limpieza
La limpieza se automatizó en un script (01_limpieza_metro.py) que produce el archivo de trabajo afluencia_limpia.csv.gz.
Problemas encontrados y cómo se resolvieron
• Codificación mezclada. Las primeras filas traen texto mal decodificado (por ejemplo «LÃ­nea 1») y otras «Linea 1» sin acento. Se reparó el texto y se normalizó. Las líneas pasaron de 24 variantes a las 12 reales: 1 a 9, 12, A y B.
• Nombres de estación duplicados. Había 218 nombres por variantes de escritura. Tras normalizar quedan 163 estaciones únicas, de las cuales 28 aparecen en más de una línea. Esas son los transbordos (Pantitlán en 4 líneas, Tacubaya y Chabacano en 3, entre otras).
• Cobertura completa. Cada día tiene 195 combinaciones línea-estación, sin huecos ni duplicados.
Los ceros son sobre todo cierres reales
El archivo tiene 29,767 registros con afluencia cero. De ellos, 29,402 forman rachas de siete días seguidos o más, es decir, cierres de estaciones o tramos, y solo 365 son ceros cortos. Las rachas más largas corresponden a la Línea 12 (de mayo de 2021 a enero de 2024, por tramos) y a varias estaciones de la Línea 1 (entre 2022 y 2025). También hay cierres menores en las líneas 2, 3, 7 y 9.
Por eso el script añade tres marcas: cero, cierre (racha de siete días o más) y cero_corto (racha menor a siete días, por verificar). Los cierres no se deben tratar como demanda baja: se excluirán del entrenamiento o se modelarán aparte.
Los 365 ceros cortos requieren revisión. Hay un cero el 2021-01-09 en 34 estaciones y grupos de ceros en marzo, mayo y septiembre de 2026. Todavía no se sabe qué los causó.
Un cambio estructural en el tipo de pago
El boleto prácticamente desaparece en 2024, y con él se concentran los ceros de ese tipo de pago (247,615 registros). La participación aproximada de cada tipo en las entradas fue:
Año
Boleto
Prepago
Gratuidad
2021
30%
61%
9%
2022
28%
60%
11%
2023
21%
67%
12%
2024
0.2%
87%
13%
2025
0%
81%
19%
2026
0%
87%
13%
Por este quiebre, el pronóstico principal usa el total (boleto, prepago y gratuidad sumados) y el desglose por tipo se trata en un análisis aparte.
7. Primeras observaciones
• Tendencia. El promedio diario de entradas en toda la red pasó de unos 2.2 millones en 2021 a unos 3.45 millones en 2026. Parte de la subida se debe a la reapertura de tramos cerrados y no solo a la recuperación de la demanda.
• Patrón semanal. Entre semana hay de 3.2 a 3.4 millones de entradas diarias, el sábado unos 2.7 millones y el domingo unos 1.8 millones.
• Extremos. Los días más bajos de la serie caen en enero de 2021 y los más altos en noviembre de 2025.
8. Metodología
8.1 Pronóstico por estación y por línea
• Se pronostica la afluencia diaria y mensual con varios modelos, por ejemplo uno estacional sencillo, Prophet, SARIMA y gradient boosting con variables de calendario.
• Como la serie tiene mucha tendencia y varios quiebres, se usa un enfoque jerárquico (estación, línea y red) para que los totales cuadren.
• La validación se hace con rolling origin, es decir, varios cortes en el tiempo y no una sola división. Toda comparación incluye una referencia ingenua estacional, como «mismo día de la semana anterior», y se mide con MAE y WAPE.
• Los cierres se excluyen del entrenamiento o se modelan por separado.
8.2 Efecto de calendario, clima y eventos
Se estiman los efectos de festivos y puentes, vacaciones escolares, lluvia, partidos y conciertos, con regresión con efectos fijos por estación, día de la semana y tendencia, o bien con los pronósticos del punto anterior usando esas variables como regresores. Los partidos y conciertos se miden en las estaciones cercanas al recinto, comparadas con estaciones parecidas. El Mundial de 2026 cae dentro del periodo de los datos y es un caso de estudio especialmente interesante.
8.3 Agrupación de estaciones por patrón de uso
Los datos registran entradas, no salidas, así que las categorías como dormitorio o laboral no se pueden medir de forma directa. Se aproximan con características de cada estación:
• Razón entre fin de semana y entre semana.
• Caída en vacaciones frente a periodo escolar.
• Estacionalidad mensual.
• Proporción de gratuidad y prepago.
• Tamaño y volatilidad.
Con ellas se aplica k-means o clustering jerárquico, y cada grupo se nombra después de revisar sus perfiles y su ubicación en el mapa. Para marcar transbordos y estaciones turísticas se necesita el catálogo de estaciones, con coordenadas y líneas que conectan.
8.4 Pronóstico con la estructura de grupos
Los grupos del paso anterior se usan como estructura para pronosticar, por ejemplo para compartir información entre estaciones parecidas o para pronosticar a nivel de grupo y distribuir hacia las estaciones. Por eso el clustering va antes del modelo final.
9. Datos externos necesarios
Variable
Fuente prevista
Festivos y puentes
Calendario oficial
Vacaciones escolares
Calendario de la SEP por ciclo escolar
Lluvia
Precipitación diaria histórica de CDMX (Open-Meteo, NASA POWER o SMN)
Partidos y conciertos
Lista armada a mano por recinto: Estadio Azteca, Foro Sol, Palacio de los Deportes y Estadio Olímpico
Catálogo de estaciones
Portal de datos abiertos de la CDMX e IDEGEO/CentroGeo, con coordenadas
Población, empleo y uso de suelo del entorno
INEGI, como complemento opcional del análisis espacial
No hay una fuente única para los eventos masivos, así que esa lista será un trabajo manual y es la parte con más incertidumbre del proyecto.
10. Riesgos y limitaciones
• Solo entradas y solo datos diarios. No hay salidas ni hora, y por eso se descartó el perfil horario.
• Cierres y reaperturas. Cambian la demanda por razones operativas, no de comportamiento, y pueden confundirse con efectos de calendario si no se controlan.
• Quiebre del tipo de pago en 2024. Limita los análisis por boleto y prepago a periodos comparables.
• Ceros cortos sin explicar. Hay que averiguar su causa antes de decidir si se imputan o se excluyen.
• Calidad de la lista de eventos. Los resultados de partidos y conciertos dependerán de qué tan completa y precisa sea.
• Tendencia fuerte. Parte del crecimiento viene de reaperturas, lo que dificulta separar tendencia y recuperación.
11. Plan de trabajo
Paso
Actividad
Estado
1
Limpieza: líneas, estaciones y ceros
Hecho
2
Exploración: totales diarios, por línea y día de la semana, quiebres
En curso (primeras observaciones listas)
3
Calendario y variables externas
Pendiente
4
Clustering de estaciones
Pendiente
5
Modelo de pronóstico y medición de efectos
Pendiente
12. Entregables
• 01_limpieza_metro.py: script de limpieza reproducible.
• afluencia_limpia.csv.gz: base de trabajo con una fila por fecha, línea y estación, con las columnas fecha, línea, estación, afluencia, boleto, prepago, gratuidad, cero, racha_dias, cierre, cero_corto y dia_semana.
• Mapa y descripción de los grupos de estaciones.
• Modelos de pronóstico con su validación y comparación.
• Estimación del efecto de festivos, vacaciones, lluvia y eventos.
13. Siguientes pasos
1.  Armar el calendario de festivos, puentes y vacaciones SEP, y descargar la lluvia diaria.
2.  Revisar los 365 ceros cortos.
3.  Obtener el catálogo de estaciones con coordenadas.
4.  Hacer el clustering de estaciones y luego el modelo de pronóstico.
