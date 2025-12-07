from utils import *
ensure_data()

import re

data = rdl()

r = re.findall(r"(mul\((\d{1,3}),(\d{1,3})\))|(do\(\))|(don't\(\))", "".join(data))

print(r)

act = True

tt = 0
for rr in r:
    if rr[0] and act:
        tt += int(rr[1]) * int(rr[2])
    elif rr[3]:
        act = True
    elif rr[4]:
        act = False

print(tt)
