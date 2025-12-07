from utils import *
ensure_data()

import re

data = rdl()

m, mx, my = readmap(data)

spos = []

for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "0":
            spos.append((x, y))

def computedests(px, py, cval):

    if m[px, py] == "9":
        return [(px, py)]

    r = []

    for ax, ay in around(px, py, croix=False):
        if m.get((ax, ay)) == str(cval + 1):
            for rr in computedests(ax, ay, cval + 1):
                if rr not in r or True:
                    r.append(rr)

    return r

sco = 0
for x, y in spos:
    sco += len(computedests(x, y, 0))

print(sco)


