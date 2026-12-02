# Advent of Code 2026 Day 3
# Author:   Rachael Judy
# Purpose:

import aocd

from mycookie import cookie

ready = True
day = 3
stage = 'a'

data = aocd.get_data(cookie, day, 2026)



print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
