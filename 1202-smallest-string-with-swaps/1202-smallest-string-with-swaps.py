class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        if len(pairs) == 0:
            return s
        adj = defaultdict(list)
        for u, v in pairs:
            adj[u].append(v)
            adj[v].append(u)
        visit = [False] * len(s)

        def bfs(adj, u, visit):
            res = []
            queue = deque()
            queue.append(u)
            visit[u] = True
            while queue:
                u = queue.popleft()
                res.append(u)
                for v in adj[u]:
                    if not visit[v]:
                        visit[v] = True
                        queue.append(v)
            res.sort()
            return res

        ans = []
        for i in range(len(s)):
            if not visit[i]:
                ans.append(bfs(adj, i, visit))
        if len(ans) == 1:
            s = "".join(sorted(s))
            return s
        ans_s = []
        for items in ans:
            res = []
            for i in items:
                res.append(s[i])
            res.sort()
            ans_s.append(res)
        sol = [""] * len(s)
        for i in range(len(ans)):
            for j in range(len(ans[i])):
                sol[ans[i][j]] = ans_s[i][j]
        return "".join(sol)
