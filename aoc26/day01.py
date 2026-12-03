from math import prod
from collections import Counter

def solve(file):
    data = [int(n) for n in open(file).read().split()]
    freq = [n for n, cnt in Counter(data).most_common()]

    return prod(freq[0:3]), prod(freq[-3:])


