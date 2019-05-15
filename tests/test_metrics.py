import pytest
from metrics import jaccard_similarity, adamic_adar

def test_jaccard_similarity():
    edges = {
        'A': ['B', 'C', 'D'],
        'E': ['B', 'C', 'F']
    }
    # Jaccard = intersect / union = len({B, C}) / len({B, C, D, F}) = 2 / 4 = 0.5
    assert jaccard_similarity(edges, 'A', 'E') == 0.5

def test_adamic_adar():
    edges = {
        'A': ['B', 'C'],
        'E': ['B', 'C'],
        'B': ['A', 'E'], # degree 2
        'C': ['A', 'E', 'X', 'Y'] # degree 4
    }
    import math
    expected = (1 / math.log(2)) + (1 / math.log(4))
    assert adamic_adar(edges, 'A', 'E') == expected
