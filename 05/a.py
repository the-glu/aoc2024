from utils import *
ensure_data()

import re

data = rdl()

rmode = False
rules = []
prints = []

for x in data:
    if not rmode:
        if not x:
            rmode = True
        else:
            s = x.split("|")
            rules.append((int(s[0]), int(s[1])))

    else:
        prints.append([int(y) for y in x.split(",")])

def isok(tp):
    for pos in range(0, len(tp)):
        p = tp[pos]

        for n in tp[pos + 1:]:
            if (n, p) in rules:
                return False
    return True

tt = 0
for tp in prints:
    if isok(tp):
        tt += tp[len(tp) // 2]

print(tt)


def isok2(tp):
    for pos in list(range(0, len(tp)))[::-1]:
        p = tp[pos]

        for n in tp[pos + 1:]:
            if (n, p) in rules:
                return pos, tp.index(n)
    return -1, -1

tt = 0
for tp in prints:
    if not isok(tp):
        tpp = tp[::]

        print(tpp)
        while (toswap := isok2(tpp)) != (-1, -1):
            x = tpp.pop(toswap[0])
            tpp.insert(toswap[1], x)

        tt += tpp[len(tpp) // 2]

print(tt)

