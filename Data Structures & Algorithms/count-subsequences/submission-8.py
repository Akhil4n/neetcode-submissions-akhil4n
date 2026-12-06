class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # state, s_idx and t_idx. if schar == tchar, advance both idxs, else advance only s
        # match, dp[si][ti] = dp[si + 1][ti + 1] + dp[si + 1][ti]
        # no match, dp[si][ti] = dp[si + 1][ti]
        # bc, if ti >= len(t), new one found so it = 1
        sl, tl = len(s), len(t)
        cache = {}
        def dfs(s_idx, t_idx):
            if t_idx >= tl:
                return 1
            if s_idx >= sl or sl - s_idx < tl - t_idx:
                return 0
            if (s_idx, t_idx) in cache:
                return cache[(s_idx, t_idx)]
            schar, tchar = s[s_idx], t[t_idx]
            res = 0
            if schar == tchar:
                res += dfs(s_idx + 1, t_idx + 1)
            res += dfs(s_idx + 1, t_idx)
            cache[(s_idx, t_idx)] = res
            return res
        return dfs(0, 0)
            
                