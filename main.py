import os


def solve():
    name = next(f for f in os.listdir('/input') if f.endswith('.in'))
    with open('/input/' + name, 'rb') as f:
        t = f.read().split()
    n = int(t[0])
    m = int(t[1])

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        edges = sorted([(w << 32) | (u << 16) | v
                        for w, u, v in zip(map(int, t[4::3]),
                                           map(int, t[2::3]),
                                           map(int, t[3::3]))])
        del t
        parent = [-1] * n
        total = 0
        used = 0
        need = n - 1
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            while parent[u] >= 0:
                p = parent[u]
                if parent[p] >= 0:
                    parent[u] = parent[p]
                u = p
            while parent[v] >= 0:
                p = parent[v]
                if parent[p] >= 0:
                    parent[v] = parent[p]
                v = p
            if u == v:
                continue
            if parent[u] > parent[v]:
                u, v = v, u
            parent[u] += parent[v]
            parent[v] = u
            total += e >> 32
            used += 1
            if used == need:
                break
        ans = total if used == need else -1

    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(str(ans) + '\n')


solve()
