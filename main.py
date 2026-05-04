from metrics_handler.reports import IMPLEMENTED_REPORTS
from metrics_handler.cli import init_parser, parse_args
from metrics_handler.utils import load_csv, parse_data, print_table

import logging

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    parser = init_parser()
    args = parse_args(parser)

    csv_data = load_csv(args.input_files)
    report = IMPLEMENTED_REPORTS[args.report_type]

    parsed_data = parse_data(csv_data, report)
    print_table(parsed_data)
