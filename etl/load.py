import logging

from pyspark.sql import DataFrame


def process(output_df: DataFrame, output_dir):
    logging.info("Load process started - output_dir: {output_dir}".format(output_dir=output_dir))

    output_df.write.mode("overwrite").csv(output_dir)

    logging.info("Load process completed - output_dir: {output_dir}".format(output_dir=output_dir))
