import re

MAX_VALUE = 9999  # the screen shows at most four digits


def parse_input(input_text: str) -> list[str]:
    return re.findall(r"\[([^\]]+)\]", input_text)


def press(value: int, button: str) -> int:
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        digits = str(value)[:-1]
        return int(digits) if digits else 0
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    # append or replace a lone 0
    return int(button) if value == 0 else int(str(value) + button)


def part1(input_data: list[str]) -> int:
    seen = {0}
    new = {0}
    for _ in range(3):
        new = {press(v, b) for v in new for b in input_data}
        seen |= new
    return sum(seen)


def part2(input_data: list[str]) -> int:
    seen = {0}
    stack = [0]
    while stack:
        value = stack.pop()
        for b in input_data:
            new = press(value, b)
            if new <= MAX_VALUE and new not in seen:
                seen.add(new)
                stack.append(new)
    return sum(seen)
