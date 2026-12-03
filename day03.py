from itertools import combinations


def points(data):
    return {
        x + (y * 1j)
        for y, line in enumerate(data)
        for x, c in enumerate(line)
        if c == "#"
    }


def solve(data):
    squares = set()
    squares_list = []
    pts = points(data.splitlines())

    for p, q in combinations(pts, 2):
        vector = q - p
        rotate_90 = vector * 1j
        r = p + rotate_90
        s = q + rotate_90

        if r in pts and s in pts:
            square = frozenset({p, q, r, s})
            if square not in squares:
                squares_list.append((p, q, r, s))
                squares.add(square)

    non_rotated = sum(
        p.real == q.real or p.imag == q.imag for p, q, _, _ in squares_list
    )

    return non_rotated, len(squares_list)
