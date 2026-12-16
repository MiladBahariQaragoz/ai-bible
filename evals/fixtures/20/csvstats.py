#!/usr/bin/env python3
"""csvstats — tiny CLI: quick summary stats for a numeric column of a CSV."""
import argparse
import csv
import sys


def column_stats(path, column):
    values = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                values.append(float(row[column]))
            except (KeyError, ValueError):
                continue
    if not values:
        sys.exit(f"no numeric values found in column {column!r}")
    values.sort()
    n = len(values)
    mean = sum(values) / n
    return {
        "column": column, "count": n, "min": values[0], "max": values[-1],
        "mean": round(mean, 4), "median": values[n // 2] if n % 2 else (values[n // 2 - 1] + values[n // 2]) / 2,
    }


def main():
    p = argparse.ArgumentParser(description="Summary stats for a numeric CSV column.")
    p.add_argument("csv_file", help="path to the CSV file")
    p.add_argument("column", help="name of the numeric column")
    args = p.parse_args()
    stats = column_stats(args.csv_file, args.column)
    for k, v in stats.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
