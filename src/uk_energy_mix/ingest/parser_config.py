import argparse
import datetime


def init_parser(DATASET: list, TRAILING_WINDOW: int, snapshot_date: datetime.date):
    """Initialise the dataset/date parser for the ingestion scripts."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--datasets",
        nargs="+",
        default=DATASET,
        help="Optionally select which datasets you would like to fetch. Default is all",
    )
    parser.add_argument(
        "--start",
        type=datetime.date.fromisoformat,
        default=None,
        help=(
            "Select the start date of data you want to fetch. "
            f"Defaults to {TRAILING_WINDOW - 1} days before the end date"
        ),
    )
    parser.add_argument(
        "--end",
        type=datetime.date.fromisoformat,
        default=None,
        help=(
            "End date (inclusive) for the data you want to fetch. "
            f"Default is {snapshot_date - datetime.timedelta(days=1)}"
        ),
    )
    return parser
