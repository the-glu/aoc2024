from utils import *
ensure_data()

import re

data = rdl()

cpos = []

for cd in data:
    cd = cd.split(",")
    cpos.append((int(cd[0]), int(cd[1])))

print(cpos)


for pouet in range(2950, 4000):
    cpos2 = cpos[:pouet]

    ex, ey = 6, 6
    ex, ey = 70, 70

    import networkx as nx
    g = nx.DiGraph()

    for x in range(0, ex + 1):
        for y in range(0, ey + 1):
            for ax, ay in around(x, y, croix=False):
                if 0 <= ax <= ex:
                    if 0 <= ay <= ey:
                        if (ax, ay) not in cpos2:
                            g.add_edge((x, y), (ax, ay))

    try:
        print(pouet, nx.shortest_path_length(g, source=(0, 0), target=(ex, ey)))
    except Exception:
        print(cpos2[-1])
        raise

