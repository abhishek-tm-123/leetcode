class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        left = 0
        right = len(nums)-1
        
        while left < right:
            if nums[left] == val:
                nums[left],nums[right] = nums[right],nums[left]
                right-=1
            else:
                left+=1
                
        return left+1
                
    def removeElement1(self,nums:list[int],val:int)->int:
        left=0
        right=len(nums)-1
        while left<right:
            if nums[left] == val:
                nums[left],nums[right] = nums[right],nums[left]
                right-=1
            else:
                left+=1
                
        return left+1
sol = Solution()
print(sol.removeElement1(nums=[3,2,2,3],val=3))
