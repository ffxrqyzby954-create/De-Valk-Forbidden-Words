"""All binary edge tables through four labels. Standard Python 3."""
from itertools import product
from collections import Counter

if not __debug__:
    raise ValueError('Enable assertions by running without -O.')


def shortest(adj):
    # Bit i in row j means the edge j -> i is one.
    full = (1 << len(adj)) - 1
    images = [(0,0)]
    for row in adj:
        images += [((full ^ row) | a,row | b) for a,b in images]
    seen = {full}
    layer = {'':full}
    while layer:
        layer = {w+str(b):v for w,u in layer.items()
                 for b,v in enumerate(images[u]) if v not in seen}
        if 0 in layer.values():
            return sorted(w for w,v in layer.items() if not v)
        seen.update(layer.values())
    return []


def check(adj):
    n = len(adj)
    for w in shortest(adj):
        rows = adj
        if w[0]=='0':
            w = w.translate(str.maketrans('01','10'))
            rows = [((1<<n)-1)^r for r in adj]
        if '0' not in w:
            assert len(w)<=n
            yield 'constant'
            continue
        k = len(w)//2
        if w == '10'*k+'1':
            order = sorted(set(rows),key=int.bit_count,reverse=True)
            assert len(order)==k+1
            labels = [order.index(r)+1 for r in rows]
            for a,x in enumerate(labels):
                for b,y in enumerate(labels):
                    assert ((rows[a]>>b)&1)==(x+y<=k+1)
            yield 'alternating'
        else:
            assert w=='1'*k+'0'+'1'*k
            yield 'single zero'


counts = Counter()
tables = 0
for n in range(1,5):
    for adj in product(range(1<<n),repeat=n):
        counts.update(check(adj))
        tables += 1
print('All',tables,'tables passed. Shortest words by type:',dict(counts))
for n in range(1,14):
    descent = [(1<<i)-1 for i in range(n)]
    assert shortest(descent) == ['1'*n]
    assert shortest(descent+[1<<n]) == ['1'*n+'0'+'1'*n]
    assert shortest(descent[::-1]) == ['10'*(n-1)+'1']
print('All 39 constructions passed.')
