from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)

flist = {}
anodes = []

for k, v in m.items():
    if v == ".":
        continue
    if v not in flist:
        flist[v] = []
    flist[v].append(k)


for f, pos in flist.items():
    for bx, by in pos:
        for cx, cy in pos:
            if bx == cx and by == cy:
                continue

            dx = bx - cx
            dy = by - cy

            for mm in range(1, 50):

                for px, py in [(bx + dx * mm, by + dy * mm), (bx - dx * mm, by - dy * mm), (cx + dx * mm, cy + dy * mm), (cx - dx * mm, cy - dy * mm)]:
                    # if (px, py) in pos:
                    #     continue

                    if (px, py) not in m:
                        continue

                    if (px, py) not in anodes:
                        anodes.append((px, py))


print(flist)
print(anodes)
print(len(anodes))
