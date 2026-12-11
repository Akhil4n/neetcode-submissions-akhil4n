class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        # could do union find, aggregate into a group
        # or, jut find the edges and run a bfs to see if all other nodes reachable
        # can use math.gcd
        adjList = defaultdict(list)
        for i in range(len(nums)):
            num1 = nums[i]
            for j in range(i + 1, len(nums)):
                num2 = nums[j]
                if math.gcd(num1, num2) > 1:
                    adjList[i].append(j)
                    adjList[j].append(i)
        
        q = deque()
        q.append(0)
        seen = set()
        seen.add(0)
        while q:
            curr = q.popleft()
            for nei in adjList[curr]:
                if nei not in seen:
                    seen.add(nei)
                    q.append(nei)
        return len(seen) == len(nums)
