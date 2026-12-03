# Advent of Code 2026 Day 4
# Author:   Rachael Judy
# Purpose:

import aocd

from mycookie import cookie

ready = 1
day = 4
stage = 'a'

data = aocd.get_data(cookie, day, 2026).split('\n')



print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
