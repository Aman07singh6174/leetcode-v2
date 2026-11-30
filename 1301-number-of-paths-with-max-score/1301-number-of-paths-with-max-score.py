
from typing import List

class Solution:
    def pathsWithMaxScore(self, board: List[str]) -> List[int]:

        MOD = 10**9 + 7
        n = len(board)

        dp = [[(-1, 0) for _ in range(n + 1)] for _ in range(n + 1)]

        dp[n - 1][n - 1] = (0, 1)

        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                if board[i][j] == 'X':
                    continue

                if i == n - 1 and j == n - 1:
                    continue

                best = -1
                ways = 0

                for ni, nj in [(i + 1, j), (i, j + 1), (i + 1, j + 1)]:

                    if ni < n and nj < n:

                        score, count = dp[ni][nj]

                        if score > best:
                            best = score
                            ways = count

                        elif score == best and score != -1:
                            ways = (ways + count) % MOD

                if best == -1:
                    continue

                value = 0 if board[i][j] in ('E', 'S') else int(board[i][j])

                dp[i][j] = (best + value, ways % MOD)

        result = dp[0][0]

        if result[0] == -1:
            return [0, 0]

        return [result[0], result[1]]
