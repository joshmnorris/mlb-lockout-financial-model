# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 01: Bronze ingest
# MAGIC Copies source files into the landing volume and loads them to bronze unchanged.

# COMMAND ----------

from pathlib import Path
import shutil

file_name = "mlb_attendance_by_season.csv"
repo_file = Path.cwd().parent / "data" / "raw" / file_name
landing_file = f"/Volumes/mlb_lockout_portfolio/bronze/landing/{file_name}"

shutil.copyfile(repo_file, landing_file)
print("Copied to", landing_file)

# COMMAND ----------

from pyspark.sql import functions as F

source_url = "https://www.thescore.com/mlb/news/3612438"

df = (
    spark.read.option("header", True).csv(landing_file)
    .select(
        "*",
        F.col("_metadata.file_name").alias("source_file"),
        F.lit(source_url).alias("source_url"),
        F.current_timestamp().alias("ingested_at"),
    )
)
display(df)

# COMMAND ----------

(
    df.write.mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("mlb_lockout_portfolio.bronze.attendance_by_season")
)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS seasons, MIN(season) AS first_season, MAX(season) AS last_season
# MAGIC FROM mlb_lockout_portfolio.bronze.attendance_by_season;

# COMMAND ----------


