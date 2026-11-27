def removeDuplicates(nums: list[int]) -> int:
        left=0
        right=0
        while right<len(nums):
            if nums[left]==nums[right]:
                right+=1
            else:
                left+=1
                nums[left]=nums[right]

        print(nums[:left+1])
        
        return left+1
    
def removeDuplicates1(nums:list[int])->int:
    left=0
    right=0
    while right < len(nums):
        if nums[right] == nums[left]:
            right+=1
        else:
            left+=1
            nums[left] = nums[right]
            
    print(nums[:left+1])
    print(nums)
    return left+1
    
print(removeDuplicates1([4,4,3,3,2,1]))
