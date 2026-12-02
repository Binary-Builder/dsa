from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        # Find the root parent of a node using path compression
        def find_root(node: int) -> int:
            if parent[node] != node:
                # Path compression: directly connect node to its root
                parent[node] = find_root(parent[node])
            return parent[node]
      
        n = len(s)
        # Initialize parent array where each node is its own parent
        parent = list(range(n))
      
        # Union operation: connect all indices that can be swapped
        for index_a, index_b in pairs:
            # Union by connecting roots of both indices
            parent[find_root(index_a)] = find_root(index_b)
      
        # Group characters by their connected component (root parent)
        component_chars = defaultdict(list)
        for index, char in enumerate(s):
            root = find_root(index)
            component_chars[root].append(char)
      
        # Sort characters in each component in descending order
        # This allows us to pop from the end (smallest character) efficiently
        for root in component_chars.keys():
            component_chars[root].sort(reverse=True)
      
        # Build result by taking smallest available character from each component
        result = []
        for index in range(n):
            root = find_root(index)
            # Pop the smallest character (last element after reverse sort)
            result.append(component_chars[root].pop())
      
        return "".join(result)
""