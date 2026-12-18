class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r_q, d_q = deque(), deque()
        n = len(senate)
        for i, c in enumerate(senate):
            if c == "R":
                r_q.append(i)
            else:
                d_q.append(i)
        while r_q and d_q:
            # add it back + len(senate)
            if r_q[0] < d_q[0]:
                curr = r_q.popleft()
                d_q.popleft()
                r_q.append(curr + n)
            else:
                curr = d_q.popleft()
                r_q.popleft()
                d_q.append(curr + n)
        return "Radiant" if r_q else "Dire"



