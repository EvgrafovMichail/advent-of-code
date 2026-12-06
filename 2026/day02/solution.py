from collections.abc import Iterator
from itertools import cycle
from pathlib import Path

pattern = "roygbv"


def read_commands(path_to_input: Path) -> str:
    command_raw = path_to_input.read_text()
    return command_raw.strip()


def rearange_commands(pattern: str, commands: str) -> str:
    item_to_priority = get_priority(pattern, start="r")
    commands_sorted = sorted(
        commands,
        key=lambda x: item_to_priority[x],
        reverse=True,
    )
    return "".join(commands_sorted)


def get_priority(pattern: str, start: str) -> dict[str, int]:
    pattern_inverted = pattern[::-1]
    start_index = pattern_inverted.find(start)

    if start_index == -1:
        raise ValueError(f"pattern doesn't contain {start!r}")

    item_to_priority = dict[str, int]()

    for i in range(len(pattern_inverted)):
        index = (start_index + i) % len(pattern_inverted)
        item_to_priority[pattern_inverted[index]] = len(pattern_inverted) - i

    return item_to_priority


def get_shift(
    pattern: Iterator[str],
    commands: str,
) -> int:
    ptr_command = 0
    shift = 0

    while ptr_command < len(commands) and (pattern_item := next(pattern, "")):
        if commands[ptr_command] != pattern_item:
            break

        shift += 1
    
    while ptr_command < len(commands) and (pattern_item := next(pattern, "")):
        if commands[ptr_command] == pattern_item:
            ptr_command += 1

        shift += 1

    return shift


if __name__ == "__main__":
    commands = read_commands(Path("./input.txt"))
    result1 = get_shift(cycle(pattern), commands)
    print(f"part1 result: {result1}")

    commands_rearagne = rearange_commands(pattern, commands)
    result2 = get_shift(cycle(pattern), commands_rearagne)
    print(f"part2 result: {result2}")
