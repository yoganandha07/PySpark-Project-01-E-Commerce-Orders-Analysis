from pyspark.sql import SparkSession

from src import extract_data

def main():
  #Create Spark Session
  spark = (
        SparkSession.builder
        .master("local[*]")
        .appName("EcommSparkSession")
        .getOrCreate()
    )

  df = extract_data(spark, "data/Ecommerce_2000.csv")
  print(df.show())
  
  #Stop Session
  val = input("Press any key to stop session")
  if val:
    spark.stop()
  
if __name__ == "__main__":
  main()