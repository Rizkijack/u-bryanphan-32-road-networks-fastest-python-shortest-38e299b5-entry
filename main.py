import os
import heapq


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = next(n for n in os.listdir(indir) if n.endswith('.in'))
    with open(os.path.join(indir, name), 'rb') as f:
        data = f.read()

    nums = map(int, data.split())
    nxt = nums.__next__

    heappush = heapq.heappush
    heappop = heapq.heappop
    heapify = heapq.heapify
    SHIFT = 13
    MASK = 8191
    BIG = 1 << 62

    t = nxt()
    out = []
    for _ in range(t):
        n = nxt()
        m = nxt()
        s = nxt()
        hubs = [nxt() for _ in range(s)]

        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nxt()
            v = nxt()
            w = nxt()
            adj[u].append((w << SHIFT) | v)

        dist = [BIG] * n
        heap = []
        for hub in hubs:
            dist[hub] = 0
            heap.append(hub)
        heapify(heap)

        while heap:
            e = heappop(heap)
            u = e & MASK
            d = e >> SHIFT
            if d != dist[u]:
                continue
            for p in adj[u]:
                v = p & MASK
                nd = d + (p >> SHIFT)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << SHIFT) | v)

        cnt = 0
        total = 0
        for dv in dist:
            if dv < BIG:
                cnt += 1
                total += dv
        out.append(str(cnt) + ' ' + str(total))

    stem = name.rsplit('.', 1)[0]
    with open(os.path.join(outdir, stem + '.out'), 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
