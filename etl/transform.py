import logging

from pyspark.sql.functions import col, regexp_replace


def process(input_df, column_name):
    logging.info("Transform process started - column_name = %s", column_name)

    output_df = input_df.withColumn(column_name, regexp_replace(col(column_name), "\\s+", " "))

    logging.info("Transform process completed - column_name = %s", column_name)

    return output_df
