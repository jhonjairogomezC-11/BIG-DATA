# Análisis de Ventas en Batch con Apache Spark

**Curso:** Big Data — Código 202016911  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)  
**Actividad:** Tarea 3 — Procesamiento de Datos con Apache Spark  

---

## Descripción del problema

El objetivo de este proyecto es analizar el comportamiento de ventas de una empresa de comercio electrónico, con el fin de responder las siguientes preguntas:

- ¿Qué categorías de productos generan mayores ingresos?
- ¿Cómo varía el promedio de ventas según la región geográfica?
- ¿Cuáles son las sub-categorías con mayor volumen de transacciones?

Este análisis permite apoyar decisiones estratégicas como optimización de inventario, segmentación de mercado y planificación comercial por región.

---

## Dataset

- **Nombre:** Superstore Sales Dataset
- **Fuente:** [Kaggle — Sample Superstore](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Formato:** CSV
- **Registros:** ~9.000 filas
- **Columnas:** 18 variables (Order ID, Customer Name, Region, Category, Sub-Category, Sales, entre otras)

---

## Tecnologías utilizadas

- Apache Spark 4.1.1
- Python 3 / PySpark
- Ubuntu 22.04 (VirtualBox)
- Java 17

---

## Estructura del proyecto

```
├── app_spark.py        # Script principal de procesamiento en batch
├── train_clean.csv     # Dataset limpio (generado desde el original)
└── README.md           # Este archivo
```

---

## Requisitos previos

1. Tener instalado **Apache Spark** y configurado en el PATH:

```bash
export SPARK_HOME=~/spark
export PATH=$PATH:$SPARK_HOME/bin
```

2. Tener disponible el archivo `train.csv` original. Si fue generado en Windows, limpiar caracteres especiales con:

```bash
sed 's/\r//g; s/;*$//g' train.csv > train_clean.csv
```

3. Colocar `train_clean.csv` en la ruta `/home/vboxuser/train_clean.csv` o modificar la variable `ruta` en el script según corresponda.

---

## Instrucciones de ejecución

### Paso 1 — Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd <NOMBRE_DEL_REPOSITORIO>
```

### Paso 2 — Verificar que Spark esté disponible

```bash
spark-submit --version
```

### Paso 3 — Ejecutar el script

```bash
spark-submit app_spark.py
```

---

## Descripción del pipeline

El script `app_spark.py` implementa las siguientes etapas:

### 1. Carga de datos
Lee el archivo CSV con `spark.read.csv()` usando inferencia automática del esquema.

### 2. Limpieza de datos
Elimina filas con valores nulos mediante `dropna()`. Se reporta el total de registros válidos.

### 3. Transformación
Convierte la columna `Sales` al tipo `double` para garantizar precisión en los cálculos numéricos.

### 4. Análisis Exploratorio de Datos (EDA)
- **Estadísticas generales:** count, mean, stddev, min y max de la columna Sales
- **Ventas por categoría:** total de ventas agrupado por Category
- **Ventas promedio por región:** promedio de Sales agrupado por Region
- **Transacciones por sub-categoría:** conteo de registros por Sub-Category

### 5. Guardado de resultados
Los datos procesados se exportan en formato CSV en la carpeta `resultado_spark/`.

---

## Resultados obtenidos

### Estadísticas de ventas
| Métrica | Valor |
|---|---|
| Registros limpios | 7.343 |
| Promedio de ventas | $247.35 |
| Venta mínima | $0.44 |
| Venta máxima | $22.638.48 |

### Ventas totales por categoría
| Categoría | Total Ventas |
|---|---|
| Technology | $779.329,88 |
| Office Supplies | $569.002,64 |
| Furniture | $467.961,03 |

### Ventas promedio por región
| Región | Promedio |
|---|---|
| South | $259.50 |
| East | $252.76 |
| West | $244.90 |
| Central | $235.73 |

### Transacciones por sub-categoría (top 5)
| Sub-Categoría | Transacciones |
|---|---|
| Binders | 1.128 |
| Paper | 1.058 |
| Phones | 826 |
| Art | 611 |
| Accessories | 700 |

---

## Conclusiones

- **Technology** es la categoría con mayor volumen de ingresos, superando los $779.000 en ventas totales.
- La región **South** presenta el mayor ticket promedio por transacción ($259.50).
- **Binders y Paper** son los productos más transaccionados, lo que indica alta rotación en suministros de oficina.
- El dataset presenta registros con valores nulos que fueron eliminados, resultando en 7.343 registros válidos para el análisis.
- Apache Spark demostró ser eficiente para el procesamiento de este volumen de datos, completando el pipeline en menos de 9 segundos.
