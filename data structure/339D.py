import sys

def solve():
    nums = map(int, sys.stdin.buffer.read().split())
    n, m = next(nums), next(nums)

    size = 1 << n
    t = [0] * size + [next(nums) for _ in range(size)]

    for h in range(1, n + 1):
        start = size >> h

        for i in range(start, 2 * start):
            j = 2 * i
            t[i] = t[j] | t[j+1] if h & 1 else t[j] ^ t[j+1]

    out = []

    for _ in range(m):
        i = size - 1 + next(nums)
        x = next(nums)

        while i > 1 and t[i] != x:
            t[i] = x
            x |= t[i ^ 1]
            i >>= 1

            if i == 1 or t[i] == x:
                break

            t[i] = x
            x ^= t[i ^ 1]
            i >>= 1

        if i == 1:
            t[1] = x

        out.append(str(t[1]))

    sys.stdout.write("\n".join(out))

solve()