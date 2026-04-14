from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg

# ==============================
# CREAR SESIÓN DE SPARK
# ==============================
spark = SparkSession.builder \
    .appName("Analisis_Ventas_Batch") \
    .getOrCreate()

# ==============================
# 1. CARGA DE DATOS
# ==============================
ruta = "/home/vboxuser/train_clean.csv"

df = spark.read.csv(ruta, header=True, inferSchema=True)

print("=== COLUMNAS ===")
print(df.columns)

print("=== DATOS ORIGINALES ===")
df.show(5)

# ==============================
# 2. LIMPIEZA DE DATOS
# ==============================
df_clean = df.dropna()

print("=== DATOS LIMPIOS ===")
df_clean.show(5)

print("=== TOTAL REGISTROS LIMPIOS ===")
print("Registros:", df_clean.count())

# ==============================
# 3. TRANSFORMACIÓN
# ==============================
df_clean = df_clean.withColumn("Sales", col("Sales").cast("double"))

# ==============================
# 4. ANÁLISIS EXPLORATORIO (EDA)
# ==============================
print("=== ESTADISTICAS GENERALES ===")
df_clean.describe("Sales").show()

print("=== VENTAS POR CATEGORIA ===")
df_clean.groupBy("Category").agg(sum("Sales").alias("Total_Sales")).show()

print("=== VENTAS PROMEDIO POR REGION ===")
df_clean.groupBy("Region").agg(avg("Sales").alias("Avg_Sales")).show()

print("=== PRODUCTOS POR SUB-CATEGORIA ===")
df_clean.groupBy("Sub-Category").count().show()

# ==============================
# 5. GUARDAR RESULTADOS
# ==============================
df_clean.write.mode("overwrite").csv("/home/vboxuser/resultado_spark", header=True)

print("=== PROCESO FINALIZADO ===")

spark.stop()
