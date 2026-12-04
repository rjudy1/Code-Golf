# Advent of Code 2026 Day 4
# Author:   Rachael Judy
# Purpose:  find minimum length repeating pattern in strings with wildcard

import aocd
from mycookie import cookie

day = 4
stage = 'a'

data = aocd.get_data(cookie, day, 2026).replace('?', '.')
result = 0
for barcode in data.split('\n') if stage == 'a' else [data.replace('\n', '')]:
    for length in range(1, len(barcode)+1):
        template = barcode[:length]
        for start in range(0, len(barcode), length):
            if not all(c1 == '.' or c2 == '.' or c1 == c2 for c1, c2 in zip(template, barcode[start:start + length])):  break  # pattern mismatch
            template = ''.join(c2 if c1 == '.' else c1 for c1, c2 in zip(barcode[start:start + length], template))  # update template
        else:
            result += length
            break

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
