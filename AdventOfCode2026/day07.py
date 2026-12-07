# Advent of Code 2026 Day 7
# Author:   Rachael Judy
# Purpose:  find coordinates from relationships between nodes

import aocd
from z3 import *

from mycookie import cookie

day = 7
stage = 'b'

solver = Solver()
for line in aocd.get_data(cookie, day, 2026).splitlines():
    match line.split():
        case [x, 'is', offset, 'from', y]:
            dx, dy = map(int, offset.split(','))
            for axis, d in zip('xy', (dx, dy)):
                solver.add(Real(x+axis) == Real(y+axis) + d)
        case [x, 'is', 'between', y, 'and', z]:
            for axis in 'xy':
                solver.add(2*Real(x+axis) == Real(y+axis) + Real(z+axis))
        case [x, 'is', 'at', coords]:
            a, b = map(int, coords.split(','))
            solver.add(Real(x+'x') == a, Real(x+'y') == b)

solver.check()
model = solver.model()
result = f"{model[Real('SHOVELx')]},{model[Real('SHOVELy')]}" if stage == 'a' else f"{model[Real('Xx')]},{model[Real('Xy')]}"

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
