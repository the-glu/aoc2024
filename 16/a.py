from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)

import networkx as nx
g = nx.DiGraph()

for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "S":
            spos = (x, y, ">")
        if m[x, y] == "E":
            epos = (x, y)


for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] != "#":
            g.add_edge((x, y, ">"), (x, y, "^"), weight=1000)
            g.add_edge((x, y, ">"), (x, y, "V"), weight=1000)
            g.add_edge((x, y, "<"), (x, y, "^"), weight=1000)
            g.add_edge((x, y, "<"), (x, y, "V"), weight=1000)
            g.add_edge((x, y, "^"), (x, y, "<"), weight=1000)
            g.add_edge((x, y, "^"), (x, y, ">"), weight=1000)
            g.add_edge((x, y, "V"), (x, y, "<"), weight=1000)
            g.add_edge((x, y, "V"), (x, y, ">"), weight=1000)

            for dx, dy, d in [
                (1, 0, "V"),
                (-1, 0, "^"),
                (0, 1, ">"),
                (0, -1, "<"),
            ]:
                if m.get((x + dx, y + dy), "#") != "#":
                    g.add_edge((x, y, d), (x + dx, y + dy, d), weight=1)

print(g)

for d in ["^", "V", "<", ">"]:
    paths = nx.shortest_path(g, source=spos, target=(epos[0], epos[1], d), weight="weight")

    pg = nx.path_graph(paths)

    tt = 0

    for ea in pg.edges():
        tt += g.edges[*ea]["weight"]

    print(tt)

marked = []

for d in [">"]:
    paths = nx.all_shortest_paths(g, source=spos, target=(epos[0], epos[1], d), weight="weight")

    for p in paths:

        for pp in p:
            x, y = pp[0], pp[1]

            if (x, y) not in marked:
                marked.append((x, y))

print(len(marked))

