def parse_input(input_text: str) -> tuple[list[str], set[tuple[int, int]]]:
    lines = [line.strip() for line in input_text.split("\n") if line.strip()]
    return lines, {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"}


def part1(input_data: tuple[list[str], set[tuple[int, int]]]) -> int:
    lines, trees = input_data

    rows, cols = len(lines), len(lines[0])
    count = 0
    for r, c in trees:
        for d in range(1, min(rows - r, cols - c)):
            if (r, c + d) in trees and (r + d, c) in trees and (r + d, c + d) in trees:
                count += 1
    return count


def part2(input_data: tuple[list[str], set[tuple[int, int]]]) -> int:
    lines, trees = input_data

    tree_list = list(trees)
    count = 0
    for r1, c1 in tree_list:
        for r2, c2 in tree_list:
            if (r1, c1) == (r2, c2):
                continue
            dr, dc = r2 - r1, c2 - c1
            if (r2 - dc, c2 + dr) in trees and (r1 - dc, c1 + dr) in trees:
                count += 1
    return count // 4
