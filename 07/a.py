from utils import *
ensure_data()

import re

data = rdl()

eq = []

for x in data:
    xx = x.split(": ")
    eq.append((int(xx[0]), [int(y) for y in xx[1].split(" ")]))

def okcable(tt, numbers):

    def check(r):
        # r = str(bin(r))[2:]
        # while len(r) < len(numbers) - 1:
        #     r = "0" + r

        def ternary(n):
            if n == 0:
                return '0'
            nums = []
            while n:
                n, r = divmod(n, 3)
                nums.append(str(r))
            return ''.join(reversed(nums))

        r = str(ternary(r))
        while len(r) < len(numbers) - 1:
            r = "0" + r

        # print(tt, numbers, r)

        c = numbers[0]

        for p in range(0, len(numbers) - 1):
            if r[p] == "0":
                c += numbers[p + 1]
            elif r[p] == "1":
                c *= numbers[p + 1]
            else:
                c = int(str(c) + str(numbers[p + 1]))

        # print(c)

        if c == tt:
            # print("!!")
            return True

    for tc in range(0, 3 ** (len(numbers) - 1)):
        if check(tc):
            return True

xx = 0
z = 0
for tt, numbers in eq:
    if okcable(tt, numbers):
        xx += tt
    z += 1
    print(z, z / len(eq))
print(xx)
