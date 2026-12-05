from databricks.connect.session import DatabricksSession as SparkSession

class SparkClass:
    # Serverless compute: no cluster_id needed. Auth comes from the active
    # Databricks profile / env vars (DATABRICKS_HOST, DATABRICKS_CLIENT_ID, ...).
    spark = SparkSession.builder.serverless(True).getOrCreate()
