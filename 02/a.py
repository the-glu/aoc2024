from utils import *
ensure_data()

data = rdl()

reports = []

for l in data:
    reports.append([int(y) for y in l.split(" ")])

def issafe(r):
    r = r[::]
    if r[0] == r[1]:
        return False
    inc = r[0] < r[1]

    c = r.pop(0)

    while r:
        n = r.pop(0)

        if abs(n - c) > 3:
            return False
        if n - c == 0:
            return False
        if inc and n < c:
            return False
        if not inc and n > c:
            return False

        c = n
    return True

tt = 0
for r in reports:
    if issafe(r):
        tt += 1
    else:
        tmp = r[::]
        for tor in range(len(tmp)):
            tmp2 = tmp[::]
            tmp2.pop(tor)
            if issafe(tmp2):
                tt += 1
                break
    # print(r, issafe(r))
print(tt)
