def parse_input(input_text: str) -> list[str]:
    return [line.strip() for line in input_text.split("\n") if line.strip()]


def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        assigned = [""] * p
        ok = True
        for i, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = i % p
            if assigned[slot] == "":
                assigned[slot] = ch
            elif assigned[slot] != ch:
                ok = False
                break
        if ok:
            return p
    return max(n, 1)  # failsafe. it shouldn't get here


def part1(input_data: list[str]) -> int:
    return sum(min_instructions(line) for line in input_data)


def part2(input_data: list[str]) -> int:
    return min_instructions("".join(input_data))
