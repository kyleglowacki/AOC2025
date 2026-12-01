from aocd import get_data
import math
import ast
import itertools
from collections import defaultdict
from functools import lru_cache

raw_data = get_data(day=11, year=2025)
lines = raw_data.split('\n')

graph = defaultdict(list)

for line in lines:
    left, right = line.split(":")
    device = left.strip()
    outputs = right.strip().split()
    graph[device] = outputs

    
@lru_cache(maxsize=None)
def count_paths(node):
    if node == "out":
        return 1  # Found one valid path

    total = 0
    for nxt in graph.get(node, []):
        total += count_paths(nxt)

    return total

answer = count_paths("you")
print(answer)



@lru_cache(maxsize=None)
def count_paths_p2(node, seen_dac, seen_fft):
    # Update flags if we arrive at dac or fft
    if node == "dac":
        seen_dac = True
    if node == "fft":
        seen_fft = True

    # If we reached the end, only count if both were seen
    if node == "out":
        return 1 if (seen_dac and seen_fft) else 0

    total = 0
    for nxt in graph.get(node, []):
        total += count_paths_p2(nxt, seen_dac, seen_fft)

    return total


answer = count_paths_p2("svr", False, False)
print(answer)
