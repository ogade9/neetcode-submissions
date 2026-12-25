class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #I have 2 strings and I want to check if they are anagrams
        #My first solution is to sort first then compare
        def convert_to_dict(y):
            count = 1
            new_s = {}
            for char in y:
                if char not in new_s:
                    new_s[char] = 1
                else:
                    new_s[char] += 1
            return new_s

        new_s = convert_to_dict(s)
        new_t = convert_to_dict(t)
        if new_s.items() == new_t.items():
            return True
        return False





        