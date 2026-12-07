# Advent of Code 2026 Day 5
# Author:   Rachael Judy
# Purpose:  find numbers reachable from up to 3 and infinite sequential ops from a set of operations

import aocd

from mycookie import cookie

day = 5
stage = 'b'

# parse buttons based on integer operands
buttons = [lambda x : x//10, lambda x: sum(int(d)*10**i for i, d in enumerate(oct(x)[:1:-1]))]
for i, b in enumerate(aocd.get_data(cookie, day, 2026).replace('[', '').replace(']', '').split()):
    match b:
        case _ if '->' in b:
            buttons.append(lambda x, b=b: int(str(x).replace(b[:b.index('-')], b[b.index('>')+1:])))
        case _ if '/' in b:
            buttons.append(lambda x, b=b: x//int(b[1:]))
        case _ if '*' in b:
            buttons.append(lambda x, b=b: x*int(b[1:]))
        case _ if b.isnumeric():
            buttons.append(lambda x, b=b: x*10 + int(b))

visited, frontier, press = {0}, {0}, 0
while frontier and (stage != 'a' or press < 3):
    frontier = { y for x in frontier for b in buttons if (y := b(x)) not in visited and (stage == 'a' or y < 10000) }
    visited |= frontier
    press += 1
result = sum(visited)

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
