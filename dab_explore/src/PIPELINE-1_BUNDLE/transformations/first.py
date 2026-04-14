import dlt

@dlt.table
def experiment():
    return spark.range(100)