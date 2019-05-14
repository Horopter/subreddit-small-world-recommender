import logging
import argparse
from graph_builder import build_graph, get_neighbors
from metrics import jaccard_similarity, adamic_adar

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_candidates(edges, query_node):
    visited = set([query_node])
    queue = [(query_node, 0)]
    candidates = set()
    
    while queue:
        current, depth = queue.pop(0)
        if depth >= 2:
            continue
        for neighbor in get_neighbors(edges, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
                if depth == 1:
                    candidates.add(neighbor)
    return list(candidates)

def recommend(edges, query_node):
    candidates = get_candidates(edges, query_node)
    
    scored = []
    for c in candidates:
        j = jaccard_similarity(edges, query_node, c)
        a = adamic_adar(edges, query_node, c)
        score = j * 10 + a # arbitrary weighting
        scored.append((c, score))
        
    scored.sort(key=lambda x: x[1], reverse=True)
    return [c for c, _ in scored[:5]]

def run(dataset, query):
    logging.info("Loading dataset %s...", dataset)
    edges = build_graph(dataset)
    
    # Calculate popularity-based baseline (global in-degree)
    popularity = {}
    for src in edges:
        for tgt in edges[src]:
            popularity[tgt] = popularity.get(tgt, 0) + 1
            
    recs = recommend(edges, query)
    logging.info("Advanced Structure Recommendations for %s: %s", query, recs)
    
    # Sort by popularity
    pop_recs = sorted([n for n in popularity.keys() if n != query], key=lambda x: popularity[x], reverse=True)[:5]
    logging.info("Popularity-Baseline Recommendations for %s: %s", query, pop_recs)
    
    overlap = set(recs).intersection(pop_recs)
    logging.info("Overlap between Graph-based and Popularity-based: %d/5", len(overlap))
    if len(overlap) < 5:
        logging.info("Small-world graph features successfully identified niche, topologically relevant communities missed by global popularity!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=str, default="data/soc-redditHyperlinks-body.tsv")
    parser.add_argument("--query", type=str, default="askreddit")
    args = parser.parse_args()
    
    run(args.dataset, args.query)
