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
            spos = (x, y, 0)
        if m[x, y] == "E":
            epos = (x, y)


for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] != "#":
            for ax, ay in around(x, y, croix=False):
                if m.get((ax, ay), "#") == "#":
                    g.add_edge((x, y, 0), (ax, ay, 1), weight=1)
                else:
                    g.add_edge((x, y, 0), (ax, ay, 0), weight=1)
                    g.add_edge((x, y, 1), (ax, ay, 1), weight=1)
        else:
            for ax, ay in around(x, y, croix=False):
                if m.get((ax, ay), "#") != "#":
                    g.add_edge((x, y, 1), (ax, ay, 1), weight=1)

nonmur = nx.shortest_path_length(g, source=spos, target=(epos[0], epos[1], 0), weight="weight")
print(nonmur)

path = nx.shortest_path(g, source=spos, target=(epos[0], epos[1], 0), weight="weight")
print(path)

dists = {}

for d, pos in enumerate(path):
    dists[(pos[0], pos[1])] = d

tt = 0

def targets(x, y, dist):
    ts = []

    for cdist in range(1, dist + 1):
        for bd in range(0, cdist + 1):
            for dx, dy in [
                (bd, bd - cdist),
                (bd, -(bd - cdist)),
                (-bd, bd - cdist),
                (-bd, -(bd - cdist)),
            ]:
                if m.get((x + dx, y + dy), "#") != "#":
                    ts.append((x + dx, y + dy, cdist))
    return ts

# def walk(x, y, rdist):
#
#     todo = [(x, y, rdist)]
#     done = []
#     dists = []
#
#     if rdist == 0:
#         return []
#
#     while todo:
#         x, y, rdist = todo.pop(0)
#
#         for a2x, a2y in around(x, y, croix=False):
#             if (a2x, a2y) not in m:
#                 continue
#             if (a2x, a2y) in done:
#                 continue
#             done.append((a2x, a2y))
#             if m.get((a2x, a2y), "#") != "#":
#                 dists.append((a2x, a2y, rdist))
#             else:
#                 todo.append((a2x, a2y, rdist - 1))
#
#     return dists

for cx, cy in dists.keys():
    done = []
    for a2x, a2y, used in targets(cx, cy, 20):
        if (a2x, a2y) in dists and (a2x, a2y) not in done:
            odist = dists[cx, cy] - dists[a2x, a2y] + used
            if odist <= -100:
                print(odist)
                tt += 1
                done.append((a2x, a2y))

print(tt)


# import networkx as nx
#
# tt = 0
#
# for sx in range(0, mx):
#     for sy in range(0, my):
#         print(sx, sy)
#         if m[sx, sy] == "#":
#
#             g = nx.DiGraph()
#             for x in range(0, mx):
#                 for y in range(0, my):
#                     if m[x, y] != "#":
#                         for ax, ay in around(x, y, croix=False):
#                             if m.get((ax, ay), "#") == "#" and ax == sx and ay == sy:
#                                 g.add_edge((x, y, 0), (ax, ay, 1), weight=1)
#                             else:
#                                 g.add_edge((x, y, 0), (ax, ay, 0), weight=1)
#                                 g.add_edge((x, y, 1), (ax, ay, 1), weight=1)
#                     elif x == sx and y == sy:
#                         for ax, ay in around(x, y, croix=False):
#                             if m.get((ax, ay), "#") != "#":
#                                 g.add_edge((x, y, 1), (ax, ay, 1), weight=1)
#             try:
#                 nmur = nx.shortest_path_length(g, source=spos, target=(epos[0], epos[1], 1), weight="weight")
#                 if nonmur - nmur >= 100:
#                     tt += 1
#                 if nonmur - nmur >= 1:
#                     print(nonmur - nmur)
#             except Exception:
#                 pass
#
# print(tt)
#
#
# # paths = nx.all_simple_paths(g, source=spos, target=(epos[0], epos[1], 1), cutoff=nonmur - 99)
# # m = 0
# # tt = 0
# # for p in paths:
# #     n = 0
# #     if nonmur - len(p) >= 100:
# #         print(len(p), nonmur - len(p))
# #         tt += 1
# #
# # print(tt)
