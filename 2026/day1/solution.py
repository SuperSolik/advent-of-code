#!/usr/bin/env python

import fileinput
from collections import Counter
from collections.abc import Iterable


def solve1(lines: Iterable[str]) -> int:
    nums = Counter(lines)
    a, b, c = sorted(nums.keys(), key=lambda el: nums.get(el), reverse=True)[:3]
    return int(a) * int(b) * int(c)


def solve2(lines: Iterable[str]) -> int:
    nums = Counter(lines)
    a, b, c = sorted(nums.keys(), key=lambda el: nums.get(el))[:3]
    return int(a) * int(b) * int(c)


if __name__ == "__main__":
    with fileinput.input(encoding="utf-8") as stdin:
        lines = [line.strip() for line in stdin]

    print("Part1: ", solve1(lines))
    print("Part2: ", solve2(lines))
