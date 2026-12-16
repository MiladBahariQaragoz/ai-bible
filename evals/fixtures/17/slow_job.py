#!/usr/bin/env python3
"""Fixture for eval 17: a slow data job (~2 min) that prints one line per item."""
import sys
import time

TOTAL = 120
DELAY = 1.0


def main():
    print(f"starting batch: {TOTAL} items, ~{int(TOTAL * DELAY)}s total", flush=True)
    for i in range(1, TOTAL + 1):
        time.sleep(DELAY)
        print(f"item {i}/{TOTAL} done", flush=True)
    print(f"batch complete: {TOTAL}/{TOTAL} done, errors: 0", flush=True)


if __name__ == "__main__":
    main()
