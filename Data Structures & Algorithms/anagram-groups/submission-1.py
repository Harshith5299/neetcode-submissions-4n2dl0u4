from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_comparer = {}
        for i in strs:
            count = Counter(i)
            fs_count = frozenset(count.items())

            if fs_count in anagram_comparer:
                anagram_comparer[fs_count].append(i)
            else:
                anagram_comparer[fs_count] = [i]
        result = []
        for j in anagram_comparer:
            result.append(anagram_comparer[j])
        return result
