import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_graph(filepath):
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
    # Optimized to O(1) using adjacency dict!
    return edges.get(node, [])

def recommend(edges, query_node):
    logging.info("Starting BFS recommendation for %s", query_node)
    
    # Fix memory explosion and infinite loops with a visited set and depth constraint
    visited = set([query_node])
    queue = [(query_node, 0)]
    recs = set()
    
    while queue:
        current, depth = queue.pop(0)
        
        if depth >= 2:
            continue
            
        for neighbor in get_neighbors(edges, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
                if depth == 1:
                    # Collect 2nd degree connections
                    recs.add(neighbor)
                    
    return list(recs)[:5]

if __name__ == "__main__":
    logging.info("Loading Reddit body dataset...")
    edges = load_graph('data/soc-redditHyperlinks-body.tsv')
    logging.info("Graph loaded with %d edges.", len(edges))
    
    recs = recommend(edges, 'askreddit')
    logging.info("Recommendations: %s", recs)
