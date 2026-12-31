class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        d, d[1] = [1] * n, 2
        for i in range(2, n):
            d[i] = d[i - 1] + d[i - 2]
        return d[n - 1]