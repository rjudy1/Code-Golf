# Advent of Code 2026 Day 9
# Author:   Rachael Judy
# Purpose:

import aocd
from collections import defaultdict

from mycookie import cookie

day = 9
stage = 'a'

data = aocd.get_data(cookie, day, 2026).splitlines()
# with open('data/test.csv') as f:
#     data = f.read().splitlines()

# parse data into map or graph
borders = {(-1, k) for k in range(0, len(data[0]))} | {(len(data), k) for k in range(0, len(data[0]))} | {(k, -1) for k in range(0, len(data))} | {(k, len(data[0])) for k in range(0, len(data))}
missing = set()
traces = defaultdict(lambda: '#')
obstacles = set()
for i, line in enumerate(data):
    for j, letter in enumerate(line):
        if letter == '.':
            traces[i, j] = '.'
            missing.add((i, j))
        elif letter == '#':
            obstacles.add((i, j))
        else:
            traces[(i, j)] = letter

obstacles |= borders
# traces[0, 0] = 'F'
# traces[len(data)-1, 0] = 'L'
# traces[len(data)-1, len(data[0])-1] = 'J'
# traces[0, len(data[0])-1] = '7'

# fill in missing traces until either queue empties or no changes made
while missing:
    changed = False
    for i, j in missing:
        # find if two resolved neighbors with open ends into this piece, get the piece that fits and fill in traces
        # borders and obstructions cannot be crossed
        # two and only two must be satisfied to populate
        # above could be | or F or 7 di-1, dj
        # left could be - or F or L  di, dj-1
        # right could be - or 7 or J di, dj+1
        # down could be | or J or L  di+1, dj

        # need to handle directions fixed by openings options
        fixed_open = set()
        if traces[i-1, j] in {'|', 'F', '7'}:  # up
            fixed_open.add(0)
        if traces[i+1, j] in {'|', 'J', 'L'}:  # down
            fixed_open.add(1)
        if traces[i, j-1] in {'-', 'F', 'L'}:  # left
            fixed_open.add(2)
        if traces[i, j+1] in {'-', 'J', '7'}:  # right
            fixed_open.add(3)

        openings = set()
        if traces[i-1, j] in {'|', 'F', '7', '.'}:  # up
            openings.add(0)
        if traces[i+1, j] in {'|', 'J', 'L', '.'}:  # down
            openings.add(1)
        if traces[i, j-1] in {'-', 'F', 'L', '.'}:  # left
            openings.add(2)
        if traces[i, j+1] in {'-', 'J', '7', '.'}:  # right
            openings.add(3)

        closed = set()
        if traces[i-1, j] in {'-', 'J', 'L', '#'}:
            closed.add(0)
        if traces[i+1, j] in {'-', 'F', '7', '#'}:
            closed.add(1)
        if traces[i, j-1] in {'|', 'J', '7', '#'}:
            closed.add(2)
        if traces[i, j+1] in {'|', 'F', 'L', '#'}:
            closed.add(3)

        # undetermined = set()
        # if traces[i-1, j] == '.':
        #     undetermined.add(0)
        # if traces[i+1, j] == '.':
        #     undetermined.add(1)
        # if traces[i, j-1] == '.':
        #     undetermined.add(2)
        # if traces[i, j+1] == '.':
        #     undetermined.add(3)
        # if two are obstacles and two are unknown, also

        if len(fixed_open) == 2:
            if {0, 1}.issubset(fixed_open):
                traces[i, j] = '|'
            elif {0, 2}.issubset(fixed_open):
                traces[i, j] = 'J'
            elif {0, 3}.issubset(fixed_open):
                traces[i, j] = 'L'
            elif {1, 2}.issubset(fixed_open):
                traces[i, j] = '7'
            elif {1, 3}.issubset(fixed_open):
                traces[i, j] = 'F'
            elif {2, 3}.issubset(fixed_open):
                traces[i, j] = '-'

            missing.remove((i, j))
            changed = True
            # print(i, j, traces[i, j])
            break


        elif len(openings) == 2 and len(closed) == 2:
            if {0, 1}.issubset(openings):
                traces[i, j] = '|'
            elif {0, 2}.issubset(openings):
                traces[i, j] = 'J'
            elif {0, 3}.issubset(openings):
                traces[i, j] = 'L'
            elif {1, 2}.issubset(openings):
                traces[i, j] = '7'
            elif {1, 3}.issubset(openings):
                traces[i, j] = 'F'
            elif {2, 3}.issubset(openings):
                traces[i, j] = '-'

            missing.remove((i, j))
            changed = True
            # print(i, j, traces[i, j])
            break

        # if len(closed) == 2 and len(undetermined) == 2:
        #     if {0, 1}.issubset(closed) and {2, 3}.issubset(undetermined):
        #         traces[i, j] = '-'
        #     elif {0, 2}.issubset(closed)  and {1, 3}.issubset(undetermined):
        #         traces[i, j] = 'F'
        #     elif {0, 3}.issubset(closed)  and {1, 2}.issubset(undetermined):
        #         traces[i, j] = '7'
        #     elif {1, 2}.issubset(closed)  and {0, 3}.issubset(undetermined):
        #         traces[i, j] = 'L'
        #     elif {1, 3}.issubset(closed)  and {0, 2}.issubset(undetermined):
        #         traces[i, j] = 'J'
        #     elif {2, 3}.issubset(closed)  and {0, 1}.issubset(undetermined):
        #         traces[i, j] = '|'
        #
        #     missing.remove((i, j))
        #     changed = True
        #     break

    if not changed:
        break

# part b make single closed loop with what's left in missing




# calculate value
base_values = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L':11, 'J': 13, '#': 0, '.': 0}
result = sum(base_values[symbol]*(1+i+1000*j) for (i, j), symbol in traces.items())



print(f'result: \n{result}')
# aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
