class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        m = float('inf')
        summ = 0
        for r in range(len(nums)):
            summ += nums[r]

            while summ >= target:
                m = min(m, r-l+1)
                summ -= nums[l]
                l += 1
        return m if m != float('inf') else 0
                

            
