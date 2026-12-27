import sys

def solve():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    pos = [0] * (n + 1)

    for i, v in enumerate(map(int, read().split())):
        pos[v] = i

    a = [pos[v] for v in map(int, read().split())]
    b = [0] * n
    k = (n + 63) >> 6
    bit = [[0] * (k + 1) for _ in range(k + 1)]

    up = [[] for _ in range(k + 1)]
    down = [[] for _ in range(k + 1)]

    for i in range(1, k + 1):
        j = i
        while j <= k:
            up[i].append(j)
            j += j & -j
        j = i
        while j:
            down[i].append(j)
            j &= j - 1

    def add(x, y, d):
        cols = up[y]
        for i in up[x]:
            row = bit[i]
            for j in cols:
                row[j] += d

    for i, v in enumerate(a):
        b[v] = i
        add((i >> 6) + 1, (v >> 6) + 1, 1)

    def prefix(x, y):
        s = 0
        cols = down[y]
        for i in down[x]:
            row = bit[i]
            for j in cols:
                s += row[j]
        return s

    out = []

    for _ in range(m):
        q = list(map(int, read().split()))

        if q[0] == 2:
            i, j = q[1]-1, q[2]-1
            u, v = a[i], a[j]
            a[i], a[j] = v, u
            b[u], b[v] = j, i

            x, y = (i >> 6)+1, (j >> 6)+1
            p, r = (u >> 6)+1, (v >> 6)+1

            if x != y and p != r:
                add(x, p, -1)
                add(y, r, -1)
                add(x, r, 1)
                add(y, p, 1)
            continue

        _, l, r, x, y = q
        l -= 1
        x -= 1

        X, Y = (x+32) >> 6, (y+32) >> 6
        L, R = (l+32) >> 6, (r+32) >> 6

        s = prefix(Y,R)-prefix(X,R)-prefix(Y,L)+prefix(X,L)

        lo, hi = X << 6, Y << 6

        for v in a[x:lo]:
            if l <= v < r: s += 1
        for v in a[lo:x]:
            if l <= v < r: s -= 1
        for v in a[hi:y]:
            if l <= v < r: s += 1
        for v in a[y:hi]:
            if l <= v < r: s -= 1
        for v in b[l:L << 6]:
            if lo <= v < hi: s += 1
        for v in b[L << 6:l]:
            if lo <= v < hi: s -= 1
        for v in b[R << 6:r]:
            if lo <= v < hi: s += 1
        for v in b[r:R << 6]:
            if lo <= v < hi: s -= 1

        out.append(str(s))

    sys.stdout.write("\n".join(out))

solve()