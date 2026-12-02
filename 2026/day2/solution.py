#!/usr/bin/env python

import fileinput


def solve1(lines: list[str]) -> int:
    program = lines[0]
    pos = {c: i + 1 for i, c in enumerate("roygbv")}
    pos_len = len(pos)
    cur = "r"

    total_dist = 0

    for nxt in program:
        cur_pos = pos[cur]
        nxt_pos = pos[nxt]
        if nxt_pos <= cur_pos:
            total_dist += pos_len - cur_pos + nxt_pos
        else:
            total_dist += nxt_pos - cur_pos

        cur = nxt

    return total_dist


def solve2(lines: list[str]) -> int:
    program = list(lines[0])
    pos = {c: i + 1 for i, c in enumerate("roygbv")}
    pos_len = len(pos)

    cur = "r"
    total_dist = 0

    while program:
        metric = lambda nxt: (
            pos_len - pos[cur] + pos[nxt]
            if pos[nxt] <= pos[cur]
            else pos[nxt] - pos[cur]
        )
        nxt = max(program, key=metric)
        program.remove(nxt)

        total_dist += metric(nxt)
        cur = nxt

    return total_dist


if __name__ == "__main__":
    with fileinput.input(encoding="utf-8") as stdin:
        lines = [line.strip() for line in stdin]

    print("Part1: ", solve1(lines))
    print("Part2: ", solve2(lines))
