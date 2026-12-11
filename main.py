# Kruskal MST solver for the make.fun Minimum Spanning Tree Blitz.
# One graph per run: /input/<id>.in in, /output/<id>.out out.
# Stdlib only; weights up to 2**62 - 1, totals past 2**63, exact ints.
from os import listdir


def run():
    fname = next(f for f in listdir("/input") if f[-3:] == ".in")
    toks = open("/input/" + fname, "rb").read().split()
    verts = int(toks[0])
    nedges = int(toks[1])
    if verts == 1:
        answer = 0
    elif nedges < verts - 1:
        answer = -1
    else:
        packed = sorted([(w << 32) + (u << 16) + v for w, u, v in zip(map(int, toks[4::3]), map(int, toks[2::3]), map(int, toks[3::3]))])
        # raw tokens are done: drop them before the union-find pass
        del toks
        par = [-1] * verts
        tot = 0
        cnt = 0
        target = verts - 1
        for e in packed:
            a = (e >> 16) & 65535
            b = e & 65535
            while par[a] >= 0:
                nxt = par[a]
                if par[nxt] >= 0:
                    par[a] = par[nxt]
                a = nxt
            while par[b] >= 0:
                nxt = par[b]
                if par[nxt] >= 0:
                    par[b] = par[nxt]
                b = nxt
            if a == b:
                continue
            if par[a] > par[b]:
                a, b = b, a
            par[a] += par[b]
            par[b] = a
            tot += e >> 32
            cnt += 1
            if cnt == target:
                break
        answer = tot if cnt == target else -1
    out = open("/output/" + fname[:-3] + ".out", "w")
    out.write(str(answer) + "\n")
    out.close()


run()
