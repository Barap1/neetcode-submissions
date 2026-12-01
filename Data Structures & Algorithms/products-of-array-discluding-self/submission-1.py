class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zc = 0
        x = 1
        for i in nums:
            if i != 0:
                x *= i
            else:
                zc+=1
        
        res = []
        for i in nums:
            if (zc==1 and i!=0) or (zc>1):
                res.append(0)
            elif (zc==1 and i==0):
                res.append(x)

            else:
                res.append((int)(x/i))

        return res