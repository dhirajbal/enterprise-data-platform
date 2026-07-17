from ingestion_framework.clients.snowflake_client import SnowflakeClient

client = SnowflakeClient()

rows = client.fetch_all("SELECT CURRENT_VERSION()")

print(rows)

client.close()
