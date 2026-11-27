class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [1]*len(nums)
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
            
        postfix =1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            postfix *= nums[i]
        print(res)
    
    def productExceptSelf1(self,nums:list[int]) -> list[int]:
        res = [1]*len(nums)
        
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix = prefix*nums[i]
        postfix = 1
        for i in range(len(nums)-1,-1,-1):
            res[i]*=postfix
            postfix *= nums[i]
        return res
        
    def productExceptSelf2(self,nums:list[int])->list[int]:
        res=[1]*len(nums)
        prefix=1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
            
        postfix=1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            postfix *= nums[i]
            
        return res
sol = Solution()
print(sol.productExceptSelf2([1,2,3,4]))