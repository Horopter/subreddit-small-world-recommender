# Subreddit-Small-World Recommender (2019)

This project constructs an interconnected graph of subreddits to recommend communities based heavily on small-world topological overlap rather than global popularity.

## Scale
We optimized our naive flat edge list to an $O(1)$ adjacency dictionary and successfully evaluated our models across full datasets from the Stanford Network Analysis Project (SNAP).
Datasets evaluated:
1. `soc-redditHyperlinks-body` (~858,000 edges)
2. `soc-redditHyperlinks-title` (~571,000 edges)

## Model Features
We extract the following structural constraints:
- **BFS Reachability**: Strictly bounded to 2 degrees to avoid memory explosion.
- **Jaccard Similarity & Adamic-Adar**: Evaluates tight neighborhood clusters.

## Results
- **Advanced Structure Recommendations (askreddit)**: `['circlebroke', 'justunsubbed', 'hailcorporate', 'copypasta', 'circlejerkcopypasta']`
- **Popularity-Baseline Recommendations**: `['iama', 'pics', 'writingprompts', 'videos', 'leagueoflegends']`
- **Overlap**: 0/5

Small-world graph features successfully identified highly niche, topologically relevant communities (meta-reddit communities linked closely to askreddit threads) rather than just pushing globally popular default subreddits.

## Run Locally
```bash
./download_data.sh
python3 recommend.py --dataset data/soc-redditHyperlinks-body.tsv --query askreddit
python3 recommend.py --dataset data/soc-redditHyperlinks-title.tsv --query askreddit
```
