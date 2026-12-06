import importlib
import pkgutil

import pytest

import aoc26


def get_day_modules():
    days = []
    for mi in list(pkgutil.walk_packages(aoc26.__path__)):
        if mi.ispkg:
            days.append(importlib.import_module(f"aoc26.{mi.name}"))
    return tuple(days)


_DAYS = get_day_modules()


def do_day(input_text, day):
    input_data = None

    try:
        input_data = _DAYS[day - 1].parse_input(input_text)
    except Exception:
        pass

    assert input_data is not None

    (part1_result, part2_result) = (None, None)

    try:
        part1_result = _DAYS[day - 1].part1(input_data)
    except Exception:
        pass

    try:
        part2_result = _DAYS[day - 1].part2(input_data)
    except Exception:
        pass

    assert part1_result is not None
    assert part2_result is not None

    return (part1_result, part2_result)


@pytest.mark.parametrize(
    ("input_text", "expected_result"),
    [
        ("57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76", (186276, 193050)),
    ],
)
def test_day_1(input_text, expected_result):
    assert do_day(input_text, 1) == expected_result


@pytest.mark.parametrize(
    ("input_text", "expected_result"),
    [
        ("roygbv", (11, 31)),
        ("vbgyor", (30, 31)),
        ("vvvvvv", (35, 35)),
    ],
)
def test_day_2(input_text, expected_result):
    assert do_day(input_text, 2) == expected_result


@pytest.mark.parametrize(
    ("input_text", "expected_result"),
    [
        ("#...#\n.....\n.....\n.....\n#...#", (1, 1)),
        ("#..#\n.##.\n.##.\n#..#", (2, 2)),
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", (0, 6)),
    ],
)
def test_day_3(input_text, expected_result):
    assert do_day(input_text, 3) == expected_result


@pytest.mark.parametrize(
    ("input_text", "expected_result"),
    [
        ("rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r", (31, 16)),
    ],
)
def test_day_4(input_text, expected_result):
    assert do_day(input_text, 4) == expected_result


@pytest.mark.parametrize(
    ("input_text", "expected_result"),
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", (4268, 35332647)),
    ],
)
def test_day_5(input_text, expected_result):
    assert do_day(input_text, 5) == expected_result
