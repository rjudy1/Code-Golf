# Advent of Code 2026 Day 3
# Author:   Rachael Judy
# Purpose:  look for squares/rotated squares in a grid

import aocd

from mycookie import cookie

ready = 1
day = 3
stage = 'b'

T = {(i, j) for i, row in enumerate(aocd.get_data(cookie, day, 2026).splitlines()) for j, v in enumerate(row) if v == '#'}
result = sum({(k-l+j, l+k-i), (i-l+j, j+k-i)}.issubset(T) for (i, j) in T for (k, l) in T if (k==i if stage=='a' else k>=i) and l>j)

print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
