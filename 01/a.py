from utils import *
ensure_data()

data = rdl()

l1 = []
l2 = []

for x in data:
    xx = x.split()
    l1.append(int(xx[0]))
    l2.append(int(xx[1]))

print(l1, l2)

l1 = sorted(l1)
l2 = sorted(l2)

tt = 0

for p in range(len(l1)):

    tt += abs(l1[p] - l2[p])

print(tt)

si = 0

for p in l1:
    si += p * l2.count(p)

print(si)
