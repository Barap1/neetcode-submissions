class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for index, val in enumerate(nums):
            if index > 0 and val == nums[index - 1]:
                continue
            
            l = index + 1
            r = len(nums) - 1

            while l < r:
                tot = val + nums[l] + nums[r]

                if tot < 0:
                    l += 1
                elif tot > 0:
                    r -= 1
                else:
                    res.append([val, nums[l], nums[r]])
                    l += 1
                    
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return res
