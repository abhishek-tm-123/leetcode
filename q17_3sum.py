class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        n=len(nums)
        for i in range(n-2):
            if nums[i]>0:
                break
            
            if i>0 and nums[i] == nums[i-1]:
                continue    
            
            left = i+1
            right = n-1
            while left<right:
                three_sum = nums[i]+nums[left]+nums[right]
                if three_sum == 0:
                    result.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left] == nums[left-1] :
                        left+=1
                    while left<right and nums[right] == nums[right+1]:
                        right-=1
                elif three_sum>0:
                    right-=1
                else:
                    left+=1
        return result        
            
    def threesum2(self,nums:list[int])->list[list[int]]:
        nums.sort()
        n=len(nums)
        result =[]
        for i in range(n-2):
            if nums[i]>0:
                break
            
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            left = i+1
            right = n-1
            while left<right:
                three_sum = nums[i]+nums[left]+nums[right]
                
                if three_sum == 0:
                    result.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left] == nums[left-1]:
                        left+=1
                    while left<right and nums[right] == nums[right+1]:
                        right-=1
                elif three_sum > 0:
                    right-=1
                else:
                    left+=1
                    
        return result

    def threesum3(self,nums:list[int])->list[list[int]]:
        nums.sort()
        res=[]
        n=len(nums)
        for i in range(n-2):
            if nums[i]>0:break
            
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            left = i+1
            right = n-1
            
            while left<right:
                threeSum = nums[i]+nums[left]+nums[right]
                
                if threeSum == 0:
                    res.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left] == nums[left-1]:
                        left+=1
                    while left<right and nums[right] == nums[right+1]:
                        right-=1
                elif threeSum>0:
                    right-=1
                else:
                    left+=1
                    
        return res
                                
    def threesum4(self,nums:list[int])->list[list[int]]:
        nums.sort()
        n=len(nums)
        res=[]
        
        for i in range(n-2):
            if nums[i] > 0 :
                break
            
            if i>0 and nums[i]==nums[i-1]:
                continue
            
            left = i+1
            right = n-1
            
            
            while left<right:
                threesum = nums[i]+nums[left]+nums[right]
                if threesum == 0:
                    res.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left] == nums[left-1]:
                        left+=1
                    while left<right and nums[right] == nums[right+1]:
                        right-=1
                elif threesum < 0:
                    left+=1
                else:
                    right-=1
                    
        return res
                    

        
    
sol = Solution()
r = sol.threesum3(nums= [-4,-1,-1,0,1,2])
print(r)