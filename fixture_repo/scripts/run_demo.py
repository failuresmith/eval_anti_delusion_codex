from app.service import process_lines


def main() -> None:
    lines = [
        "team alpha: apples, oranges",
        "team beta: pears",
        "# comment lines are ignored",
    ]
    rendered = process_lines(lines, {"prefix": "[demo] ", "dedupe": True})
    for line in rendered:
        print(line)


if __name__ == "__main__":
    main()
