import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_graph(filepath):
    edges = []
    with open(filepath, 'r') as f:
        next(f) # skip header
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) > 1:
                edges.append((parts[0], parts[1]))
    return edges

def get_neighbors(edges, node):
    # This is O(E)! Terribly slow for 1 million edges
    neighbors = []
    for u, v in edges:
        if u == node:
            neighbors.append(v)
    return neighbors

def recommend(edges, query_node):
    logging.info("Starting naive recommendation for %s", query_node)
    neighbors = get_neighbors(edges, query_node)
    
    # Just recommend neighbors of neighbors naively
    recs = []
    for n in neighbors:
        for nn in get_neighbors(edges, n):
            if nn != query_node:
                recs.append(nn)
    return list(set(recs))[:5]

if __name__ == "__main__":
    logging.info("Loading Reddit body dataset...")
    edges = load_graph('data/soc-redditHyperlinks-body.tsv')
    logging.info("Graph loaded with %d edges.", len(edges))
    
    recs = recommend(edges, 'askreddit')
    logging.info("Recommendations: %s", recs)
