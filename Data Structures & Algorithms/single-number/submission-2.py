class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        x={}
        for i in nums:
            if i in x:
                x[i] += 1
            else:
                x[i] = 1
        

        for i in x:
            if x[i] == 1:
                return i