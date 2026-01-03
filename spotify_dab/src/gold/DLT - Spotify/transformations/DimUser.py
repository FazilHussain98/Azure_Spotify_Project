import dlt
from pyspark.sql.functions import *

expectations = {
    "rule1" : "user_id IS NOT NULL"
}

@dlt.table
@dlt.expect_all_or_drop(expectations)
def dimuser_stg():
    df = spark.readStream.table("spotify_cata.silver.DimUser")
    return df

dlt.create_streaming_table(name="dimuser",expect_all_or_drop=expectations)
dlt.create_auto_cdc_flow(
 target="dimuser",
 source="dimuser_stg",
 keys=["user_id"],
 sequence_by=col("updated_at"),
 stored_as_scd_type = 2
)