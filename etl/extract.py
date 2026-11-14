import logging


def process(spark, input_dir):
    logging.info("Extract process started - input_dir: {input_dir}".format(input_dir=input_dir))

    input_df = spark.read.options(header=True).csv(input_dir)

    logging.info("Extract process completed - input_dir: {input_dir}".format(input_dir=input_dir))

    return input_df
