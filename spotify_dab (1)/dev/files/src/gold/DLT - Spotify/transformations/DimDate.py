import dlt
from pyspark.sql.functions import *

@dlt.table
def dimdate_stg():
    df = spark.readStream.table("spotify_cata.silver.DimDate")
    return df

dlt.create_streaming_table(name="dimdate")
dlt.create_auto_cdc_flow(
 target="dimdate",
 source="dimdate_stg",
 keys=["date_key"],
 sequence_by=col("date"),
 stored_as_scd_type = 2
)