import logging
from datetime import datetime

from pyspark.sql import SparkSession

import extract
import load
import transform


def run(args):
    logging.info("ETL Process Started")
    start = datetime.now()

    logging.debug(f"Process Args: {args}")

    # Start spark session
    spark = SparkSession.builder.appName("ETL Process").getOrCreate()

    # Extract
    input_df = extract.process(spark, args.input_dir)

    # Transform
    output_df = transform.process(input_df, args.column_name)

    # Load
    load.process(output_df, args.output_dir)

    # Stop spark session
    spark.stop()

    end = datetime.now()
    logging.info(f"ETL Process Finished - Duration(secs): {(end - start).seconds}")
