class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        left = 0
        right = len(nums)-1
        result = [0]*len(nums)
        pos = len(nums)-1
        while left <= right:
            if abs(nums[left])<abs(nums[right]):
                result[pos]=nums[right]**2
                right-=1
            else:
                result[pos]=nums[left]**2
                left+=1
            pos-=1
        return result
    
    def sortedSquares1(self,nums:list[int])->list[int]:
        left = 0
        right = len(nums)-1
        res = [0]*len(nums)
        pos = len(nums)-1
        while left<=right:
            if abs(nums[left]) < abs(nums[right]):
                res[pos] = nums[right]**2
                right-=1
            else:
                res[pos] = nums[left]**2
                left+=1
            pos-=1
        return res
            
        
        
sol = Solution()
result = sol.sortedSquares1([5,4,2,3,4])
print(result)