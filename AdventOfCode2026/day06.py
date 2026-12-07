# Advent of Code 2026 Day 6
# Author:   Rachael Judy
# Purpose:  square grid from graph adjacencies, find center, orientation, and location of 2026 node from three sources

import aocd
import networkx as nx

from mycookie import cookie

day = 6
stage = 'b'

G = nx.Graph((int(a), int(b)) for line in aocd.get_data(cookie, day, 2026).splitlines() for a, rest in [line.split('-')] for b in rest.split(','))

result = nx.center(G)[0]  # lowest eccentricity
if stage == 'b':
    # keep recovering coordinates until 2026 is found
    manhattan = lambda a, b: abs(a[1]-b[1]) + abs(a[0]-b[0])
    known_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    while True:
        for node in G.nodes()-known_coords.keys():
            matches = {(x,y) for x in range(100) for y in range(100) if node not in known_coords and all(manhattan(v, (x,y))==nx.shortest_path_length(G, node, k)  for k, v in known_coords.items())}
            if len(matches) == 1:
                print(node, matches)
                known_coords[node] = matches.pop()
                break

        # after adding a node, check for specifically 2026
        matched = {(x,y) for x in range(100) for y in range(100) if all(manhattan(v, (x, y)) == nx.shortest_path_length(G, k, 2026) for k, v in known_coords.items())}
        if len(matched) == 1:
            x, y = matched.pop()
            result = f'{x},{y}'
            break

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
