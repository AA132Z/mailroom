from pathlib import Path


def count_by_group(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    lines = text.strip().split("\n")
    header = lines[0]
    for line in lines:
        if line != header:
            group = line.strip().split(",")[3]
            counts[group] = counts.get(group, 0) + 1
    return counts


def count_total(text: str) -> int:
    lines = text.strip().split("\n")
    return len(lines) - 1


def main() -> None:
    text = Path("data/subscribers.csv").read_text(encoding="utf-8")
    print("Total subscribers:", count_total(text))
    counts = count_by_group(text)
    for group in sorted(counts):
        print(group + ":", counts[group])
