from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        unsorted_list = [count.items()]
        sorted_by_value = sorted(count.items(), key=lambda item: item[1], reverse = True)
        result =[]
        for i in range(k):
            result.append(sorted_by_value[i][0])
        return result