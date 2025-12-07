from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)


handled = []

def findreg(x, y):
    todo = [(x, y)]
    v = m[x, y]

    r = []

    while todo:
        cx, cy = todo.pop()

        r.append((cx, cy))

        for ax, ay in around(cx, cy, croix=False):
            if m.get((ax, ay)) == v and (ax, ay) not in todo and (ax, ay) not in r:
                todo.append((ax, ay))

    return r


deltas = []
deltas.append((-1, 1))
deltas.append((-1, -1))
deltas.append((1, -1))
deltas.append((1, 1))

tt, tt2 = 0, 0

for x in range(0, mx):
    for y in range(0, my):
        if (x, y) not in handled:
            reg = findreg(x, y)

            ar = len(reg)
            f = 0
            f2 = 0
            v = m[x, y]

            for rx, ry in reg:
                handled.append((rx, ry))

                for ax, ay in around(rx, ry, croix=False):
                    if m.get((ax, ay)) != v:
                        f += 1

                #####
                # AA
                # A.
                #

                for dx, dy in deltas:

                    if m.get((rx + dx, ry)) != v and m.get((rx, ry + dy)) != v:
                        f2 += 1

                    if m.get((rx + dx, ry)) == v and m.get((rx, ry + dy)) == v and m.get((rx + dx, ry + dy)) != v:
                        f2 += 1

            tt += f * ar
            tt2 += f2 * ar

print(tt, tt2)


