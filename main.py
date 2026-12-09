import os
from heapq import heappush, heappop

def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(inp + "/" + name, "rb") as f:
        data = list(map(int, f.read().split()))
    n, m, q = data[0], data[1], data[2]
    # edge encoded as one int: v<<40 | w  (w <= 1e12 < 2^40)
    adj = [[] for _ in range(n)]
    it = iter(data[3:3 + 3 * m])
    for u, v, w in zip(it, it, it):
        if u != v:
            adj[u].append((v << 40) | w)
    i = 3 + 3 * m
    ans = [-1] * q
    groups = {}
    it = iter(data[i:])
    for qi, (s, t) in enumerate(zip(it, it)):
        if s == t:
            ans[qi] = 0
        else:
            g = groups.get(s)
            if g is None:
                groups[s] = [(t, qi)]
            else:
                g.append((t, qi))
    MASK = (1 << 40) - 1
    # heap entry is one int: d<<15 | u  (n <= 25000 < 2^15)
    push = heappush; pop = heappop
    # many sources on a big-ish node set: dict dist avoids [INF]*n per source
    if len(groups) * n > 400000:
        for s, qs in groups.items():
            targets = {t for t, _ in qs}
            left = len(targets)
            dist = {s: 0}
            get = dist.get
            heap = [s]
            while heap:
                e0 = pop(heap); d = e0 >> 15; u = e0 & 32767
                if d != get(u):
                    continue
                if u in targets:
                    targets.discard(u)
                    left -= 1
                    if not left:
                        break
                for e in adj[u]:
                    v = e >> 40
                    nd = d + (e & MASK)
                    if nd < get(v, 1 << 62):
                        dist[v] = nd
                        push(heap, (nd << 15) | v)
            for t, qi in qs:
                dv = get(t)
                if dv is not None:
                    ans[qi] = dv
    else:
        INF = 1 << 62
        for s, qs in groups.items():
            targets = {t for t, _ in qs}
            left = len(targets)
            dist = [INF] * n
            dist[s] = 0
            heap = [s]
            while heap:
                e0 = pop(heap); d = e0 >> 15; u = e0 & 32767
                if d != dist[u]:
                    continue
                if u in targets:
                    targets.discard(u)
                    left -= 1
                    if not left:
                        break
                for e in adj[u]:
                    v = e >> 40
                    nd = d + (e & MASK)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 15) | v)
            for t, qi in qs:
                dv = dist[t]
                if dv != INF:
                    ans[qi] = dv
    text = "\n".join(map(str, ans)) + "\n"
    try:
        with open(out + "/" + name[:-3] + ".out", "w") as f:
            f.write(text)
    except FileNotFoundError:
        os.makedirs(out, exist_ok=True)
        with open(out + "/" + name[:-3] + ".out", "w") as f:
            f.write(text)

main()
