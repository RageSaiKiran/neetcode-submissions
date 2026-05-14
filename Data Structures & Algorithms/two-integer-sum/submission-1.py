class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1={}
        for j in range(len(nums)):
            value = target - nums[j]
            if value in dict1:
                return [dict1[value],j]
            dict1[nums[j]] = j
            
            
            
        