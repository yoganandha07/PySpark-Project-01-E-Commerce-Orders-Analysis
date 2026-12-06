from pyspark.sql import (SparkSession, functions as F)

from src import (extract_data, 
                 explore_data, clean_data, 
                 get_total_revenue, 
                 get_revenue_over_category,
                 get_top_customers_over_spend,
                 get_monthly_revenue,
                 get_order_quantity_by_category
)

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
  
  #clean data
  cleaned_df = clean_data(df)
  #Explore Cleaned Data
  explore_data(cleaned_df)
  
  #Get Total Revenue
  total_revenue = get_total_revenue(cleaned_df)
  rev_over_category = get_revenue_over_category(cleaned_df)
  top_customers_rev = get_top_customers_over_spend(cleaned_df)
  monthly_revenue = get_monthly_revenue(cleaned_df)
  order_quatity_by_category = get_order_quantity_by_category(cleaned_df)
  
  revs = [total_revenue, rev_over_category, top_customers_rev, monthly_revenue, order_quatity_by_category]
  for i in revs:
    i.show()
  
  
  #Stop Session
  val = input("Press any key to stop session")
  if val:
    spark.stop()
  
if __name__ == "__main__":
  main()