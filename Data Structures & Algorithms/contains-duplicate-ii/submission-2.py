class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        x = set()

        for i in range(len(nums)):
            if nums[i] in x:
                return True
            x.add(nums[i])

            if len(x) > k:
                x.remove(nums[i-k])
        return False