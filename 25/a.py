from utils import *
ensure_data()

import re

data = rdl()

keys = []
locks = []



for p in range(0, len(data), 8):

    def geti(p, l1, l2, l3, l4, l5, l6, l7):
        if l2[p] == ".":
            return 0
        if l3[p] == ".":
            return 1
        if l4[p] == ".":
            return 2
        if l5[p] == ".":
            return 3
        if l6[p] == ".":
            return 4
        if l7[p] == ".":
            return 5

    l1 = data[p]
    l2 = data[p + 1]
    l3 = data[p + 2]
    l4 = data[p + 3]
    l5 = data[p + 4]
    l6 = data[p + 5]
    l7 = data[p + 6]
    if l1 == "#####":
        locks.append((
            geti(0, l1, l2, l3, l4, l5, l6, l7),
            geti(1, l1, l2, l3, l4, l5, l6, l7),
            geti(2, l1, l2, l3, l4, l5, l6, l7),
            geti(3, l1, l2, l3, l4, l5, l6, l7),
            geti(4, l1, l2, l3, l4, l5, l6, l7),
        ))
    else:
        keys.append((
            geti(0, l7, l6, l5, l4, l3, l2, l1),
            geti(1, l7, l6, l5, l4, l3, l2, l1),
            geti(2, l7, l6, l5, l4, l3, l2, l1),
            geti(3, l7, l6, l5, l4, l3, l2, l1),
            geti(4, l7, l6, l5, l4, l3, l2, l1),
        ))

tt = 0
for l in locks:
    for k in keys:
        isok = True
        for p, lpos in enumerate(l):
            allowed = 5 - lpos
            if allowed < k[p]:
                isok = False
                break

        print(l, k, isok)
        if isok:
            tt += 1


print(keys)
print(locks)
print(tt)

