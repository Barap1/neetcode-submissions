class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        mini = float('inf')
        tot = 0

        for r in range(len(nums)):
            tot += nums[r]

            while tot >= target:
                mini = min(mini, r-l+1)
                tot -= nums[l]
                l+=1
        return (0 if mini == float('inf') else mini)
