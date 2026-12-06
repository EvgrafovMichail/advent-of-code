from collections import defaultdict
from collections.abc import (
    Generator,
    Iterable,
)
from pathlib import Path


def read_input_data_as_numbers(path_to_input: Path) -> Generator[int, None, None]:
    with path_to_input.open(mode="r") as file:
        for line in file:
            line_cleared = line.strip()

            if not line_cleared.isdecimal():
                continue

            yield int(line_cleared)


def get_top_k_numbers_by_freq(
    numbers: Iterable[int],
    k: int = 3,
    most_frequent: bool = True,
) -> Generator[int, None, None]:
    number_to_counter = defaultdict[int, int](int)

    for number in numbers:
        number_to_counter[number] += 1

    numbers_sorted = sorted(
        number_to_counter,
        key=lambda key: number_to_counter[key],
        reverse=most_frequent,
    )

    for i in range(k):
        yield numbers_sorted[i]


def get_part1_solution(path_to_input: Path) -> int:
    numbers = read_input_data_as_numbers(path_to_input)
    result = 1

    for number in get_top_k_numbers_by_freq(numbers):
        result *= number
        
    return result


def get_part2_solution(path_to_input: Path) -> int:
    numbers = read_input_data_as_numbers(path_to_input)
    result = 1

    for number in get_top_k_numbers_by_freq(numbers, most_frequent=False):
        result *= number
        
    return result


if __name__ == "__main__":
    path_to_input = Path("./input.txt")

    result1 = get_part1_solution(path_to_input)
    print(f"part1 result: {result1}")

    result2 = get_part2_solution(path_to_input)
    print(f"part2 result: {result2}")
