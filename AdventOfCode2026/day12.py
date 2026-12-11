# Advent of Code 2026 Day 12
# Author:   Rachael Judy
# Purpose:

import aocd

from mycookie import cookie

day = 12
stage = 'a'

data = aocd.get_data(cookie, day, year=2026).splitlines()



print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
aocd.submit(0, part=b, day=day, year=2026, session=cookie)
