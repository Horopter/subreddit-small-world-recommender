import math
from graph_builder import get_neighbors

def jaccard_similarity(edges, u, v):
    n_u = set(get_neighbors(edges, u))
    n_v = set(get_neighbors(edges, v))
    if not n_u and not n_v:
        return 0
    return len(n_u.intersection(n_v)) / len(n_u.union(n_v))

def adamic_adar(edges, u, v):
    n_u = set(get_neighbors(edges, u))
    n_v = set(get_neighbors(edges, v))
    common = n_u.intersection(n_v)
    score = 0
    for w in common:
        degree = len(get_neighbors(edges, w))
        if degree > 1:
            score += 1 / math.log(degree)
    return score
