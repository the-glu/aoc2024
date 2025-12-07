from utils import *
ensure_data()

import re

data = rdl()

secmode = False

vals = {}
eqs = {}

xyxors = {}
xyands = {}

swaps = {
    "cnk": "qwf",
    "qwf": "cnk",
    "vhm": "z14",
    "z14": "vhm",
    "mps": "z27",
    "z27": "mps",
    "z39": "msq",
    "msq": "z39",
}

print(",".join(sorted(swaps.keys())))

for x in data:
    if not x:
        secmode = True
    else:
        if secmode:
            v, q = x.split(" -> ")
            if q in swaps:
                q = swaps[q]
            eqs[q] = v.split(" ")
            v = v.split(" ")
            if (v[0].startswith("y") and v[2].startswith("x")) or (v[0].startswith("x") and v[2].startswith("y")):
                if v[0].startswith("x"):
                    f = f"{v[0]}{v[2]}"
                else:
                    f = f"{v[2]}{v[0]}"
                # print(f)
                if v[1] == "AND":
                    if f in xyands:
                        print("?")
                    else:
                        xyands[f] = q
                if v[1] == "XOR":
                    if f in xyxors:
                        print("?")
                    else:
                        xyxors[f] = q
        else:
            k, v = x.split(": ")
            vals[k] = int(v)

print(xyands)
print(xyxors)

pcarry = None

for x in range(0, 44):
    s = f"{x:02}"
    andg = xyands[f"x{s}y{s}"]
    xorg = xyxors[f"x{s}y{s}"]

    if pcarry:
        zeq = eqs[f"z{s}"]
        if zeq[1] != "XOR":
            print("zeq, wrong MODE, should have xor", x, xorg, pcarry, zeq)
            a = 1 / 0

        if not (zeq[0] == xorg and zeq[2] == pcarry):
            if not (zeq[2] == xorg and zeq[0] == pcarry):
                print("zeq, wrong co, should have", x, xorg, pcarry, zeq)
                a = 1 / 0

        intg = None

        for k, v in eqs.items():
            if v[1] == "AND" and ((v[0] == pcarry and v[2] == xorg) or (v[2] == pcarry and v[0] == xorg)):
                intg = k

        if not intg:
            print("intg", x)
            a = 1 / 0

        carry = None

        for k, v in eqs.items():
            if v[1] == "OR" and ((v[0] == intg and v[2] == andg) or (v[2] == intg and v[0] == andg)):
                carry = k

        if not carry:
            print("carry", x)
            a = 1 / 0

        pcarry = carry
    else:
        pcarry = andg


a = 1 / 0

while eqs:
    for dv, q in eqs.items():
        if q[0] in vals and q[2] in vals:
            if q[1] == "AND":
                v = vals[q[0]] & vals[q[2]]
            if q[1] == "OR":
                v = vals[q[0]] | vals[q[2]]
            if q[1] == "XOR":
                v = vals[q[0]] ^ vals[q[2]]
            vals[dv] = v
            del eqs[dv]
            break

print(vals)

i = 0
r = ""

while f"z{i:02}" in vals:
    r = str(vals[f"z{i:02}"]) + r
    i += 1

print(r, int(r, 2))

