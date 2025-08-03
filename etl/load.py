import logging

from pyspark.sql import DataFrame


def process(output_df:DataFrame, args):
    logging.info("Load process started")

    output_df.write.mode("overwrite").csv(args.output_dir)

    logging.info("Load process started")
