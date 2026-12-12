"""Run the whole pipeline: fetch -> clean -> load."""
from load import DB_PATH, load
from transform import build_table


def main():
    table = build_table()
    count = load(table)
    print(f"Pipeline finished: {count} rows loaded into {DB_PATH}")


if __name__ == "__main__":
    main()