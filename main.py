from pyspark.sql import (SparkSession, functions as F)

from src import extract_data, explore_data

def main():
  #Create Spark Session
  spark = (
        SparkSession.builder
        .master("local[*]")
        .appName("EcommSparkSession")
        .getOrCreate()
    )

  df = extract_data(spark, "data/Ecommerce_2000.csv")
  
  #See data
  explore_data(df)
  
  #Stop Session
  val = input("Press any key to stop session")
  if val:
    spark.stop()
  
if __name__ == "__main__":
  main()