# Advent of Code 2026 Day 6
# Author:   Rachael Judy
# Purpose:  square grid from graph adjacencies, find center, orientation, and location of 2026 node from three sources

import aocd
import networkx as nx

from mycookie import cookie

day = 6
stage = 'b'

G = nx.Graph((int(a), int(b)) for line in aocd.get_data(cookie, day, 2026).splitlines() for a, rest in [line.split('-')] for b in rest.split(','))

# keep recovering coordinates until 2026 can be trilaterated
pls = dict(nx.all_pairs_shortest_path_length(G))  # precompute shortest paths
known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
while 2026 not in known:
    for n in {2026, *(G.nodes() - known.keys())}:
        if len(matches := {(x, y) for dx in range(-pls[n][2], pls[n][2] + 1) for dy in {pls[n][2] - abs(dx), abs(dx) - pls[n][2]} if all(abs(v[0] - (x:= known[2][0] + dx))+abs(v[1] - (y:= known[2][1] + dy)) == pls[n][k] for k, v in known.items())}) == 1:
            known[n] = matches.pop()
            break
result = nx.center(G)[0] if stage == 'a' else ','.join(str(known[2026])[1:-1].split(', '))

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
