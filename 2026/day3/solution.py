#!/usr/bin/env python

import fileinput


def solve1(lines: list[str]) -> int:
    w, h = len(lines[0]), len(lines)

    squares = 0
    for y in range(h):
        trees = []
        for x in range(w):
            if lines[y][x] == "#":
                trees.append(x)

        for i in range(len(trees)):
            x1 = trees[i]
            for j in range(i + 1, len(trees)):
                x2 = trees[j]
                diff_x = x2 - x1
                diff_y = 0

                x3, y3 = x1 - diff_y, y + diff_x
                x4, y4 = x2 - diff_y, y + diff_x

                if not (0 <= x3 < w and 0 <= y3 < h and 0 <= x4 < w and 0 <= y4 < h):
                    continue

                if lines[y3][x3] == "#" and lines[y4][x4] == "#":
                    squares += 1

    return squares


def solve2(lines: list[str]) -> int:
    w, h = len(lines[0]), len(lines)

    trees = []

    for y in range(h):
        for x in range(w):
            if lines[y][x] == "#":
                trees.append((x, y))

    squares = set()

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            x1, y1 = trees[i]
            x2, y2 = trees[j]

            diff_x = x2 - x1
            diff_y = y2 - y1

            x3, y3 = x1 - diff_y, y1 + diff_x
            x4, y4 = x2 - diff_y, y2 + diff_x

            if not (0 <= x3 < w and 0 <= y3 < h and 0 <= x4 < w and 0 <= y4 < h):
                continue

            if lines[y3][x3] == "#" and lines[y4][x4] == "#":
                square = tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))
                squares.add(square)

    return len(squares)


if __name__ == "__main__":
    with fileinput.input(encoding="utf-8") as stdin:
        lines = [line.strip() for line in stdin]

    print("Part1: ", solve1(lines))
    print("Part2: ", solve2(lines))
