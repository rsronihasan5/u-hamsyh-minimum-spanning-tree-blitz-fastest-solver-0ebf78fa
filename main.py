import os
from operator import itemgetter

def main():
    names = os.listdir('/input')
    fname = names[0]
    for name in names:
        if name.endswith('.in'):
            fname = name
            break
    with open('/input/' + fname, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        it = iter(nums)
        next(it); next(it)
        edges = list(zip(it, it, it))  # (u, v, w) triples
        edges.sort(key=itemgetter(2))
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
            if u == v:
                continue
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs('/output', exist_ok=True)
    out = fname.rsplit('.', 1)[0] + '.out'
    with open('/output/' + out, 'w') as f:
        f.write(str(ans))
        f.write('\n')

main()
