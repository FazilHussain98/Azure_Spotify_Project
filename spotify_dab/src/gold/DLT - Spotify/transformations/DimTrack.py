import dlt
from pyspark.sql.functions import *

@dlt.table
def dimtrack_stg():
    df = spark.readStream.table("spotify_cata.silver.DimTrack")
    return df

dlt.create_streaming_table(name="dimtrack")
dlt.create_auto_cdc_flow(
 target="dimtrack",
 source="dimtrack_stg",
 keys=["track_id"],
 sequence_by=col("updated_at"),
 stored_as_scd_type = 2
)