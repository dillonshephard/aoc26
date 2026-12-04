from collections import Counter
from math import prod


def parse_input(input_text: str) -> list[int]:
    return [int(line.strip()) for line in input_text.split("\n") if line.strip()]


def part1(input_data: list[int]) -> int:
    counts = Counter(input_data)
    top = [id for id, n in counts.most_common(3)]
    return prod(top)


def part2(input_data: list[int]) -> int:
    counts = Counter(input_data)
    bottom = [id for id, n in counts.most_common()[:-4:-1]]
    return prod(bottom)
