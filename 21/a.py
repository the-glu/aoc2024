from utils import *
ensure_data()

import re

data = rdl()

numpad = [
    ["7", "8", "9"],
    ["4", "5", "6"],
    ["1", "2", "3"],
    ["X", "0", "A"],
]

dpad = [
    ["X", "^", "A"],
    ["<", "V", ">"],
]

numpadopti = {
    "0": {
        "A": ">A",
        "1": "^<A",
        "2": "^A",
        "3": "^>A",
        "4": "^^<A",
        "5": "^^A",
        "6": "^^>A",
        "7": "^^^<A",
        "8": "^^^A",
        "9": "^^^>A",
    },
    "A": {
        "0": "<A",
        "1": "^<<A",
        "2": "<^A",
        "3": "^A",
        "4": "^^<<A",
        "5": "<^^A",
        "6": "^^A",
        "7": "^^^<<A",
        "8": "<^^^A",
        "9": "^^^A",
    },
    "1": {
        "A": ">>VA",
        "0": ">VA",
        "2": ">A",
        "3": ">>A",
        "4": "^A",
        "5": "^>A",
        "6": "^>>A",
        "7": "^^A",
        "8": "^^>A",
        "9": "^^>>A",
    },
    "2": {
        "A": "V>A",
        "0": "VA",
        "1": "<A",
        "3": ">A",
        "4": "<^A",
        "5": "^A",
        "6": "^>A",
        "7": "<^^A",
        "8": "^^A",
        "9": "^^>A",
    },
    "3": {
        "A": "VA",
        "0": "<VA",
        "1": "<<A",
        "2": "<A",
        "4": "<<^A",
        "5": "<^A",
        "6": "^A",
        "7": "<<^^A",
        "8": "<^^A",
        "9": "^^A",
    },
    "4": {
        "A": ">>VVA",
        "0": ">VVA",
        "2": "V>A",
        "3": "V>>A",
        "1": "VA",
        "5": ">A",
        "6": ">>A",
        "7": "^A",
        "8": "^>A",
        "9": "^>>A",
    },
    "5": {
        "A": "VV>A",
        "0": "VVA",
        "1": "<VA",
        "3": "V>A",
        "4": "<A",
        "2": "VA",
        "6": ">A",
        "7": "<^A",
        "8": "^A",
        "9": "^>A",
    },
    "6": {
        "A": "VVA",
        "0": "<VVA",
        "1": "<<VA",
        "2": "<VA",
        "4": "<<A",
        "5": "<A",
        "3": "VA",
        "7": "<<^A",
        "8": "<^A",
        "9": "^A",
    },
    "7": {
        "A": ">>VVVA",
        "0": ">VVVA",
        "2": "VV>A",
        "3": "VV>>A",
        "1": "VVA",
        "5": "V>A",
        "6": "V>>A",
        "4": "VA",
        "8": ">A",
        "9": ">>A",
    },
    "8": {
        "A": "VVV>A",
        "0": "VVVA",
        "1": "<VVA",
        "3": "VV>A",
        "4": "<VA",
        "2": "VVA",
        "6": "V>A",
        "7": "<A",
        "5": "VA",
        "9": ">A",
    },
    "9": {
        "A": "VVVA",
        "0": "<VVVA",
        "1": "<<VVA",
        "2": "<VVA",
        "4": "<<VA",
        "5": "<VA",
        "3": "VVA",
        "7": "<<A",
        "8": "<A",
        "6": "VA",
    },
}

dpadopti = {
    "^": {
        "A": ">A",
        "<": "V<A",
        "V": "VA",
        ">": "V>A",
    },
    "A": {
        "^": "<A",
        "<": "V<<A",
        "V": "<VA",
        ">": "VA",
    },
    "<": {
        "^": ">^A",
        "A": ">>^A",
        "V": ">A",
        ">": ">>A",
    },
    "V": {
        "^": "^A",
        "A": "^>A",
        "<": "<A",
        ">": ">A",
    },
    ">": {
        "^": "<^A",
        "A": "^A",
        "<": "<<A",
        "V": "<A",
    }
}

def findn(code):
    cpos = "A"
    r = ""
    for x in code:
        if x == cpos:
            r += "A"
        else:
            r += numpadopti[cpos][x]
            cpos = x
    return r

def findd(code):
    cpos = "A"
    r = ""
    for x in code:
        if x == cpos:
            r += "A"
        else:
            r += dpadopti[cpos][x]
            cpos = x
    return r

from functools import lru_cache

@lru_cache(maxsize=None)
def finddl(code, level):

    if level == 0:
        return len(code)


    cpos = "A"
    r = 0
    for x in code:
        if x == cpos:
            r += 1
        else:
            r += finddl(dpadopti[cpos][x], level - 1)
            cpos = x
    return r


tt = 0
tt2 = 0
for x in data:
    tt += len(findd(findd(findn(x)))) * int(x[:-1].lstrip("0"), 10)
    tt2 += finddl(findn(x), 25) * int(x[:-1].lstrip("0"), 10)
print(tt)
print(tt2)

