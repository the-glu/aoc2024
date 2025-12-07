from utils import *
ensure_data()

import re

data = rdl()

l = data[0]

bigmap = []

fid = 0
fmode = True
nbempty = 0
byid = {}

for x in l:
    if fmode:
        for _ in range(int(x)):
            bigmap.append(str(fid))
        byid[fid] = int(x), len(bigmap)

        fid += 1

    else:
        for _ in range(int(x)):
            bigmap.append(".")
            nbempty += 1

    fmode = not fmode

# done = "." * nbempty
#
# while not ("".join(bigmap)).endswith(done):
#
#     def lpos():
#         for p, v in enumerate(bigmap[::-1]):
#             if v != ".":
#                 return len(bigmap) - p - 1, v
#     def rpos():
#         for p, v in enumerate(bigmap):
#             if v == ".":
#                 return p, v
#
#     lp, lv = lpos()
#     rp, rv = rpos()
#
#     print(lp, lv, rp, rv)
#
#     bigmap[rp] = lv
#     bigmap[lp] = rv
#
#
# print("".join(bigmap))
#
# tt = 0
#
# for p, v in enumerate(bigmap):
#     if v != ".":
#         tt += int(v) * p
# print(tt)

for i in range(fid - 1, -1, -1):

    def hasfree(l):
        return "".join(["m" if x != "." else "." for x in bigmap]).find("." * l)

    v, mpos = byid[i]

    fpos = hasfree(v)

    if fpos != -1 and fpos < mpos:
        for p, vv in enumerate(bigmap):
            if vv == str(i):
                bigmap[p] = "."
        for m in range(fpos, fpos + v):
            bigmap[m] = str(i)
        print(i, v, fpos)

    # print("".join(bigmap))

tt = 0

for p, v in enumerate(bigmap):
    if v != ".":
        tt += int(v) * p
print(tt)
