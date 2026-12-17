> [!IMPORTANT]
> ## Equipos de proyecto: 4 integrantes
>
> El proyecto final se hace en **equipos de 4 personas**, no en parejas. Lo más
> probable es que se junten **dos parejas de prácticas**.
>
> **Qué tienen que hacer, a más tardar el martes 1 de diciembre:**
>
> 1. Ponerse de acuerdo con otra pareja.
> 2. Escribir en **este README** los **nombres completos de los 4 integrantes,
>    en orden alfabético por apellido**.
> 3. **Los dos repositorios tienen que traer la misma lista de 4 nombres.** La
>    otra pareja escribe los mismos 4 nombres en el README de *su* repositorio.
>    Si la lista aparece en uno solo de los dos, el equipo no queda registrado.
>
> Las **prácticas se siguen entregando en pareja** y en este mismo repositorio;
> esto es solo para el proyecto y la presentación final.

# LUMINA

> **SEMILLA: 21**

En este repositorio haremos las practicas para programación para ciencia de datos

PONLE EL NOMBRE DE TU EQUIPO AQUI PARA QUE YO SEPA CUAL TEMA TE TOCO

EQUIPO:14-LUMINA

Integrantes: 
Carrillo Perez Mariana.
Dominguez Celis Aketzalli Valeria.

TEMA: Citas Medicas

Observaciones Repositorio:
1- No tiene requirements.txt
2- No tiene la carpeta datos/ 
3- No tiene las carpetas practica1 a practica6
4- No tiene la carpeta proyecto/

Listo ya estan los archivos requeridos.


---

## Observaciones del profesor

### Práctica 6 — evaluación (16-dic-2026)

**Calificación: 99 / 100**

Entregada el **12-dic-2026 a las 21:19**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Lo que destaca:** **Práctica correcta en el contenido.** Igual que con otro equipo, se recalculó todo desde su propio CSV limpio en vez de compararlo contra la solución, porque su P5 dejó 92,682 filas y la referencia 92,593. Con esa comparación, los dieciséis estadísticos, el IQR, Pearson y la tendencia temporal coinciden: el `mes_pico` de enero que parecía diferir era el máximo correcto de su propia tabla.

**Criterios cubiertos al 100 %:** Nombres exactos de los entregables; Requisitos de código (4 funciones, matplotlib, sin seaborn); Encabezado del JSON: archivo, pareja, seed; Las cuatro figuras (nombre literal y > 20 KB); `n_filas` (coincide con su propio CSV limpio); `estadisticas_numerica_1` (8 números + sesgo); `estadisticas_numerica_2` (8 números + sesgo); `outliers_iqr` (método IQR en las dos numéricas); `correlacion` (Pearson e interpretación); `tendencia_temporal` (mes, día y hora); `variables_derivadas`.

**Observaciones:**

1. Solo 2 commits tocaron `practica6/` y el mínimo son 3. Es lo único que les faltó en esta práctica.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 6 | 6 |
| Requisitos de Git (3+ commits, rama integrada) | 5.8 | 7 |
| Requisitos de código (4 funciones, matplotlib, sin seaborn) | 9 | 9 |
| Encabezado del JSON: archivo, pareja, seed | 4 | 4 |
| Las cuatro figuras (nombre literal y > 20 KB) | 18 | 18 |
| `n_filas` (coincide con su propio CSV limpio) | 4 | 4 |
| `estadisticas_numerica_1` (8 números + sesgo) | 12 | 12 |
| `estadisticas_numerica_2` (8 números + sesgo) | 10 | 10 |
| `outliers_iqr` (método IQR en las dos numéricas) | 12 | 12 |
| `correlacion` (Pearson e interpretación) | 8 | 8 |
| `tendencia_temporal` (mes, día y hora) | 7 | 7 |
| `variables_derivadas` | 3 | 3 |
| **Total** | **99** | **100** |

### Práctica 5 — evaluación (16-dic-2026)

**Calificación: 88 / 100**

Entregada el **12-dic-2026 a las 21:10**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Lo que destaca:** 16 funciones, una por paso, y el único equipo que reportó por su cuenta un campo extra, `n_fechas_no_convertibles`, que es justo la advertencia 3 del enunciado: contar los `NaT` que produce tu propia conversión. La intención de auditar el pipeline está, y es lo que pedía la práctica.

**Criterios cubiertos al 100 %:** Nombres exactos de los 3 entregables; Requisitos de Git (3+ commits, rama integrada); Requisitos de código (5 funciones, pandas); Encabezado de la bitácora; El `{tema}-limpio.csv` releído y verificado; `duplicados`; `categorica` (paso 2); `formatos_telefono` (paso 4); `emails` (paso 5); `agrupacion_datos_limpios` (paso 9).

**Observaciones:**

1. **Las cuentas no cuadran, y es la verificación 1 del enunciado.** `103000 − 3000 duplicados − 3826 outliers de la primera − 3648 de la segunda − 19 por nulos = 92,507`, pero la bitácora declara `filas_salida: 92682`. Son 175 filas de diferencia.
2. La causa está en `eliminar_outliers()` (línea 247): construyen las dos máscaras sobre el **mismo** dataframe y registran `int(fuera.sum())` de cada una por separado, pero después eliminan la unión. Una fila que es outlier en las dos numéricas se **cuenta dos veces en la bitácora y se elimina una sola vez**. Esas 175 filas son justo el traslape.
3. Se arregla contando contra lo ya marcado, no contra la columna: lleven una máscara acumulada y reporten `int((fuera & ~ya_eliminadas).sum())` para la segunda columna. Dos equipos lo resolvieron así y lo dejaron escrito en su código.
4. **`n_fechas_corregidas` = 40,978 contra 9,608 de la referencia**, y la causa es un solo parámetro: el `dayfirst=True` de su `pd.to_datetime` (línea 149). Lo comprobamos sobre su propio dataset: sin ese parámetro cambian 9,608 fechas y con él 40,978. No es que corrijan más, es que `dayfirst=True` **reinterpreta unas 31,000 fechas ambiguas y les cambia el valor** —un `05/06/2023` que era 5 de junio pasa a ser 6 de mayo—. Como el enunciado dice que el archivo trae tanto `DD/MM/YYYY` como `MM-DD-YYYY`, forzar el día primero rompe las segundas. Quítenlo y el número cae solo.
5. Los desajustes de `valores_imputados_numerica_1` y `_2` (por uno y por cuatro) y el de `filas_eliminadas_por_nulos` (19 contra 12) son consecuencia de las filas de más que llegaron al paso 8, no errores aparte: al corregir el traslape de outliers se acomodan.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los 3 entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (5 funciones, pandas) | 8 | 8 |
| Encabezado de la bitácora | 4 | 4 |
| El `{tema}-limpio.csv` releído y verificado | 16 | 16 |
| `filas_entrada` / `filas_salida` y que las cuentas cuadren | 2 | 6 |
| `duplicados` | 3 | 3 |
| `categorica` (paso 2) | 7 | 7 |
| `formatos_fecha` (paso 3) | 4.7 | 7 |
| `formatos_telefono` (paso 4) | 6 | 6 |
| `emails` (paso 5) | 4 | 4 |
| `outliers` (pasos 6 y 7) | 8 | 10 |
| `valores_faltantes` (paso 8) | 2.4 | 6 |
| `agrupacion_datos_limpios` (paso 9) | 7 | 7 |
| **Total** | **88** | **100** |

### Práctica 4 — evaluación (9-dic-2026)

**Calificación: 99 / 100**

Entregada el **6-dic-2026 a las 21:07**, dentro del plazo (la entrega cerraba el mar 8-dic), así que no lleva penalización por retraso.

**Lo que destaca:** Práctica correcta, y el README es de los mejores: reportaron los dos hallazgos que pedía el enunciado sin que valieran puntos — las filas con el mismo `id` y datos distintos, y el tamaño del grupo del que salió la categoría con el promedio más alto. Eso es justo la lectura crítica que se buscaba.

**Criterios cubiertos al 100 %:** Nombres exactos de los entregables; Requisitos de código (3 funciones, pandas); Encabezado del JSON: archivo, pareja, seed; `dimensiones` (separador `|` correcto); `valores_faltantes` (total y por columna); `duplicados`; `agrupacion_por_categoria` (`groupby`); `validacion_email` (regex con `.str`); `validacion_telefono` (regex con `.str`); `comparacion_con_p2`.

**Observaciones:**

1. Solo 2 commits tocaron `practica4/`, con un minuto de diferencia (6-dic 21:06 y 21:07): el mínimo son 3. Es lo único que les faltó.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 6.7 | 8 |
| Requisitos de código (3 funciones, pandas) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `dimensiones` (separador `|` correcto) | 6 | 6 |
| `valores_faltantes` (total y por columna) | 10 | 10 |
| `duplicados` | 6 | 6 |
| `agrupacion_por_categoria` (`groupby`) | 12 | 12 |
| `validacion_email` (regex con `.str`) | 14 | 14 |
| `validacion_telefono` (regex con `.str`) | 12 | 12 |
| `comparacion_con_p2` | 6 | 6 |
| **Total** | **99** | **100** |

### Práctica 3 — evaluación (16-nov-2026)

**Calificación: 100 / 100**

Entregada el **12-nov-2026 a las 19:21**, dentro del plazo (la entrega cerraba el vie 13-nov), así que no lleva penalización por retraso.

**Práctica correcta.** Los 9 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** De **99** en la P2 a **100**, y entregada el 12-nov, antes del cierre. Ocho funciones y los 40 campos del JSON correctos.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (NumPy, sin pandas) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `numerica_1` (8 estadísticos) | 20 | 20 |
| `numerica_2` (8 estadísticos) | 16 | 16 |
| `outliers_numerica_1` (±3 desviaciones) | 12 | 12 |
| `outliers_numerica_2` (±3 desviaciones) | 10 | 10 |
| `benchmark` (NumPy vs bucle puro) | 8 | 8 |
| **Total** | **100** | **100** |
### 2-nov-2026 — Correcciones de la Práctica 2

**Calificación de P2: 90 → 99 / 100.**

**Corrigieron sus dos observaciones** (commit del 28-oct, 23:39). Renombraron
`analisis2.py` a **`analisis_python.py`**, y dentro de `estadisticas_numerica_1` y
`estadisticas_numerica_2` cambiaron los nombres de los campos a **`n_valores_validos`**,
**`minimo`** y **`maximo`**. Los valores ya eran correctos, así que con el cambio de
nombres su JSON coincide campo por campo con la referencia en los doce criterios.

Esto les va a servir de inmediato: **de P3 en adelante la revisión del JSON es
automática** y busca esos nombres literales. Un campo bien calculado con el nombre
equivocado no se puede dar por bueno.

**Cómo se aplicó el reconocimiento.** Los seis equipos que tenían observaciones en la P2 las atendieron entre el 27 y el 28 de octubre. A quien corrigió y tenía 90 o más, su práctica queda en **99**; a quien tenía menos de 90, en **90**. El 100 se reserva para quien entregó bien desde la primera vez. En la tabla de calificaciones del curso su celda aparece como `anterior/vigente`: el primer número es la entrega original y **el segundo es el que cuenta**.

### Práctica 2 — evaluación (27-oct-2026)

**Calificación: 90 / 100**

Entregada el **26-oct-2026 a las 20:48**, dentro del plazo (la entrega cerraba el lun 26-oct), así que no lleva penalización por retraso.

**Lo que destaca:** 13 funciones y el cálculo correcto en **todos** los campos: los números coinciden con la referencia sin una sola diferencia. Lo único que los separó del 100 fueron los nombres.

**Criterios cubiertos al 100 %:** Requisitos de Git (3+ commits, rama integrada); Requisitos de código (5 funciones, `lambda`, `map`/`filter`); Encabezado del JSON: archivo, pareja, seed; `valores_unicos_categorica`; `conteo_por_categoria`; `categoria_mas_frecuente`; `top_3_categorias`; `promedio_por_categoria`; `filtrado` (percentil 90).

**Observaciones:**

1. El script se llama `analisis2.py` y debe llamarse **`analisis_python.py`**. El enunciado pide los nombres literales y lo advertía justo porque en P1 dos equipos perdieron puntos por esto.
2. Dentro de `estadisticas_numerica_1` y `estadisticas_numerica_2` nombraron los campos `n_validos`, `min` y `max`; el enunciado los pide como **`n_valores_validos`**, **`minimo`** y **`maximo`**. Los valores son correctos —coinciden exacto con la referencia—, así que esos campos se contaron a mitad de punto: lo que falló es el nombre del campo, no el cálculo. Conviene corregirlo porque de P3 en adelante la revisión del JSON es automática y busca esos nombres.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 5 | 10 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (5 funciones, `lambda`, `map`/`filter`) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `valores_unicos_categorica` | 10 | 10 |
| `conteo_por_categoria` | 10 | 10 |
| `categoria_mas_frecuente` | 6 | 6 |
| `top_3_categorias` | 8 | 8 |
| `estadisticas_numerica_1` (con mediana) | 9 | 12 |
| `estadisticas_numerica_2` (con mediana) | 6 | 8 |
| `promedio_por_categoria` | 6 | 6 |
| `filtrado` (percentil 90) | 4 | 4 |
| **Total** | **90** | **100** |

### 13-oct-2026 — Correcciones de la Práctica 1

**Calificación de P1: 81 → 90 / 100.**

**Corrigieron sus tres observaciones y además la nota opcional** (commit del 12-oct). Son el
único equipo del grupo que atendió también lo que era solo una sugerencia:

1. Ya abre con `=== RESUMEN DEL DATASET ===`.
2. Ya están los cinco encabezados de sección: `--- Dimensiones ---`,
   `--- Primeras 5 filas ---`, `--- Columna categórica: ... ---`,
   `--- Columna numérica: ... ---` y `--- Calidad de datos ---`.
3. La semilla ya dice **21**.
4. Aplicaron el `.strip()` que se les sugirió sin que contara para la calificación: ahora
   reportan 21 valores únicos y `Pediatria` con 13724, idéntico a la solución de referencia.

Su `resumen.txt` quedó alineado con la referencia en todos los campos. Lo único que sobra es
una línea `Errores numéricos: 0` que no está en el formato pedido; quítenla para que la
salida sea exactamente la del enunciado.

**Cómo se aplicó el reconocimiento.** Nueve de los diez equipos que tenían observaciones las atendieron entre el 8 y el 12 de octubre. A quien corrigió y tenía 90 o más, su práctica queda en **99**; a quien tenía menos de 90, en **90**. El 100 se reserva para quien entregó bien desde la primera vez. En la tabla de calificaciones del curso su celda aparece como `anterior/vigente`: el primer número es la entrega original y **el segundo es el que cuenta**.

### Práctica 1 — evaluación (8-oct-2026, 00:51 h)

**Calificación: 81 / 100**

Entregada el **3-oct-2026 a las 22:39**, dentro del plazo (la entrega cerraba el mar 6-oct), así que no lleva penalización por retraso.

**Criterios cubiertos al 100%:** Estructura del monorepo (6/6); Nombres exactos de los entregables; Requisitos de Git (3+ commits, rama mergeada); Python puro (sin `csv` ni `pandas`, lectura con `open`); Dimensiones: filas, columnas, nombres; Columna categórica (nombre, únicos, más frecuente); Columna numérica_1 (nombre, válidos, mín, máx); Calidad de datos (celdas vacías).

**Observaciones:**

1. Falta la línea de encabezado `=== RESUMEN DEL DATASET ===` con la que debe abrir el archivo.
2. Faltan los encabezados de sección del formato pedido: `--- Dimensiones ---`, `--- Primeras 5 filas ---`, `--- Columna categórica: ... ---`, `--- Columna numérica: ... ---`, `--- Calidad de datos ---`. El contenido puede estar, pero las secciones deben ir delimitadas tal como las muestra el enunciado.
3. La semilla reportada es incorrecta: pusieron `Seed: 100000` y su semilla es **21**.
4. Nota, **sin efecto en la calificación**: en la columna categórica no aplicaron `.strip()` al valor antes de contarlo, así que las variantes con espacios sobrantes cuentan como categorías distintas y reportan 28 valores únicos en lugar de 21. El enunciado no pedía ese `.strip()`, así que su lectura es válida y no se descontó nada. Tómenlo en cuenta de aquí en adelante: en P4 y P5 van a limpiar justo este tipo de ruido.
5. Vimos que el 7-oct a las 17:34 corrigieron la semilla en el `resumen.txt` (de `100000` a `21`). Se los reconocemos, pero la calificación de arriba corresponde a la entrega que estaba dentro del plazo, que es la que se califica. Tomar la versión corregida implicaría contarla como entrega del 7-oct, un día después del cierre, y con la penalización por retraso el resultado sería **menor** que el que tienen. Por eso se queda la calificación de la entrega original.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Estructura del monorepo (6/6) | 8 | 8 |
| Nombres exactos de los entregables | 10 | 10 |
| Requisitos de Git (3+ commits, rama mergeada) | 10 | 10 |
| Python puro (sin `csv` ni `pandas`, lectura con `open`) | 8 | 8 |
| Formato del `resumen.txt` (encabezado y secciones) | 0 | 9 |
| Encabezado: Archivo, Pareja, Seed | 5 | 10 |
| Dimensiones: filas, columnas, nombres | 10 | 10 |
| Primeras 5 filas (separadas con barra y espacios) | 0 | 5 |
| Columna categórica (nombre, únicos, más frecuente) | 12 | 12 |
| Columna numérica_1 (nombre, válidos, mín, máx) | 13 | 13 |
| Calidad de datos (celdas vacías) | 5 | 5 |
| **Total** | **81** | **100** |

### 26-sep-2026

**Estatus:** 6/6 de la estructura esperada.

Siguen con la estructura completa, sin pendientes.

### 23-sep-2026

**Estatus:** 6/6 de la estructura esperada.

¡Felicidades, completaron toda la estructura! Terminaron `resultados/` en `practica3` a `practica6` y agregaron `src/` a `proyecto/`. Ya les dejamos su dataset (`citas_medicas-ruido_100.csv` y `_100000.csv`) dentro de `datos/`.

📖 **Práctica 1 ya está disponible.** La encontrarán en `labs/P1/P1_setup_reconocimiento.md`, dentro del repositorio del profesor: https://github.com/ESCOMLCD/pcd202701/blob/main/labs/P1/P1_setup_reconocimiento.md — léanla completa antes de empezar a programar, ahí está todo lo que deben hacer, el formato exacto de `resumen.txt` y la fecha de entrega (mar 6-oct).

### 22-sep-2026

**Estatus:** 4/6 de la estructura esperada.

Agregaron la carpeta `datos/`, bien. Les falta: en `practica1` a `practica6` crear la carpeta `resultados/` (ya tienen `src/`); y en `proyecto/` crear la carpeta `src/` (ya tienen `resultados/` y `datos/`).

### SEMILLA21
**CITAS MEDICAS.**
Holaa, practica 1 terminada.

Practica1 corregida

### 26 / 10 / 2026
**PRACTICA2 TERMINADA**

### 28/10/26
**PRACTICA2 CORREGIDA**

SEMILLA21
**CITAS MÉDICAS**

### 12 / 11 / 2026
**PRACTICA3 Terminada**

### 30/11/2026
**PROYECTO FINAL**
Integrantes
Carrillo Pérez Mariana
Cruz Salgado Oscar
Domínguez Celis Aketzalli Valeria
González Aceves Luis Fernando

### 06 / 12 / 2026
**PRACTICA4 TERMINADA**

### Práctica 4 — Exploración y validación con pandas y expresiones regulares

**Fecha de finalización:** 06/12/2026
**Semilla 21 Citas Médicas**

**Descripción:**

Se realizó una exploración del conjunto de datos `citas_medicas-ruido_100000.csv` utilizando la biblioteca pandas. Se analizaron sus dimensiones, valores faltantes, registros duplicados y promedios de tiempo de espera agrupados por especialidad. También se validaron los formatos de correo electrónico y teléfono mediante expresiones regulares.

**Resultados principales:**

- **Dimensiones:** 103,000 filas y 9 columnas.
- **Valores faltantes:** 32,959.
- **Filas completamente duplicadas:** 3,000 (2.91%).
- **Identificadores duplicados:** 3,000.
- Se encontraron 28 variantes de especialidad, conservando las diferencias de mayúsculas, minúsculas y espacios.

**Agrupación por especialidad:**

- **Promedio más alto:** `OFTALMOLOGIA`, con 105.11 minutos.
  - Tamaño del grupo: 278 filas.
  - Valores numéricos no nulos: 267.
- **Promedio más bajo:** `  Oftalmologia  `, con 58.61 minutos.

**Validación de datos:**

- Correos electrónicos inválidos: 7,903 (7.99%).
- Teléfonos inválidos: 9,918 (10.03%).

**Comparación con la Práctica 2:**

El promedio de `tiempo_espera_min` fue de 72.70 minutos tanto en la Práctica 2 (Python) como en la Práctica 4 (pandas). La diferencia fue de 0.00, por lo que ambos resultados coinciden.

**Finalmente:**

Se realizó un diagnóstico de calidad de los datos sin modificar el archivo original. Se identificaron valores faltantes, registros duplicados, variantes en las categorías y formatos inválidos de correo electrónico y teléfono.


### PRACTICA ANTERIORES
## Descripción de las prácticas

### Práctica 1 — Setup y reconocimiento del dataset
Se configuró el entorno de trabajo con Python, VS Code y Git. Se realizó un primer análisis del dataset utilizando Python puro, identificando sus dimensiones, columnas, valores únicos, estadísticas básicas y celdas vacías.

### Práctica 2 — Procesamiento de datos con Python puro
Se procesó el dataset mediante listas, diccionarios y funciones. Se calcularon conteos por categoría, estadísticas descriptivas, promedios y filtros utilizando `map()`, `filter()` y `lambda`.

### Práctica 3 — Estadística descriptiva con NumPy
Se utilizaron arreglos de NumPy para calcular estadísticas descriptivas, identificar valores atípicos y comparar el rendimiento de NumPy con los cálculos realizados mediante Python puro.

### Práctica 4 — Exploración y validación con pandas
Se analizaron las dimensiones, valores faltantes, duplicados y promedios por categoría del dataset. También se validaron correos electrónicos y teléfonos mediante expresiones regulares y se compararon los resultados con la Práctica 2.



### Práctica 5 — Limpieza y transformación de datos con pandas

**Fecha de finalización:** 12/12/2026  
**Semilla:** 21  
**Dataset:** Citas Médicas

**Descripción:**

Se implementó un proceso de limpieza y transformación de datos utilizando pandas. Se eliminaron registros duplicados, se estandarizaron las categorías, se corrigieron los formatos de fecha y teléfono, se marcaron los correos electrónicos inválidos y se corrigieron los puntos decimales. Posteriormente, se identificaron y eliminaron valores atípicos y se trataron los valores faltantes mediante eliminación de filas e imputación con mediana y moda.

**Resultados principales:**

- **Registros de entrada:** 103,000.
- **Registros de salida:** 92,682.
- **Duplicados eliminados:** 3,000.
- **Filas únicas eliminadas por valores atípicos:** 7,299.
- **Filas eliminadas por valores faltantes:** 19.
- **Fechas no convertibles:** 5,903 antes de las etapas posteriores de limpieza.
- **Correos inválidos marcados:** 7,672.

**Tratamiento de valores faltantes:**

Se eliminaron las filas que presentaban más de tres valores faltantes. En las columnas numéricas se utilizó la mediana y en la columna categórica se utilizó la moda. Los valores faltantes de otras columnas se conservaron.

**Agrupación por especialidad:**

- **Promedio más alto:** Psicología, con 48.73.
- **Promedio más bajo:** Pediatría, con 47.78.

**Archivos generados:**

- `practica5/resultados/citas_medicas-limpio.csv`
- `practica5/resultados/log_limpieza.json`

### Práctica 6 — Análisis exploratorio de datos y visualización con Matplotlib

**Fecha de finalización:** 12/12/2026  
**Semilla:** 21  
**Dataset:** Citas Médicas

**Descripción:**

Se realizó un análisis exploratorio de los datos limpios de la Práctica 5 utilizando NumPy, pandas y Matplotlib. Se calcularon estadísticas descriptivas, se analizaron valores atípicos, se estudiaron correlaciones entre variables numéricas y se exploraron patrones temporales a partir de las fechas válidas.

**Resultados principales:**

- **Registros analizados:** 92,682.
- **Timestamps ausentes:** 5,453.
- **Registros con fecha válida:** 87,229.
- **Correlación de Pearson global:** 0.024.

**Correlación por especialidad:**

- Cardiología: 0.038.
- Dermatología: 0.031.
- Nutrición: 0.020.
- Oftalmología: 0.032.
- Pediatría: 0.016.
- Psicología: 0.016.
- Traumatología: 0.018.

**Hallazgos:**

Los coeficientes de Pearson obtenidos son cercanos a cero, lo que indica una relación lineal muy débil entre las variables analizadas. La correlación global fue de 0.024, por lo que no se observa una asociación lineal importante entre la edad del paciente y el tiempo de espera.

Los registros sin fecha válida se conservaron para el análisis general, pero no se utilizaron para calcular estadísticas temporales.

**Visualizaciones generadas:**

1. `fig1_histograma.png`
2. `fig2_boxplot.png`
3. `fig3_tendencia.png`
4. `fig4_correlacion.png`

**Archivo de resultados:**

- `practica6/resultados/eda_estadisticas.json`





## Proyecto final — Análisis del World Happiness Report (2005–2021)

**Equipo:** 14-LUMINA
**Tema:** Análisis de los indicadores de felicidad y bienestar a nivel mundial.

**Integrantes:**

- Carrillo Pérez Mariana
- Cruz Salgado Oscar
- Domínguez Celis Aketzalli Valeria
- González Aceves Luis Fernando

### Descripción general

Se desarrolló un proyecto de análisis exploratorio y estadístico utilizando el conjunto de datos *World Happiness Report 2005–2021*, obtenido de Kaggle.

El objetivo fue explorar la evolución de los indicadores de felicidad y bienestar en distintos países, analizar sus relaciones y estudiar los cambios observados durante el periodo de 2019 a 2021, con especial atención al contexto de la pandemia.

### Librerias utilizadas

- Python.
- NumPy.
- pandas.
- Matplotlib.
- Seaborn.
- SciPy.

### Estructura del proyecto

- `proyecto/datos/`: contiene el dataset original y los datos procesados.
- `proyecto/src/`: contiene los módulos de carga, limpieza, análisis estadístico, visualización y ejecución principal, además del notebook.
- `proyecto/resultados/estadisticas/`: contiene los archivos CSV y JSON generados durante el análisis.
- `proyecto/resultados/graficas/`: contiene las visualizaciones generadas.

### Metodología

1. **Carga y diagnóstico:** se importó el dataset y se revisaron sus dimensiones, variables, países y periodo.
2. **Limpieza y preparación:** se analizaron los valores faltantes, registros duplicados, nombres de países y valores atípicos. Se documentaron las decisiones de limpieza mediante una bitácora.
3. **Análisis estadístico:** se calcularon estadísticas descriptivas y correlaciones de Pearson y Spearman, además de analizar los cambios por país y año.
4. **Análisis del periodo 2019–2021:** se construyó un panel con los países que contaban con información en los tres años.
5. **Visualización:** se generaron gráficas utilizando Matplotlib y Seaborn para facilitar la interpretación de los resultados.

### Resultados principales

- **Registros analizados:** 2,089.
- **Variables:** 12 columnas.
- **Países:** 166.
- **Periodo:** 2005–2021.
- **Países incluidos en el panel 2019–2021:** 108.
- **Gráficas generadas:** 10.

**Evolución del promedio de felicidad en el panel:**

| Año  | Promedio |
| ---- | -------: |
| 2019 |   5.7642 |
| 2020 |   5.7235 |
| 2021 |   5.6945 |

Entre 2019 y 2020, el cambio medio fue de -0.0407 puntos. De los 108 países analizados, 60 presentaron una disminución y 48 un aumento en su puntuación de felicidad.

**Tratamiento de valores atípicos:**

Se identificaron 20 valores atípicos en la variable de esperanza de vida mediante el método del rango intercuartílico (IQR). Se conservaron para evitar eliminar observaciones que podrían representar situaciones reales de determinados países.

**Consideraciones del análisis:**

Los valores faltantes se documentaron y no se realizaron imputaciones. Asimismo, las correlaciones y los cambios observados representan asociaciones estadísticas y no demuestran relaciones de causalidad.

### Archivos y ejecución

El proyecto cuenta con módulos independientes para la carga de datos, limpieza, análisis y visualización.

Para ejecutar el pipeline completo desde la raíz del repositorio LUMINA:

```bash
python -m proyecto.src.main
```

La ejecución genera los datos procesados, los resultados estadísticos y las 10 visualizaciones correspondientes en sus respectivas carpetas.


