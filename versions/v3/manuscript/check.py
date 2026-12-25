"""Check the upper-bound constructions for complete multipartite graphs."""
from itertools import combinations, product
from collections import defaultdict

def partitions(n, cap):
    if not n:
        yield ()
    for k in range(min(n, cap), 0, -1):
        for tail in partitions(n-k, k):
            yield (k,) + tail

def test(parts):
    vertices = [(i,j) for i,size in enumerate(parts) for j in range(size)]
    edges = {frozenset((x,y)) for x,y in combinations(vertices,2) if x[0]!=y[0]}
    count = len(edges)
    labels = defaultdict(frozenset)
    used = set()
    def meet(x,y,a,b):
        edges.remove(frozenset((x,y)))
        assert a!=b and labels[a]<={x} and labels[b]<={y}
        used.update((a[0],b[0]))
        labels[a] = labels[a] | {x}
        labels[b] = labels[b] | {y}
        if a[0]!=b[0]:
            c,d = (a[0],1-a[1]), (b[0],1-b[1])
            labels[c] = labels[d] = labels[c] | labels[d]
    def internal(v):
        for x,y in combinations(v,2):
            if x[0]!=y[0]:
                meet(x,y,(x,0),(y,0))
    m = parts[0]
    if parts[:2]==(2,2):
        a,h,c,k,*r = vertices
        internal(r+[a,c])
        meet(a,k,(a,0),(a,1))
        meet(c,h,(c,0),(c,1))
        meet(k,h,(a,1),(c,1))
        for x in r:
            meet(x,k,(x,0),(a,1))
            meet(x,h,(x,0),(c,1))
        saving = 2
    else:
        p,w = vertices[:m],vertices[m:]
        pairs = list(zip(p[::2],p[1::2]))
        internal(w)
        for x,(u,v) in product(w,pairs):
            meet(x,u,(x,0),(u,0))
        if m%2:
            for x in w:
                meet(x,p[-1],(x,0),(x,1))
        for x,(u,v) in product(w,pairs):
            meet(x,v,(x,0),(u,1))
        saving = (m+1)//2
    assert not edges and len(used)==len(vertices)-saving
    return count

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    counts = [test(p) for n in range(2,17) for p in partitions(n,n) if len(p)>=2]
    print(f"{len(counts)} multipartite graphs of orders 2 through 16, {sum(counts)} clean handshakes, exact coverage and costs.")
