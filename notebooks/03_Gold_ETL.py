spark.sql("""
USE CATALOG labuser19110397_1797162583
""")

spark.sql("""
USE SCHEMA default
""")

# Read Silver Tables
customers_df = spark.table("silver_customers")

products_df = spark.table("silver_products")

orders_df = spark.table("silver_orders")

# Join Orders + Customers + Products
sales_df = (orders_df.join(customers_df,"customer_id").join(products_df,"product_id"))

sales_df.show()

from pyspark.sql.types import IntegerType
sales_df = sales_df.withColumn("revenue", sales_df.quantity.cast(IntegerType())*sales_df.price.cast(IntegerType()))

# Revenue Calculation
from pyspark.sql import functions as F
product_revenue_df = (
    sales_df
    .groupBy("product_name")
    .agg(
        F.sum("revenue").alias("total_revenue")
    )
)

product_revenue_df.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "gold_product_revenue"
    )
