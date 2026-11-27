class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        right=len(numbers)-1
        while left<right:
            sum = numbers[left]+numbers[right]
            if sum > target:
                right-=1
            elif sum < target:
                left+=1
            else:
                break
        return [left+1,right+1]
    
    def twoSum1(self,numbers:list[int],target:int)->list[int]:
        left = 0
        right = len(numbers)-1
        while left<right:
            sum = numbers[left]+numbers[right]
            if sum == target:
                return [left+1,right+1]
            elif sum<target:
                left+=1
            else:
                right-=1
sol=Solution()
print(sol.twoSum1([2,7,11,15],9))