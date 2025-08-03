import logging


def process(spark, args):
    logging.info("Extract process started")

    input_df = spark.read.options(header=True).csv(args.input_dir)

    logging.info("Extract process completed")

    return input_df
