class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        a = sum(nums)
        
        l = len(nums) + 1
        arr = range(l)
        b = sum(arr)

        return b - a