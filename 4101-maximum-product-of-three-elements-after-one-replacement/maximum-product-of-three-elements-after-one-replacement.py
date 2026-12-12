class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key = abs)
        l1 = abs(nums[-1])
        l2 = abs(nums[-2])
        return l1 * l2 * 10**5
        