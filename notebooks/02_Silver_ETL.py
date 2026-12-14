spark.sql("""
USE CATALOG labuser19110397_1797162583
""")

spark.sql("""
USE SCHEMA default
""")

customers_df = spark.table("bronze_customers")

products_df = spark.table("bronze_products")

orders_df = spark.table("bronze_orders")

customers_silver_df = (customers_df.dropDuplicates().dropna())

products_silver_df = (products_df.dropDuplicates().dropna())

orders_silver_df = (orders_df.dropDuplicates().dropna())


customers_silver_df.write.format("delta").mode("overwrite").saveAsTable("silver_customers")

products_silver_df.write.format("delta").mode("overwrite").saveAsTable("silver_products")

orders_silver_df.write.format("delta").mode("overwrite").saveAsTable("silver_orders")
