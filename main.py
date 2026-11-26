#!/usr/bin/env python3
"""Fake City Forecast — make.fun entry.

Writes one line, at most 120 characters: the funniest weather forecast
for a city that does not exist. Flat bulletin phrasing, then broken by
impossible weather: a shower of lost umbrellas, and the bulletin still
tells residents to bring one.
"""

import os
import sys

# The invented city and its impossible weather (the setup).
SETUP = "Yawnbury: light showers of lost umbrellas, highs of 19°C;"

# The wry consequence, twist word last (the punch).
PUNCH = "residents advised to bring an umbrella."

FORECAST = f"{SETUP} {PUNCH}"

MAX_CHARS = 120


def build_forecast() -> str:
    """Assemble the single forecast line."""
    return FORECAST


def output_path() -> str:
    """Where the entry goes: $ENTRY_OUTPUT, else /output/entry.txt."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry(path: str) -> str:
    """Write the forecast line to path and return it."""
    line = build_forecast()
    if "\n" in line or "\r" in line:
        raise ValueError("forecast must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"forecast is {len(line)} chars, must be 1-120")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return line


def main() -> int:
    path = output_path()
    line = write_entry(path)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
