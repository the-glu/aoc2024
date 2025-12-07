from utils import *
ensure_data()

import re

data = rdl()

stones = [int(x) for x in  data[0].split(" ")]


# for x in range(0, 25):
#     nstones = []
#
#     for s in stones:
#         if s == 0:
#             nstones.append(1)
#         elif len(str(s)) % 2 == 0:
#             s2 = str(s)
#             p = len(s2) // 2
#             nstones.append(int(s2[:p]))
#             nstones.append(int(s2[p:]))
#         else:
#             nstones.append(s * 2024)
#
#     # print(nstones)
#     print(x, len(stones), len(nstones), len(nstones) - len(stones))
#     stones = nstones
#
# print(len(nstones))

from functools import lru_cache

@lru_cache(maxsize=None)
def computett(v, left):
    if left == 0:
        return 1
    else:
        if v == 0:
            return computett(1, left - 1)
        elif len(str(v)) % 2 == 0:
            s2 = str(v)
            p = len(s2) // 2
            return computett(int(s2[:p]), left - 1) +  computett(int(s2[p:]), left - 1)
        else:
            return computett(v * 2024, left - 1)

tt = 0
for v in stones:
    tt += computett(v, 75)
print(tt)
