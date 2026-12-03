from itertools import combinations


def solve(data):
    pts = {
        x + y * 1j
        for y, line in enumerate(data.splitlines())
        for x, c in enumerate(line)
        if c == "#"
    }
    squares = {}

    for p, q in combinations(pts, 2):
        d = (q - p) * 1j
        if p + d in pts and q + d in pts:
            squares[frozenset({p, q, p + d, q + d})] = (
                p.real == q.real or p.imag == q.imag
            )

    return sum(squares.values()), len(squares)


data = open("../aoclj/assets/aoc26/day03/input.txt").read().strip()

assert (359, 1945) == solve(data)
