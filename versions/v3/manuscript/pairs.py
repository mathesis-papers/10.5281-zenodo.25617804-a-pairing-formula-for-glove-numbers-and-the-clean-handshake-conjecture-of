"""Finite checks for the pairing formula. Python 3.9+, standard library."""
from collections import defaultdict
from itertools import combinations, permutations, product

def edge(x, y):
    return tuple(sorted((x, y)))

def families(order, p, q):
    a = order[:p]
    b = order[p:2*p]
    c = order[2*p:2*p+q]
    z = order[2*p+q:2*p+2*q]
    u = order[2*p+2*q:]
    return a, b, c, z, u

def allowed(groups, edges, enforce=True):
    a, b, c, z, u = groups
    return (all(edge(x,y) not in edges for i,x in enumerate(a)
                for h,y in enumerate(b) if i != h)
            and all(edge(x,y) not in edges for x,mate in zip(z,c)
                    for y in a+b+c+z if y not in (x,mate))
            and (not enforce or all(sum(edge(x,y) in edges for y in z) <= 1 for x in u)))

def simulate(groups, edges):
    a, b, c, z, u = groups
    todo = set(edges)
    side = defaultdict(set)
    used = set()
    def move(x, y, left, right):
        if edge(x,y) not in edges:
            return
        todo.remove(edge(x,y))
        assert left != right and side[left] <= {x} and side[right] <= {y}
        side[left].add(x)
        side[right].add(y)
        used.update((left[0], right[0]))
        if left[0] != right[0]:
            s, t = (left[0], 1-left[1]), (right[0], 1-right[1])
            shared = side[s] | side[t]
            side[s], side[t] = shared, shared.copy()
    for x,y in combinations(a+c+u,2):
        move(x,y,(x,0),(y,0))
    for x,y in zip(a+c,b+z):
        move(x,y,(x,0),(x,1))
    for x,y in product(u,z):
        move(x,y,(x,0),(x,1))
    glove = dict(zip(b,a))
    for x,y in combinations(b,2):
        move(x,y,(glove[x],1),(glove[y],1))
    for x,y in product(b,c+u):
        move(x,y,(glove[x],1),(y,0))
    assert not todo and len(used) <= len(a+c+u)
    return len(used)

def templates():
    # Up to relabelling, take all allowed edges for each assignment
    # of an optional z-neighbour to each unpaired vertex.
    for n in range(2,8):
        order = tuple(range(n))
        for t in range(n//2+1):
            for q in range(t+1):
                groups = families(order,t-q,q)
                a,b,c,z,u = groups
                base = {e for e in combinations(order,2)
                        if allowed(groups,{e}) and not (e[0] in z and e[1] in u)}
                for choices in product(z+(None,),repeat=len(u)):
                    edges = base | {edge(x,y) for x,y in zip(u,choices) if y is not None}
                    assert allowed(groups,edges)
                    simulate(groups,edges)
                    yield len(edges)

def example():
    # a,b,c1,c2,v,z1,z2 in that order
    edges = {(0,1),(0,2),(0,3),(1,2),(1,3),(2,4),(3,4),
             (2,5),(4,5),(3,6),(4,6)}
    for t in (3,2):
        counts = [0,0]
        for order in permutations(range(7)):
            for p in range(t+1):
                groups = families(order,p,t-p)
                if allowed(groups,edges,False):
                    counts[0] += 1
                    if allowed(groups,edges):
                        counts[1] += 1
                        assert simulate(groups,edges) == 5
        print(t, "pairs, ordered choices before and after condition 3:", *counts)
        assert counts[0] and bool(counts[1]) == (t==2)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    sizes = list(templates())
    print(len(sizes), "templates,", sum(sizes), "clean handshakes")
    example()
