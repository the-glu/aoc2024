from utils import *
ensure_data()

import re

data = rdl()

tt = 0
while data:
    if not data[0]:
        data.pop(0)
        continue
    ba = data.pop(0)
    bb = data.pop(0)
    prz = data.pop(0)

    ba = ba.split(" ")
    bax = int(ba[2][2:-1])
    bay = int(ba[3][2:])

    bb = bb.split(" ")
    bbx = int(bb[2][2:-1])
    bby = int(bb[3][2:])

    prz = prz.split(" ")
    przx = int(prz[1][2:-1])
    przy = int(prz[2][2:])

    from z3 import *
    s = Solver()
    nba = Real("nba")
    s.add(nba >= 0)
    # s.add(nba <= 100)
    nbb = Real("nbb")
    s.add(nbb >= 0)
    # s.add(nbb <= 100)
    przx += 10000000000000
    przy += 10000000000000

    s.add(nba * bax + nbb * bbx == przx)
    s.add(nba * bay + nbb * bby == przy)

    print(s)
    s.check()
    try:
        m = s.model()
        tt += m[nba].as_long() * 3 + m[nbb].as_long()
    except Exception:
        pass
print(tt)


