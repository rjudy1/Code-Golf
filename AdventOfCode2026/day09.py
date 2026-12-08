# Advent of Code 2026 Day 9
# Author:   Rachael Judy
# Purpose:

import aocd

from mycookie import cookie

day = 9
stage = 'a'

data = aocd.get_data(cookie, day, 2026).splitlines()


print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
