from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        else:
            # anagram_checker1 = {}
            # anagram_checker2 = {}
            # for i in range(len(s)):
            #     if s[i] not in anagram_checker1:
            #         anagram_checker1[s[i]] = 1
            #     else:
            #         anagram_checker1[s[i]]+= 1

            #     if t[i] not in anagram_checker2:
            #         anagram_checker2[t[i]] = 1
            #     else:    
            #         anagram_checker2[t[i]]+= 1 
            # if anagram_checker1 == anagram_checker2:
            #     return True
            # else: 
            #     return False
            anagram_checker1 = Counter(s)
            anagram_checker2 = Counter(t)
            if anagram_checker1 == anagram_checker2:
                return True
            else:
                return False