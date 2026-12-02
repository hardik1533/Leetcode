class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[py] = px
        
        # Build connected components
        for a, b in pairs:
            union(a, b)
        
        # Group indices by root
        groups = {}
        for i in range(n):
            root = find(i)
            groups.setdefault(root, []).append(i)
        
        res = list(s)
        
        # Sort characters within each component
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            indices.sort()
            
            for idx, ch in zip(indices, chars):
                res[idx] = ch
        
        return "".join(res)