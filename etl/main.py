import logging
import sys
import traceback

from utils import init_logging, get_args

__version__ = "1.0.0"


def main():
    try:
        args = get_args()

        init_logging(args.log_dir, args.log_level)

        args.func(args)

        logging.shutdown()
    except Exception:
        print("Error condition found while running etl process:")
        print("-" * 80)
        traceback.print_exc(file=sys.stdout)
        print("-" * 80)


if __name__ == "__main__":
    main()
