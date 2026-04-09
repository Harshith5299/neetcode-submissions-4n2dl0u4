class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        twosum_checker = {}
        for j in range(len(nums)):
            twosum_checker[nums[j]] = j # Key : list element, Value : list index 

        for i in range(len(nums)):
            two_sum = target-nums[i]
            if two_sum in twosum_checker and twosum_checker[two_sum] != i:
                return [i,twosum_checker[two_sum]]