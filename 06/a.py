from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)

cx, cy = list(m.keys())[list(m.values()).index("^")]
dx, dy = -1, 0

m[cx, cy] = "."
ccx, ccy = cx, cy

visited = []

while True:
    if (cx, cy) not in m:
        break
    if (cx, cy) not in visited:
        visited.append((cx, cy))
    nx, ny = cx + dx, cy + dy

    if (nx, ny) not in m:
        break

    if m[nx, ny] == ".":
        cx, cy = nx, ny
    else:
        mtr = {
            (-1, 0): (0, 1),
            (1, 0): (0, -1),
            (0, 1): (1, 0),
            (0, -1): (-1, 0),
        }
        dx, dy = mtr[dx, dy]

print(len(visited))

def is_looping(ox, oy):

    dx, dy = -1, 0
    cx, cy = ccx, ccy

    vmode = []

    while True:
        if (cx, cy) not in m:
            return False
        if (cx, cy, dx, dy) not in vmode:
            vmode.append((cx, cy, dx, dy))
        else:
            return True
        nx, ny = cx + dx, cy + dy

        if (nx, ny) not in m:
            return False

        if m[nx, ny] == "." and (nx, ny) != (ox, oy):
            cx, cy = nx, ny
        else:
            mtr = {
                (-1, 0): (0, 1),
                (1, 0): (0, -1),
                (0, 1): (1, 0),
                (0, -1): (-1, 0),
            }
            dx, dy = mtr[dx, dy]

tt = 0
c = 0
for ox, oy in visited:
    if (ox, oy) == (ccx, ccy):
        continue
    if is_looping(ox, oy):
        tt += 1
    c += 1
    print(c, c / len(visited))

print(tt)
