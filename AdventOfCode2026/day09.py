# Advent of Code 2026 Day 9
# Author:   Rachael Judy
# Purpose:  constraint propogation to known connectors and form full connected component

import aocd

from mycookie import cookie

day = 9
stage = 'b'

# connect to neighbors based on type
PIPES = {'|':{-1, 1}, '-':{-1j, 1j}, 'F':{1, 1j}, '7':{1, -1j}, 'L':{-1, 1j}, 'J':{-1, -1j}, '.':{-1, 1, -1j, 1j}, '#':{}}
G = {r+c*1j: {r + c * 1j + d for d in PIPES[x]} for r, l in enumerate(aocd.get_data(cookie, day, 2026).splitlines()) for c, x in enumerate(l)}
for part in 'a', stage:  # have to resolve fixed positions first
    while True:
        changed = False
        for x in G:
            if len(G[x]) == 2: continue  # if neighbors in two directions, this segment already resolved

            G[x] = {q for q in G[x] if q in G and x in G[q]}  # bidirectional connections
            done = {q for q in G[x] if len(G[q]) == 2} # resolved neighbors

            if len(done) == 2:  # if exactly two biconnecting neighbors are done, then so is p
                G[x] = done
                changed = True
            elif len(done) == 1 and part == 'b':  # follow path through resolved neighbor until hit unresolved point to eliminate connected components
                a, (b,) = x, done
                while len(G[b]) == 2:
                    a, (b,) = b, G[b] - {a}

                G[x] -= {b}  # remove unresolved point from connection to p (prevent smaller connected component)
                changed = True
        if not changed: break

COSTS = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13,'.':0,'#':0}
result =  sum(COSTS[d] * int(1 + x.real + x.imag*1000) for x in G for d in PIPES if PIPES[d] == {q - x for q in G[x]})  # sum distance factor and isolate type based on neighbors

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
