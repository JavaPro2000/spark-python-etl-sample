import argparse
import logging
import os
import shutil
from datetime import date

from process import run


def init_args_parser(parser):
    parser.set_defaults(func=run)

    parser.add_argument("--input-dir", required=False, default="data", help="input data dir")
    parser.add_argument("--output-dir", required=False, default="tmp/output", help="output data dir")
    parser.add_argument("--column-name", required=False, default="name", help="the column name")
    parser.add_argument("--file-format", required=False, default="CSV", help="the file format")
    parser.add_argument("--log-dir", required=False, help="log dir")
    parser.add_argument("--log-level", required=False, default="INFO", help="Specify the log level")


def get_args():
    parser = argparse.ArgumentParser()
    init_args_parser(parser)
    args = parser.parse_args()
    return args


def init_logging(log_dir=None, log_level="INFO"):
    numeric_level = getattr(logging, log_level.upper(), None)

    if not isinstance(numeric_level, int):
        raise ValueError('Invalid log level: %s' % log_level)

    if log_dir is None:
        print(f"Logging to stdout")
        logging.basicConfig(
            encoding='utf-8',
            level=numeric_level,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p',
            force=True)
    else:
        today = date.today()
        today_str = today.strftime("%Y-%m-%d")

        log_filename = os.path.join(log_dir, f'etl-process-{today_str}.log')

        print(f"Logging to filename: {log_filename}")

        logging.basicConfig(
            filename=log_filename,
            encoding='utf-8',
            level=numeric_level,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p',
            force=True)


def print_env_vars():
    for k, v in os.environ.items():
        print(f'{k}={v}')


def list_files(dir_path):
    res = []
    for path in os.listdir(dir_path):
        file_path = os.path.join(dir_path, path)
        if os.path.isfile(file_path):
            res.append(file_path)
    return res


def get_file_basename(file_path):
    return os.path.basename(file_path)


def get_file_dir(file_path):
    return os.path.dirname(file_path)


def move_file_to_dir(src_path, dst_dir):
    filename = get_file_basename(src_path)
    dst_path = f"{dst_dir}/{filename}"
    return move_file(src_path, dst_path)


def move_file(src_path, dst_path):
    return shutil.move(src_path, dst_path)


def move_filename(src_dir, dst_dir, filename):
    src_path = f"{src_dir}/{filename}"
    dst_path = f"{dst_dir}/{filename}"
    return move_file(src_path, dst_path)


def count_lines(filename):
    with open(f"{filename}", 'r') as fp:
        lines = sum(1 for line in fp if line.strip())
    return lines
