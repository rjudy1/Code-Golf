# Advent of Code 2026 Day 2
# Author:   Rachael Judy
# Purpose:

import aocd
import math

from mycookie import cookie

ready = True
day = 1
stage = 'b'

data = aocd.get_data(cookie, day, 2026).split('\n')



print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
