# Advent of Code 2026 Day 10
# Author:   Rachael Judy
# Purpose:  shortest paths in individual components and A* in coupled components in multiple graphs

import aocd
import heapq
from itertools import count
import networkx as nx

from mycookie import cookie

day = 10
stage = 'b'

result = 1
for grid in aocd.get_data(cookie, day, 2026).split('\n\n'):
    # process graph (redundant loops)
    map = {r+1j*c: sym for r, line in enumerate(grid.splitlines()) for c, sym in enumerate(line) if sym in '.@S'}
    G = nx.Graph([(x, x+dx) for x in map for dx in {-1, 1, -1j, 1j} if x+dx in map])
    robots = [node for node in map if map[node] == '@']
    shelters = [node for node in map if map[node] == 'S']

    # score individual routes
    if stage == 'a':
        score = 0
        for comp in [*nx.connected_components(G)]:
            (r, ) = set(comp).intersection(set(robots))
            (s, ) = set(comp).intersection(set(shelters))
            score += nx.shortest_path_length(G, r, s)
        result *= score

    # score coupled routes
    elif stage == 'b':
        # A* heuristic: maximum remaining individual distance to shelter
        distances = [nx.single_source_shortest_path_length(G, shelter) for shelter in shelters]
        heuristic = lambda rs: max(distances[i].get(r, float('inf')) for i, r in enumerate(rs))

        # (estimated total cost, steps, counter, positions)
        counter = count()  # tie breaker to prevent comparing complex
        q = [(heuristic(tuple(robots)), 0, next(counter), tuple(robots))]
        visited = {tuple(robots): 0}
        while q:
            _, step, _, rs = heapq.heappop(q)
            if rs == tuple(shelters):  break  # found shelters
            for d in {-1, 1, -1j, 1j}:
                new_rs = tuple(r+d if r+d in G.nodes else r for r in rs)
                if step + 1 < visited.get(new_rs, float('inf')):  # least steps for this stage
                    visited[new_rs] = step + 1
                    heapq.heappush(q, (step + 1 + heuristic(new_rs), step + 1, next(counter), new_rs))
        result *= step

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
