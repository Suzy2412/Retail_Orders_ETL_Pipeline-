customers_df = spark.read.option("header","true").csv("/Volumes/labuser19110397_1797162583/default/retail_landing/customers.csv")

products_df = spark.read.option("header","true").csv("/Volumes/labuser19110397_1797162583/default/retail_landing/products.csv")

orders_day1_df = spark.read.option("header","true").csv("/Volumes/labuser19110397_1797162583/default/retail_landing/orders_day1.csv")

customers_df.show()
products_df.show()
orders_day1_df.show()

customers_df.printSchema()
products_df.printSchema()
orders_day1_df.printSchema()

spark.sql("SELECT current_catalog(), current_schema()").show()

print("Customers:", customers_df.count())

print("Products:", products_df.count())

print("Orders:", orders_day1_df.count())

spark.sql("""
USE CATALOG labuser19110397_1797162583
""")

spark.sql("""
USE SCHEMA default
""")

customers_df.write.format("delta").mode("overwrite").saveAsTable("bronze_customers")

products_df.write.format("delta").mode("overwrite").saveAsTable("bronze_products")

orders_day1_df.write.format("delta").mode("overwrite").saveAsTable("bronze_orders")
