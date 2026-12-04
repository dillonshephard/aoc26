import importlib
import os
import pkgutil
import sys
from pathlib import Path

import aoc26


def main() -> None:
    input_folder = ""
    if len(sys.argv) > 1:
        input_folder = os.path.abspath(sys.argv[1])

    days = []
    for mi in list(pkgutil.walk_packages(aoc26.__path__)):
        if mi.ispkg:
            days.append(importlib.import_module(f"aoc26.{mi.name}"))

    for i, day in enumerate(days):
        day_number = i + 1
        input_path = os.path.join(input_folder, f"day{day_number}.txt")
        input_text = None

        print("-----")
        print(f"day {day_number}: info --")

        try:
            print(f"day {day_number}: reading input file {input_path}")
            input_text = Path(input_path).read_text()
            print(f"day {day_number}: read {input_path} successfully")
        except OSError:
            print(f"day {day_number}: unable to read input file {input_path}")
            print(f"day {day_number}: skipping")
            continue
        assert input_text is not None, "input_text should not be None"

        if not input_text.strip():
            print(f"day {day_number}: input empty")
            print(f"day {day_number}: skipping")
            continue

        input_data = None
        part1_result = None
        part2_result = None

        try:
            input_data = day.parse_input(input_text)
        except Exception:
            print(f"day {day_number}: invalid input")
            print(f"day {day_number}: skipping")
            continue

        try:
            part1_result = day.part1(input_data)
        except Exception:
            print(f"day {day_number}: failed part 1 (bad input)")
            print(f"day {day_number}: skipping")
            continue

        try:
            part2_result = day.part2(input_data)
        except Exception:
            print(f"day {day_number}: failed part 2 (bad input)")
            print(f"day {day_number}: skipping")
            continue

        assert input_data is not None, "input_data should not be None"
        assert part1_result is not None, "part1_result should not be None"
        assert part2_result is not None, "part2_result should not be None"

        print(f"day {day_number}: results --")
        print(f"day {day_number}: part 1 result - {part1_result}")
        print(f"day {day_number}: part 2 result - {part2_result}")
