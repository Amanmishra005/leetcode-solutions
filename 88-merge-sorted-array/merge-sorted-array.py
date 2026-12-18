class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        list3 = nums1[:m] + nums2
        list3.sort()
        nums1[:] = list3
        """
        Do not return anything, modify nums1 in-place instead.
        """
        