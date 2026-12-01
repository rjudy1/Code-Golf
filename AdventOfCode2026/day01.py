# Advent of Code 2026 Day 1
# Author:   Rachael Judy
# Purpose:  most and least common in counter

import aocd
from collections import Counter
import math

from mycookie import cookie

ready = True
day = 1
stage = 'b'

c = Counter(aocd.get_data(cookie, day, 2026).split('\n'))
result = math.prod([int(n) for (n, _) in (c.most_common(3) if stage == 'a' else c.most_common()[-3:])])

print(f'result: \n{result}; ready={ready}')
if ready:
    aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
