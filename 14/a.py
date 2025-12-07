from utils import *
ensure_data()

import re

data = rdl()

rbts = []

for x in data:
    v = x.split(" ")
    pv = v[0][2:].split(",")
    px, py = int(pv[0]), int(pv[1])
    vv = v[1][2:].split(",")
    vx, vy = int(vv[0]), int(vv[1])

    rbts.append((px, py, vx, vy))

mx = 101
my = 103

# mx = 11
# my = 7

def dorot():
    nrbts = []

    for px, py, vx, vy in rbts:
        px += vx
        py += vy
        px = px % mx
        py = py % my

        nrbts.append((px, py, vx, vy))

    return nrbts


mmx = mx // 2
mmy = my // 2

mmmmm = 1000000000

for _ in range(0, 103*101):
    rbts = dorot()
    q1 = 0
    q2 = 0
    q3 = 0
    q4 = 0
    # print(_, _ / (103*101))

    ctt = 0
    for px, py, vx, vy in rbts:
        for opx, opy, vx, vy in rbts:
            ctt += (px - opx) ** 2 + (py - opy) ** 2

    if ctt < mmmmm:

        mmmmm = ctt

        print("!!!!!!!!!!!")
        print(_)
        for y in range(0, my):
            for x in range(0, mx):
                c = 0
                for px, py, vx, vy in rbts:
                    if px == x and py == y:
                        c += 1
                print(c if c > 0 else ".", end="")
            print("")

mmx = mx // 2
mmy = my // 2

q1 = 0
q2 = 0
q3 = 0
q4 = 0

for y in range(0, my):
    for x in range(0, mx):
        c = 0
        for px, py, vx, vy in rbts:
            if px == x and py == y:
                c += 1
        print(c if c > 0 else ".", end="")

        if x < mmx and y < mmy:
            q1 += c
        if x > mmx and y < mmy:
            q2 += c
        if x > mmx and y > mmy:
            q3 += c
        if x < mmx and y > mmy:
            q4 += c
    print("")


print(q1, q2, q3, q4, q1 * q2 * q3 * q4)

