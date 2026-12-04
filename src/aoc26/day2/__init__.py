from collections import Counter


def parse_input(input_text: str) -> str:
    return input_text.strip()


def distance(pos: int, color: str) -> int:
    return ("roygbv".index(color) - pos) % 6 or 6


def part1(input_data: str) -> int:
    pos = total = 0
    for color in input_data:
        d = distance(pos, color)
        total += d
        pos = (pos + d) % 6
    return total


def part2(input_data: str) -> int:
    remaining = Counter(input_data)
    pos = total = 0
    for _ in range(len(input_data)):
        # Pick the leftover instruction that moves the robot the furthest.
        best = max((c for c in remaining if remaining[c]), key=lambda c: distance(pos, c))
        d = distance(pos, best)
        total += d
        pos = (pos + d) % 6
        remaining[best] -= 1
    return total
