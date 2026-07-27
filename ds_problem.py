from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    
    nums_map = {}
    for i,num in enumerate(nums):
        x = target-num
        if x in nums_map:
            return(nums_map[x],i)
        nums_map[num]=i 
        print(nums_map[num],i)
       
              
nums = [2,7,11,15]
target = 13


def productExceptSelf(nums:List[int])-> List[int]:
    length = len(nums)
    res = [1]*length
    prefix = [1]*length
    suffix = [1]*length
    
    for i in range(1,length):
     prefix[i] = nums[i-1]*prefix[i-1]
    for j in range(length-2, -1, -1):
      suffix[j] = nums[j+1]*suffix[j+1]
  
    for i in range(length):
        res[i] = prefix[i]*suffix[i]
        # for j in range(length):
        #     if(i != j) :
        #         res[i] *= nums[j]
            
    
    
    return res
    

nums_2 = [1,2,3,4]
print(productExceptSelf(nums_2))    
