class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        total=0
        res=float('inf')
        for right in range(len(nums)):
            total+=nums[right]
            while total>=target:
                res = min(res,right-left+1)
                total-=nums[left]
                left+=1
                
        return 0 if res==float('inf') else res
    
    def minsubarraylen(self,target:int,nums:list[int]) -> int:
        left = 0
        min_len = float('inf')
        total = 0
        
        for right in range(len(nums)):
            total=total+nums[right]
            while total>=target:
                min_len = min(min_len,right - left +1)
                total = total - nums[left]
                left = left+1
        return 0 if min_len == float('inf') else min_len

    def minsubarraylen1(self,target:int,nums:list[int])->int:
        left=0
        total=0
        min_len = float('inf')
        
        for right in range(len(nums)):
            total += nums[right]
            while total>=target:
                min_len=min(min_len,right-left+1)
                total -= nums[left]
                left+=1
        return 0 if min_len == float('inf') else min_len
sol = Solution()
print(sol.minsubarraylen1(target = 7, nums = [2,8,1,2,2,3]))