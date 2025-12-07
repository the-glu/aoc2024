from utils import *
ensure_data()

import re

data = rdl()

ra = int(data[0].split(": ")[1])
rb = int(data[1].split(": ")[1])
rc = int(data[2].split(": ")[1])

p = [int(y) for y in data[4].split(": ")[1].split(",")]


def p2(ca, pos):

    for x in range(0, 8):
        ra = (ca << 3) + x
        rb = 0
        rc = 0
        raa = ra

        sp = 0
        outed = []

        while sp >= 0 and sp < len(p):

            i = p[sp]
            o = p[sp + 1]

            if 0 <= o <= 3:
                co = o
            elif o == 4:
                co = ra
            elif o == 5:
                co = rb
            elif o == 6:
                co = rc

            if i == 0:
                ra = ra // (2 ** co)
            elif i == 1:
                rb = rb ^ o
            elif i == 2:
                rb = co % 8
            elif i == 3:
                if ra != 0:
                    sp = o - 2
            elif i == 4:
                rb = rb ^ rc
            elif i == 5:
                # print(co % 8, end=",")
                outed.append(co % 8)
            elif i == 6:
                rb = ra // (2 ** co)
            elif i == 7:
                rc = ra // (2 ** co)

            sp += 2

        if "".join([str(x) for x in p[-(pos + 1):]]) == "".join([str(x) for x in outed]):
            if outed == p:
                print("!!!!!", raa)
                a = 1 / 0
            else:
                p2(raa, pos + 1)

print(p2(0, 0))

# B = A % 8
# B = B ^ 7
# C = A // (2 ** B)
# B = B ^ 7
#
# A = A // 2 ** 3
#
# B = B ^ C
# Out (B % 8)
#
# if A != 0: loop
