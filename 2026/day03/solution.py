from pathlib import Path

TREE_SIGN = "#"


def read_tree_grid(path_to_file: Path) -> list[str]:
    with path_to_file.open(mode="r") as file:
        tree_grid = [
            line_cleaned for line in file
            if (line_cleaned := line.strip())
        ]

    return tree_grid


def get_part1_solution(grid: list[str]) -> int:
    square_counter = 0
    grid_length, grid_width = len(grid), len(grid[0])

    for shift in range(1, grid_length):
        for i in range(grid_length - shift):
            for j in range(grid_width - shift):
                if (
                    grid[i][j] == TREE_SIGN and grid[i + shift][j] == TREE_SIGN
                    and grid[i][j + shift] == TREE_SIGN
                    and grid[i + shift][j + shift] == TREE_SIGN
                ):
                    square_counter += 1

    return square_counter


def get_part2_solution(grid: list[str]) -> int:
    square_counter = 0
    grid_length, grid_width = len(grid), len(grid[0])

    for shift in range(1, grid_length):
        for i in range(grid_length - shift):
            for j in range(grid_width - shift):
                for shift_rotation in range(shift):
                    if (
                        grid[i][j + shift_rotation] == TREE_SIGN
                        and grid[i + shift - shift_rotation][j] == TREE_SIGN
                        and grid[i + shift_rotation][j + shift] == TREE_SIGN
                        and grid[i + shift][j + shift - shift_rotation] == TREE_SIGN
                    ):
                        square_counter += 1

    return square_counter


if __name__ == "__main__":
    path_to_input = Path("./input.txt")
    grid = read_tree_grid(path_to_input)
    result1 = get_part1_solution(grid)
    print(f"part1 result: {result1}")

    result2 = get_part2_solution(grid)
    print(f"part2 result: {result2}")
