class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #I have 2 strings and I want to check if they are anagrams
        #My first solution is to sort first then compare
        s = list(s)
        t = list(t)
        s.sort()
        t.sort()
        if s == t:
            return True
        return False
        