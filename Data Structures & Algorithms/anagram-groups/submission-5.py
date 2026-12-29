class Solution:
    def groupAnagrams(self, strs):
        result = {} # key -> list(values)
        for word in strs:
            sorted_str = "".join(sorted(word))
            
            if sorted_str not in result:
                result[sorted_str] = []
            result[sorted_str].append(word)

    
        
        return list(result.values())