import logging

def build_graph(filepath):
    edges = {}
    with open(filepath, 'r') as f:
        next(f) # skip header
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) > 1:
                u, v = parts[0], parts[1]
                if u not in edges:
                    edges[u] = []
                edges[u].append(v)
    return edges

def get_neighbors(edges, node):
    return edges.get(node, [])
