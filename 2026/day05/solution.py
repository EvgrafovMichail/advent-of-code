from collections.abc import Callable
from pathlib import Path


def read_commands(path_to_file: Path) -> list[str]:
    commands_str = path_to_file.read_text()
    return [
        command.strip("[]")
        for command in commands_str.strip().split()
    ]


def build_command_to_operation(commands: list[str]) -> dict[str, Callable[[int], int]]:
    command_to_operation = dict[str, Callable[[int], int]]()

    for command in commands:
        if command.isdigit():
            command_to_operation[command] = get_concatinator(int(command))

        elif command.startswith("*"):
            multiplier = int(command.removeprefix("*"))
            command_to_operation[command] = get_multiplier(multiplier)

        elif command.startswith("/"):
            divider = int(command.removeprefix("/"))
            command_to_operation[command] = get_divider(divider)

        elif "->" in command:
            command_to_operation[command] = get_swapper(*command.split("->"))

        elif command == "oct":
            command_to_operation[command] = octanaze

        elif command == "bksp":
            command_to_operation[command] = remove_last_digit

    return command_to_operation


def get_concatinator(suffix: int) -> Callable[[int], int]:
    def concatinate(num: int) -> int:
        return num * 10 + suffix

    return concatinate


def get_multiplier(multiplier: int) -> Callable[[int], int]:
    def multiply(num: int) -> int:
        return num * multiplier

    return multiply


def get_divider(divider: int) -> Callable[[int], int]:
    def divide(num: int) -> int:
        return num // divider

    return divide


def get_swapper(num_from: str, num_to: str) -> Callable[[int], int]:
    def swap(num: int) -> int:
        num_str = str(num)
        num_str_swapped = num_str.replace(num_from, num_to)
        return int(num_str_swapped)

    return swap


def octanaze(num: int) -> int:
    num_oct_str = oct(num)
    return int(num_oct_str.removeprefix("0o"))


def remove_last_digit(num: int) -> int:
    return num // 10


def apply_commands(
    commands: list[str],
    command_to_operation: dict[str, Callable[[int], int]],
) -> int:
    value = 0

    for command in commands:
        value = command_to_operation[command](value)

    return value


def get_part1_result(commands: list[str]) -> int:
    commands_to_operations = build_command_to_operation(commands)
    numbers = set[int]()

    for command_i in commands:
        for command_j in commands:
            for command_k in commands:
                commands_subset = [command_i, command_j, command_k]
                number = apply_commands(commands_subset, commands_to_operations)
                numbers.add(number)

    return sum(numbers)


def get_part2_result(commands: list[str]) -> int:
    commands_to_operations = build_command_to_operation(commands)
    numbers = set[int]()
    queue = [0]

    while queue:
        number = queue.pop(0)
        numbers.add(number)

        for operation in commands_to_operations.values():
            result = operation(number)

            if result not in numbers and result <= 9999:
                queue.append(result)

    return sum(numbers)


if __name__ == "__main__":
    commands = read_commands(Path("./input.txt"))
    result1 = get_part1_result(commands)
    print(f"part1 result: {result1}")

    result2 = get_part2_result(commands)
    print(f"part2 result: {result2}")
