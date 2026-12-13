# Advent of Code 2026 Day 12
# Author:   Rachael Judy
# Purpose:  DP on recursive expansion rooms (trick: entrances only at centers regardless of room type)

import aocd
from collections import defaultdict
from itertools import combinations
import networkx as nx

from mycookie import cookie

day = 12
stage = 'a'

data = aocd.get_data(cookie, day, year=2026).split('\n\n')

SIZE = len(data[1].splitlines()[0])
N, S, E, W = 1j * (SIZE // 2), SIZE - 1 + 1j * (SIZE // 2), SIZE // 2 + 1j * (SIZE - 1), SIZE // 2
direction = {N: -1, S: 1, E: 1j, W: -1j}
inverse = {W: E, N: S, E: W, S: N}

rooms = dict()
DP_table = defaultdict(dict)  # room, layer, source to possible destinations to path length
for i in range(0, len(data), 3):
    label = data[i].split()[-1].strip('"":')
    recursive = data[i+1].splitlines()
    rooms[label] = recursive

    # build mundane expanded path lengths
    mundane = data[i+2].splitlines()
    G = nx.Graph()  # could one liner and do every other point but probably not worth the effort
    G.add_nodes_from([(i+1j*j) for i in range(SIZE) for j in range(SIZE) if mundane[i][j] == '.'])
    G.add_edges_from([(n, n+dx) for n in G for dx in (-1, 1, 1j, -1j) if n+dx in G])
    for d0, d1 in combinations((N, S, E, W), 2):  # paths from every entrance to every exit
        try:
            DP_table[label, -1, d0][d1] = nx.shortest_path_length(G, d0, d1)
            DP_table[label, -1, d1][d0] = DP_table[label, -1, d0][d1]
        except nx.NetworkXNoPath:  pass  # no path exists; this is expected

# build recursive expansions up
for layer in range(9):
    for r, recursive in rooms.items():
        G = nx.Graph()
        # internal connections from edge to edge of contained rooms
        for i in range(SIZE):
            for j in range(SIZE):
                for d0 in [N, S, E, W]:
                    for d1 in DP_table[recursive[i][j], layer - 1, d0]:
                        G.add_edge((i+1j*j, d0), (i+1j*j, d1), weight=DP_table[recursive[i][j], layer - 1, d0][d1])

        # connection from contained room edge to adjacent room with appropriate entrance/exit
        G.add_edges_from([((n, d0), (n+direction[d0], inverse[d0])) for (n, d0) in G if (n+direction[d0], inverse[d0]) in G], weight=1)

        # paths from edge to edge
        for d0, d1 in combinations((N, S, E, W), 2):
            try:
                DP_table[r, layer, d0][d1] = nx.shortest_path_length(G, (d0, d0), (d1, d1), weight="weight")
                DP_table[r, layer, d1][d0] = DP_table[r, layer, d0][d1]
            except nx.NetworkXNoPath:  pass  # some expected to fail to path

result = DP_table['T', 8, W][E]  # left edge to right edge

print(f'result: \n{result}')
aocd.submit(result, part=stage, day=day, year=2026, session=cookie)
aocd.submit(0, part='b', day=day, year=2026, session=cookie)
