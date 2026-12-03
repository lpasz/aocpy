from itertools import combinations
from pathlib import Path


def solve(path):
    lines = Path(path).read_text().strip().splitlines()
    pts = {
        x + y * 1j
        for y, line in enumerate(lines)
        for x, c in enumerate(line)
        if c == "#"
    }
    squares = {}

    for p, q in combinations(pts, 2):
        vector = q - p
        rot_90 = vector * 1j
        r = p + rot_90
        s = q + rot_90
        if r in pts and s in pts:
            unrotated = p.real == q.real or p.imag == q.imag
            squares[frozenset({p, q, r, s})] = unrotated

    return sum(squares.values()), len(squares)


assert (359, 1945) == solve("../aoclj/assets/aoc26/day03/input.txt")
