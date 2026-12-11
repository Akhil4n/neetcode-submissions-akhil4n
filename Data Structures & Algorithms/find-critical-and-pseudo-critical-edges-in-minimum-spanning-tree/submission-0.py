class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        adjList = defaultdict(list) # holds (w, node, idx) entries
        for i in range(len(edges)):
            a, b, w = edges[i]
            adjList[a].append((w, b, i))
            adjList[b].append((w, a, i))
        
        def prims(skip=-1, force=-1):
            res = 0
            count = 0
            heap = []
            seen = set()
            if force != -1:
                a, b, w = edges[force]
                res += w
                count += 1
                seen.add(a)
                seen.add(b)
                for elem in (a, b):
                    for weight, node, idx in adjList[elem]:
                        if node not in seen and idx != skip:
                            heapq.heappush(heap, (weight, node, idx))
            else:
                seen.add(0)
                for weight, node, idx in adjList[0]:
                    if idx != skip:
                        heapq.heappush(heap, (weight, node, idx))
            
            while heap:
                cw, cn, idx = heapq.heappop(heap)
                if cn in seen:
                    continue
                seen.add(cn)
                res += cw
                count += 1
                for weight, node, idx in adjList[cn]:
                    if node not in seen and idx != skip:
                        heapq.heappush(heap, (weight, node, idx))
            return res if count == n - 1 else float('inf')

        base = prims()
        res = [[], []]
        for i in range(len(edges)):
            if prims(skip=i) > base:
                res[0].append(i)
            elif prims(force=i) == base:
                res[1].append(i)
        return res








