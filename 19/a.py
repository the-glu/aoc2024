from utils import *
ensure_data()

import re

data = rdl()

twls = data[0].split(", ")

targets = data[2:]

print(twls, targets)

import functools

@functools.lru_cache()
def risok(target):

    if not target:
        return 1

    sval = 0

    for t in twls:
        if target.startswith(t):
            sval += risok(target[len(t):])

    return sval

tt = 0
tt2 = 0
for t in targets:
    if risok(t):
        tt += 1
    tt2 += risok(t)

print(tt, tt2)
