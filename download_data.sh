#!/bin/bash
set -e

mkdir -p data
echo "Downloading SNAP Reddit Hyperlinks (Body)..."
curl -s https://snap.stanford.edu/data/soc-redditHyperlinks-body.tsv > data/soc-redditHyperlinks-body.tsv
echo "Downloaded body dataset."

echo "Downloading SNAP Reddit Hyperlinks (Title)..."
curl -s https://snap.stanford.edu/data/soc-redditHyperlinks-title.tsv > data/soc-redditHyperlinks-title.tsv
echo "Downloaded title dataset."
