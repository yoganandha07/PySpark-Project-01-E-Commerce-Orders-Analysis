from pyspark.sql import DataFrame, functions as F 

def get_total_revenue(df: DataFrame):
  total_revenue  = (
      df
      .filter(F.col("Returned") != "yes")
      .agg(
        F.round(F.sum("TotalAmount"), 2).alias("TotalRevenue"),
        F.round(F.sum("FinalAmount"), 2).alias("FinalRevenue")
      )
  )
  return total_revenue

def get_revenue_over_category(df: DataFrame):
  res = (
      df
      .filter(F.col("Returned") != "yes")
      .groupBy("ProductCategory")
      .agg(
        F.round(F.sum("TotalAmount"), 2).alias("TotalRevenue"),
        F.round(F.sum("FinalAmount"), 2).alias("FinalRevenue")
      )
      .orderBy(F.desc("TotalRevenue"))
  )
  return res

def get_top_customers_over_spend(df: DataFrame):
  res = (
    df.filter(F.col("Returned") != "yes")
    .groupBy("Name", "City")
    .agg(
      F.count("*").alias("OrderCount"),
      F.round(F.sum("TotalAmount"), 2).alias("TotalRevenue"),
      F.round(F.sum("FinalAmount"), 2).alias("FinalRevenue")
    )
    .orderBy(F.desc("FinalRevenue"))
  )
  return res

def get_monthly_revenue(df: DataFrame):
  res = (
    df.filter(F.col("Returned") != "yes")
    .groupBy(F.date_format(F.col("OrderDate"), "yyyy-MM").alias("YearMonth"))
    .agg(
      F.count("*").alias("TotalOrders"),
      F.round(F.sum("TotalAmount"), 2).alias("TotalRevenue"),
      F.round(F.sum("FinalAmount"), 2).alias("FinalRevenue")
    )
    .orderBy(F.desc("FinalRevenue"))
  )
  return res

def get_order_quantity_by_category(df: DataFrame):
  res = (
    df.filter(F.col("Returned") != "yes")
    .groupBy("ProductCategory")
    .agg(
      F.count("*").alias("NoOfPackages"),
      F.round(F.sum("Quantity"), 2).alias("TotalQuantity"),
      F.round(F.sum("TotalAmount"), 2).alias("TotalRevenue"),
      F.round(F.sum("FinalAmount"), 2).alias("FinalRevenue")
    )
    .orderBy(F.desc("FinalRevenue"))
  )
  return res
