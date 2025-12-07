from utils import *
ensure_data()

import re

data = rdl()

secrets = [int(x) for x in data]

print(secrets)

def doround(s):
    s2 = s * 64
    s = s ^ s2
    s = s % 16777216
    s2 = s // 32
    s = s ^ s2
    s = s % 16777216
    s2 = s * 2048
    s = s ^ s2
    s = s % 16777216
    return s

# for x in range(0, 2000):
#     s2 = [doround(s) for s in secrets]
#     secrets = s2
#
# print(sum(secrets))
values = []
previousvalues = secrets[::]

for x in range(0, 2000):
    s2 = [doround(s) for s in secrets]

    deltas = []

    for p, v in enumerate(s2):
        deltas.append(((v % 10) - (previousvalues[p] % 10), v % 10))

    values.append(deltas)

    previousvalues = s2[::]
    secrets = s2

# print(values)

txtdeltas = []

for p in range(0, len(secrets)):
    t = []
    for d in values:
        t.append(str(d[p][0]))
    # print(t)
    txtdeltas.append("," + ",".join(t) + ",")

# print(txtdeltas)

besttt = 0

for x1 in range(-9, 10):
    for x2 in range(-9, 10):
        for x3 in range(-9, 10):
            for x4 in range(-9, 10):

                val = "," + ",".join([str(x1), str(x2), str(x3), str(x4)]) + ","
                tt = 0
                # xaa = []
                for p in range(0, len(secrets)):
                    try:
                        i = txtdeltas[p].index(val)
                    except ValueError:
                        # xaa.append("_")
                        continue
                    # print(i)
                    vvv = txtdeltas[p][:(i + len(val))].count(",") - 2
                    # print(vvv, len(values[p]))
                    tt += values[vvv][p][1]
                    # xaa.append((values[vvv][p][1], vvv, p))

                if tt > besttt:
                    besttt = tt
                    print(val, besttt)

print(besttt)
