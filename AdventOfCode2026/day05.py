# Advent of Code 2026 Day 5
# Author:   Rachael Judy
# Purpose:  find numbers reachable from up to 3 and infinite sequential ops from a set of operations

import aocd

from mycookie import cookie

day = 5
stage = 'b'

data = aocd.get_data(cookie, day, 2026).replace('[', '').replace(']', '').split()
# data = '[9] [*9] [/2] [1->9] [oct] [bksp]'.replace('[', '').replace(']', '').split()
result = 0

# parse buttons based on integer operands
buttons = dict()
for i, b in enumerate(data):
    if b == 'bksp':
        buttons[i] = lambda x, b=b: x//10
    elif b == 'oct':
        buttons[i] = lambda x, b=b: sum(int(digit)*10**i for i, digit in enumerate(oct(x)[:1:-1]))
    elif b.find('->') != -1:
        buttons[i] = lambda x, b=b: int(str(x).replace(b[:b.index('-')], b[b.index('>')+1:]))
    elif b.find('/') != -1:
        buttons[i] = lambda x, b=b: x//int(b[1:])
    elif b.find('*') != -1:
        buttons[i] = lambda x, b=b: x*int(b[1:])
    else:
        buttons[i] = lambda x, b=b: x*10 + int(b)

visited = {0}
visited_combos = set()
for press in range(3 if stage == 'a' else 10**100):  # run until visited combos stops expanding
    new_visited = set()
    if len(visited)*len(buttons) == len(visited_combos):
        break
    for x in visited:
        for i in range(len(buttons)):
            y = buttons[i](x)
            visited_combos.add((i,x))
            if y not in new_visited and y < 10000:
                new_visited.add(y)
    visited = new_visited
    print(press, len(visited))


result = sum(visited)


print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
