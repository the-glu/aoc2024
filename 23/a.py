from utils import *
ensure_data()

import re

data = rdl()

friends = []
grpid = {}

for p in data:
    p = p.split("-")

    if p[0] in grpid:
        eid = grpid[p[0]]
        grpid[p[1]] = eid
        friends[eid].append(p[1])
    elif p[1] in grpid:
        eid = grpid[p[1]]
        grpid[p[0]] = eid
        friends[eid].append(p[0])
    else:
        grpid[p[0]] = len(friends)
        grpid[p[1]] = len(friends)
        friends.append(p[::])

print(friends, grpid)

indis = []
pairs = []

for p in data:
    p = p.split("-")

    pairs.append((p[0], p[1]))
    pairs.append((p[1], p[0]))

    if p[0] not in indis:
        indis.append(p[0])
    if p[1] not in indis:
        indis.append(p[1])

import itertools
# import math
# trpls = []
#
# tt = 0
# for se in friends:
#     for p1, p2, p3 in itertools.combinations(se, 3):
#         if p1[0] == "t" or p2[0] == "t" or p3[0] == "t":
#
#             if (p1, p2) in pairs and (p2, p3) in pairs and (p1, p3) in pairs:
#                 l = sorted([p1, p2, p3])
#                 if l not in trpls:
#                     trpls.append(l)
#                 tt += 1
#
# print(len(trpls))

import networkx as nx
g = nx.Graph()

for p in data:
    p = p.split("-")
    g.add_edge(p[0], p[1])

b = ""

for c in nx.find_cliques(g):
    x = ",".join(sorted(c))
    if len(x) > len(b):
        b = x
print(b)
