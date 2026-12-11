# Advent of Code 2026 Day 11
# Author:   Rachael Judy
# Purpose:  trace instructions forward to result and backwards to possible sources with collapse ranges

import aocd
import math

from mycookie import cookie

day = 11
stage = 'b'

if stage == 'a':  # dangerous choice, exec everything
    acc = 2026
    for instr in aocd.get_data(cookie, day, year=2026).splitlines():
        if 'if' in instr:
            exec(instr+'else acc')
        else:
            exec(instr)
    result = acc
else:
    def collapse(ranges):  # fold/collapse/merge inclusive ranges
        ranges.sort()
        folded = []
        for l, u in ranges:
            if folded and l <= folded[-1][1] + 1:
                pl, pu = folded[-1]
                folded[-1] = (pl, max(pu, u))
            else:
                folded.append((l, u))
        return folded

    q = [(2026, 2026)]
    for instr in aocd.get_data(cookie, day, year=2026).splitlines()[::-1]:
        if 'if' in instr:
            _, _, a, op, b, _, _, comp, c = instr.split(' ')
            mi, ma = -math.inf if comp == '<' else int(c) + 1, math.inf if comp == '>' else int(c) - 1

            new_q = list()
            for p, r in q:
                if a == 'acc' and (np := max(p - int(b), mi)) <= (nr := min(r - int(b), ma)):  # condition applied x+b
                    new_q.append((np, nr))
                if b == 'acc' and (np := max(int(a) - r, mi)) <= (nr := min(int(a) - p, ma)):  # condition applied a-x
                    new_q.append((np, nr))
                if p < mi:  # range not applying to > condition
                    new_q.append((p, min(mi - 1, r)))
                if r > ma:  # range not applying to < condition
                    new_q.append((max(p, ma + 1), r))
            q = collapse(new_q)

        else:
            _, _, a, op, b = instr.split(' ')
            q = [(p - int(b), r - int(b)) if a == 'acc' else (int(a) - r, int(a) - p) for p, r in q]

    result = sum(r-p+1 for p, r in q)

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
