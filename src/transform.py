from pyspark.sql import DataFrame, functions as F

def clean_data(df: DataFrame):
  df = df.dropna(how="all")
  df = df.withColumn("OrderDate", F.to_date("OrderDate", "M/d/yyyy"))
  df = df.withColumn("Returned", F.lower("Returned"))
  df = df.withColumn("Name", F.concat_ws(" ", F.col("FirstName"), F.col("LastName")))
  return df


