from pathlib import Path


def parse(line):
    return [(idx, itm) for idx, itm in enumerate(line) if itm != "?"]


def fits(fp, n):
    acc = {}
    return all(acc.setdefault(idx % n, itm) == itm for idx, itm in fp)

def solve(path):
    lines = Path(path).read_text().strip().splitlines()

    part1 = sum(
        next((i for i in range(1, len(line) + 1) if fits(parse(line), i)))
        for line in lines
    )

    bigline = "".join(lines)
    bigparse = parse(bigline)

    part2 = next((i for i in range(1, len(bigline)) if fits(bigparse, i)))

    return (part1, part2)


assert (7862, 1749) == solve("./assets/aoc26/day04/input.txt")
