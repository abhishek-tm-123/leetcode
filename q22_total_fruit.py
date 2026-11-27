import collections
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        curr_fruits = 0
        max_fruits = 0
       
        count_hashmap = {}
        for right in range(len(fruits)):
            fruit = fruits[right] # each fruit
            # if fruit not in count_hashmap:
            #     count_hashmap[fruit] = 1
            # else:
            #     count_hashmap[fruit] = count_hashmap[fruit]+1
            count_hashmap[fruit]=count_hashmap.get(fruit,0)+1
            curr_fruits+=1
            
            while len(count_hashmap)>2:
                fruit = fruits[left]
                count_hashmap[fruit]-=1
                curr_fruits-=1
                left+=1
                
                if count_hashmap[fruit] == 0:
                    count_hashmap.pop(fruit)
                
            
            max_fruits = max(max_fruits,curr_fruits)
        return max_fruits
            
    def totalFruits2(self,fruits:list[int]) -> int:
        left = 0
        curr_fruits = 0
        max_fruits = 0
        count_hashmap = collections.defaultdict(int)
        for right in range(len(fruits)):
            count_hashmap[fruits[right]] += 1
            curr_fruits+=1
            
            while len(count_hashmap)>2:
                fruit = fruits[left]
                count_hashmap[fruit] -= 1
                curr_fruits-=1
                left+=1
                if count_hashmap[fruit] == 0:
                    count_hashmap.pop(fruit)
            
            max_fruits = max(max_fruits,curr_fruits)
        
        return max_fruits

    def totalfruits3(self,fruits:list[int])->int:
        left=0
        curr_frurits = 0
        max_fruits = 0
        count_hashmap = {}
        
        for right in range(len(fruits)):
            count_hashmap[fruits[right]] = count_hashmap.get(fruits[right],0)+1
            curr_frurits+=1
            
            while len(count_hashmap)>2:
                fruit = fruits[left]
                count_hashmap[fruit] -= 1
                curr_frurits -=1 
                left+=1
                if count_hashmap[fruit] == 0:
                    count_hashmap.pop(fruit)
            max_fruits = max(max_fruits,curr_frurits)
            
        return max_fruits
sol = Solution()
print(sol.totalfruits3([1,2,2,1,3,3,3,3,4]))