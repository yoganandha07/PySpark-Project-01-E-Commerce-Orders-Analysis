from pyspark.sql import  SparkSession, DataFrame, functions as F

def extract_data(spark : SparkSession,file_name):
  df = spark.read.csv(file_name, header=True, inferSchema=True)
  return df

def explore_data(df: DataFrame):
  df.show(5, truncate=True)
  df.printSchema()
  print(f"Total Number of Rows:  {df.count()}")
  print(f"Total Columns:  {len(df.columns)}")
  null_counts_row = df.select([
      F.count(F.when(F.col(c).isNull(), c)).alias(c) 
      for c in df.columns
  ]).collect()[0]
  total_nulls = sum(null_counts_row)
  print(f"Total Null Values: {total_nulls}")