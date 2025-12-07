from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)

printmap(m, mx, my)

tt = 0
for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "X":
            for d in [(0, 1), (0, -1), (1, 0), (-1, 0), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
                p1 = x + d[0], y + d[1]
                p2 = p1[0] + d[0], p1[1] + d[1]
                p3 = p2[0] + d[0], p2[1] + d[1]

                if m.get(p1) == "M" and m.get(p2) == "A" and m.get(p3) == "S":
                    tt += 1

print(tt)


tt = 0
for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "A":
            p1 = x - 1, y + 1
            p2 = x + 1, y + 1
            p3 = x - 1, y - 1
            p4 = x + 1, y - 1

            if m.get(p1) == "M" and m.get(p4) == "S" or m.get(p1) == "S" and m.get(p4) == "M":
                if m.get(p2) == "M" and m.get(p3) == "S" or m.get(p2) == "S" and m.get(p3) == "M":
                    tt += 1

print(tt)
