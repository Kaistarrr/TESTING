import sys, random, itertools; sys.path.insert(0,'.')
from shapes import analyse
checked = 0; bad = []
def go(D):
    global checked
    D = tuple(sorted(D, reverse=True)); r = analyse(D); checked += 1
    if r["ge3"] is not None and r["ge3"] < r["le2"]:
        bad.append((D, r)); print("COUNTEREXAMPLE", D, r, flush=True)
    return r
# family 1: two long + (k-2) equal short, k = 7, 8
for k in (7, 8):
    for s in (1, 2, 3):
        for A in range(s, 41):
            for B in range(s, A + 1):
                go([A, B] + [s] * (k - 2))
print("family1 done", checked, flush=True)
# family 2: three long + (k-3) short, k=7,8
for k in (7, 8):
    for A in range(1, 31):
        for B in range(1, A + 1):
            for C in range(1, B + 1, 2):
                go([A, B, C] + [1] * (k - 3))
print("family2 done", checked, flush=True)
# family 3: random D, k = 7, 8, lengths with heavy-tailed distribution
random.seed(1)
for _ in range(3000):
    k = random.choice((7, 7, 8))
    go([max(1, int(random.paretovariate(0.8))) % 60 + 1 for _ in range(k)])
print("family3 done", checked, "counterexamples", len(bad), flush=True)
