from itertools import cycle


def solve(path):
    program = list(open(path).read().strip())
    order = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
    return travel(program), travel(sorted(program, key=order.get))


def travel(program):
    cs, cnt = cycle("oygbvr"), 0
    for p in program:
        while next(cs) != p:
            cnt += 1
        cnt += 1
    return cnt

