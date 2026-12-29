# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS mlb_lockout_portfolio
# MAGIC COMMENT 'Financial impact of the 2026 MLB lockout';

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS mlb_lockout_portfolio.bronze COMMENT 'Raw data as received';
# MAGIC CREATE SCHEMA IF NOT EXISTS mlb_lockout_portfolio.silver COMMENT 'Cleaned and labeled data';
# MAGIC CREATE SCHEMA IF NOT EXISTS mlb_lockout_portfolio.gold COMMENT 'Final tables for analysis';

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS mlb_lockout_portfolio.bronze.landing
# MAGIC COMMENT 'Source files before loading';

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW SCHEMAS IN mlb_lockout_portfolio;

# COMMAND ----------


