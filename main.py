import os

get = os.getenv
inp = get('MAKEFUN_INPUT_DIR', '/input')
outd = get('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(inp)[0]
with open(inp + '/' + name, 'rb') as fh:
    nums = list(map(int, fh.read().split()))
n, m = nums[:2]
# Edge packed in one int: weight high, endpoints (< 2**16) low, so the
# Kruskal sort compares plain ints.
edges = [w << 32 | u << 16 | v
         for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3]) if u != v]
del nums
edges.sort()
parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1
for e in edges:
    u = e >> 16 & 65535
    v = e & 65535
    ru = parent[u]
    if ru != u:
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        parent[u] = ru
    else:
        ru = u
    rv = parent[v]
    if rv != v:
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        parent[v] = rv
    else:
        rv = v
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += e >> 32
        taken += 1
        if taken == need:
            break
ans = str(total) if taken == need else '-1'
out = outd + '/' + name[:-2] + 'out'
try:
    os.makedirs(outd, exist_ok=True)
except OSError:
    pass
with open(out, 'w') as fh:
    fh.write(ans)
try:
    os.chmod(out, 0o644)
except OSError:
    pass
