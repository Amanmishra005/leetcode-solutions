class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        n = len(prices)
        result = []

        for i in range(n):
            for j in range(i + 1, n):
                if prices[i] >= prices[j]:
                    result.append(prices[i] - prices[j])
                    break
            else:
                result.append(prices[i])

        return result