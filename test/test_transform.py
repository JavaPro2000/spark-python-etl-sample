import os
import unittest
import warnings
from typing import Iterable, Any

from etl.transform import process

os.environ["PYARROW_IGNORE_TIMEZONE"] = "1"
os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

from pyspark.sql import SparkSession
from pyspark.testing import assertDataFrameEqual


class PySparkTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        warnings.filterwarnings("ignore", category=ResourceWarning)
        warnings.filterwarnings("ignore", category=DeprecationWarning)
        cls.spark = SparkSession.builder.appName("TestEtl").getOrCreate()

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()


class TestTransformer(PySparkTestCase):
    def test_remove_extra_spaces(self):
        sample_data: Iterable[Any] = [{"name": "John    D.", "age": 30},
                                      {"name": "Alice   G.", "age": 25},
                                      {"name": "Bob  T.", "age": 35},
                                      {"name": "Eve   A.", "age": 28}]

        original_df = self.spark.createDataFrame(sample_data)

        transformed_df = process(original_df, "name")

        expected_data: Iterable[Any] = [{"name": "John D.", "age": 30},
                                        {"name": "Alice G.", "age": 25},
                                        {"name": "Bob T.", "age": 35},
                                        {"name": "Eve A.", "age": 28}]

        expected_df = self.spark.createDataFrame(expected_data)

        assertDataFrameEqual(transformed_df, expected_df)

    def test_no_extra_spaces(self):
        sample_data: Iterable[Any] = [{"name": "John D.", "age": 30},
                                      {"name": "Alice G.", "age": 25},
                                      {"name": "Bob T.", "age": 35},
                                      {"name": "Eve A.", "age": 28}]

        original_df = self.spark.createDataFrame(sample_data)

        transformed_df = process(original_df, "name")

        expected_data: Iterable[Any] = [{"name": "John D.", "age": 30},
                                        {"name": "Alice G.", "age": 25},
                                        {"name": "Bob T.", "age": 35},
                                        {"name": "Eve A.", "age": 28}]

        expected_df = self.spark.createDataFrame(expected_data)

        assertDataFrameEqual(transformed_df, expected_df)


if __name__ == '__main__':
    unittest.main()
