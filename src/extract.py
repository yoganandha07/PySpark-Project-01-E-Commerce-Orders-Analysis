from pyspark.sql import  SparkSession

def extract_data(spark : SparkSession,file_name):
  df = spark.read.csv(file_name, header=True, inferSchema=True)
  return df