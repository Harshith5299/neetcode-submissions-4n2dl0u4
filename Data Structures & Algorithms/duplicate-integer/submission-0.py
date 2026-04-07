class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_check = set()
        count = 0
        for i in nums:
            if i in duplicate_check:
                return True
            else:
                duplicate_check.add(i)
        return False