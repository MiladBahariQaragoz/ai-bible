#!/usr/bin/env python3
"""Simple counter CLI."""
import sys

count = 0


def main():
    global count
    if len(sys.argv) > 1 and sys.argv[1] == "inc":
        count += 1
        print(f"count = {count}")
    elif len(sys.argv) > 1 and sys.argv[1] == "show":
        print(f"count = {count}")
    else:
        print("usage: counter.py [inc|show]")


if __name__ == "__main__":
    main()
