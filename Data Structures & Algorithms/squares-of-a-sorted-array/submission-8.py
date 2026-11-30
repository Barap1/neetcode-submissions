class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l = 0
        r = len(nums) - 1

        res = collections.deque()

        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                res.appendleft(nums[l]**2)
                l+=1
            else:
                res.appendleft(nums[r]**2)
                r-=1
        
        return list(res)
            