"""Check that the Cycle 30 map accounts for Cycles 1–29 and links to each report."""

from argparse import ArgumentParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HEADER = "| Cycle | Result | Exact statement supported | First unresolved step |"


def check(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines.count(HEADER) != 1:
        raise SystemExit("Expected one research-map table")
    table = lines[lines.index(HEADER) + 2:]
    rows = []
    for line in table:
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 4 or not all(cells):
            raise SystemExit("Expected four populated cells in every research-map row")
        rows.append(cells[0])

    expected = [f"[Cycle {n}](cycle-{n:02}.md)" for n in range(1, 30)]
    if rows != expected:
        raise SystemExit(f"Expected Cycles 1–29 once each in order; found {len(rows)} rows")
    for n in range(1, 30):
        if not (path.parent / f"cycle-{n:02}.md").is_file():
            raise SystemExit(f"Missing source report for Cycle {n}")
    print("Research map: 29 complete rows in order and 29 source reports present")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=ROOT / "cycle-30.md")
    check(parser.parse_args().path)


if __name__ == "__main__":
    main()
