from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        sorted_strs = defaultdict(list) # key -> list(values)
        for word in strs:
            sorted_str = "".join(sorted(word))
            sorted_strs[sorted_str].append(word)
        
    
        
        return list(sorted_strs.values())