from utils import *
ensure_data()

import re

data = rdl()

# datam = []
# orders = []
# m = {}
#
# for d in data:
#     if m:
#         for x in d:
#             orders.append(x)
#     else:
#         if not d:
#             m, mx, my = readmap(datam)
#         else:
#             datam.append(d)
#
# cx, cy = 0, 0
# for (px, py), v in m.items():
#     if v == "@":
#         cx, cy = px, py
#         break
#
# print(cx, cy)
#
# omap = {
#     "^": (-1, 0),
#     "v": (1, 0),
#     "<": (0, -1),
#     ">": (0, 1)
# }
#
# for o in orders:
#     dx, dy = omap[o]
#
#     if m[cx + dx, cy + dy] == "#":
#         pass
#     elif m[cx + dx, cy + dy] == ".":
#         m[cx, cy] = "."
#         cx += dx
#         cy += dy
#         m[cx, cy] = "@"
#     elif m[cx + dx, cy + dy] == "O":
#         dd = 1
#
#         while m[cx + dx * dd, cy + dy * dd] == "O":
#             dd += 1
#
#         if m[cx + dx * dd, cy + dy * dd] == ".":
#             m[cx + dx * dd, cy + dy * dd] = "O"
#             m[cx, cy] = "."
#             cx += dx
#             cy += dy
#             m[cx, cy] = "@"
#
# printmap(m, mx, my)
#
# tt = 0
#
# for x in range(0, mx):
#     for y in range(0, my):
#         if m[x, y] == "O":
#             tt += y + 100 * x
# print(tt)

datam = []
orders = []
m = {}

for d in data:
    if m:
        for x in d:
            orders.append(x)
    else:
        if not d:
            m, mx, my = readmap(datam)
        else:
            nd = ""
            for x in d:
                if x == "#":
                    nd += "##"
                if x == "O":
                    nd += "[]"
                if x == ".":
                    nd += ".."
                if x == "@":
                    nd += "@."
            datam.append(nd)

cx, cy = 0, 0
for (px, py), v in m.items():
    if v == "@":
        cx, cy = px, py
        break

print(cx, cy)

omap = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1)
}

printmap(m, mx, my)

for o in orders:
    dx, dy = omap[o]

    if m[cx + dx, cy + dy] == "#":
        pass
    elif m[cx + dx, cy + dy] == ".":
        m[cx, cy] = "."
        cx += dx
        cy += dy
        m[cx, cy] = "@"
    elif m[cx + dx, cy + dy] in "[]":

        def canbepushed(x, y):
            if dx == 0:
                if m[x, y + dy * 2] == ".":
                    return True
                if m[x, y + dy * 2] == "#":
                    return False
                return canbepushed(x, y + dy * 2)
            else:
                if m[x, y] == "[":
                    tocheck = [y, y + 1]
                else:
                    tocheck = [y, y - 1]
                for yy in tocheck:
                    if m[x + dx, yy] == "#":
                        return False
                    if m[x + dx, yy] in "[]":
                        if not canbepushed(x + dx, yy):
                            return False

                return True


        def plzpush(x, y):
            if dx == 0:
                if m[x, y + dy] != ".":
                    plzpush(x, y + dy)
                m[x, y + dy] = m[x, y]
            else:

                if m[x, y] == "[":
                    tocheck = [y, y + 1]
                else:
                    tocheck = [y, y - 1]
                for yy in tocheck:
                    if m[x + dx, yy] in "[]":
                        plzpush(x + dx, yy)
                for yy in tocheck:
                    m[x + dx, yy] = m[x, yy]
                    m[x, yy] = "."


        if canbepushed(cx + dx, cy + dy):
            plzpush(cx + dx, cy + dy)

            m[cx, cy] = "."
            cx += dx
            cy += dy
            m[cx, cy] = "@"
        else:
            print("can't")

    # printmap(m, mx, my)

tt = 0

for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "[":
            tt += y + 100 * x
print(tt)
