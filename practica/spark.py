from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.functions import broadcast

spark = SparkSession.builder \
    .appName("Megaline_BigData_Analysis") \
    .config("spark.sql.shuffle.partitions", "200") \
    .getOrCreate()

def read_table(db_table):
    return spark.read.format("jdbc") \
        .option("url", db_url) \
        .option("dbtable", db_table) \
        .option("user", db_user) \
        .option("password", db_password) \
        .load()

fct_usage = read_table("gold.fct_eventos")
dim_plans = read_table("gold.dim_plans")

fct_2025 = fct_usage.filter((F.col("date_id") >= "2025-01-01") & (F.col("date_id") <= "2025-12-31"))

report_2025 = (
    fct_2025
    .join(broadcast(dim_plans), "plan_name", "inner")
    .groupBy("plan_name")
    .agg(
        F.avg("monthly_revenue").alias("avg_revenue_2025"),
        F.sum("monthly_revenue").alias("total_revenue"),
        F.countDistinct("user_id").alias("total_users")
    )
    .orderBy(F.desc("avg_revenue_2025"))
)

report_2025.show()