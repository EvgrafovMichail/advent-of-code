from pathlib import Path

ANY_CODE = "?"


def read_barcodes(path_to_file: Path) -> list[str]:
    with path_to_file.open(mode="r") as file:
        barcodes = [
            line_cleared for line in file
            if (line_cleared := line.strip())
        ]

    return barcodes


def get_complition_commands_amount(barcode: str) -> int:
    unique_codes_amount = get_unique_codes_amount(barcode)

    if unique_codes_amount <= 1:
        return 1

    for commands_amount in range(unique_codes_amount, len(barcode)):
        for i in range(commands_amount):
            codes_seen = {
                barcode[j] for j in range(i, len(barcode), commands_amount)
                if barcode[j] != ANY_CODE
            }

            if 1 < len(codes_seen):
                break

        else:
            return commands_amount

    return len(barcode)


def get_unique_codes_amount(barcode: str) -> int:
    codes_seen = {code for code in barcode if code != ANY_CODE}
    return len(codes_seen)


if __name__ == "__main__":
    barcodes = read_barcodes(Path("./input.txt"))
    result1 = sum(
        get_complition_commands_amount(barcode)
        for barcode in barcodes
    )
    print(f"part1 result: {result1}")

    barcode = "".join(barcodes)
    result2 = get_complition_commands_amount(barcode)
    print(f"part2 result: {result2}")
