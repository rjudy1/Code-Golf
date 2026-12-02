# Advent of Code 2026 Day 2
# Author:   Rachael Judy
# Purpose:  jump to next waypoint of instructed color, greedy reorg

import aocd
from functools import reduce

from mycookie import cookie

ready = True
day = 2
stage = 'b'

data = aocd.get_data(cookie, day, 2026) if stage == 'a' else ''.join(sorted(aocd.get_data(cookie, day, 2026), key=lambda c: 'rvbgyo'.index(c)))
result = reduce(lambda r, instr: r + 'roygbvroygbv'.index(instr, r % 6 + 1) - r % 6, data, 0)

print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
