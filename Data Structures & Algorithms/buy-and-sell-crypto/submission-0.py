class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = prices[0]
        m = 0
        for i in prices:
            mini = min(i,mini)
            m = max(m,i-mini)
        return m