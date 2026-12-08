# Advent of Code 2026 Day 8
# Author:   Rachael Judy
# Purpose:  password hashing with N letters from Nth letter reversed

import aocd
import math

from mycookie import cookie

day = 8
stage = 'b'

data = aocd.get_data(cookie, day, 2026).splitlines()
seed, start, length = data[0].split()[1], int(data[1].split()[2]), int(data[2].split()[2])
if stage == 'b':
    start += 100000000000000

i = 1
total_length = len(seed)
while total_length < start+length:
    if len(seed) < math.ceil(math.sqrt((start + length) * 2)) * 2 + 100:  # buffer length
        seed = ''.join([seed, seed[i - 1:2 * i - 1][::-1]])
    total_length += i
    i += 1

i -= 1
tail = seed[i - 1:2 * i - 1][::-1]
result = tail[start - (total_length - i) - 1: start - (total_length - i) + length - 1]

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
