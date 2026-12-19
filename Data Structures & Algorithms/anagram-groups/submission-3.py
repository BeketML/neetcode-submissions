class Solution:
    def groupAnagrams(self, strs):
        result = {} # sorted_str -> [word1, word2]

        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))

            if sorted_str not in result:
                result[sorted_str] = []
            result[sorted_str].append(strs[i])
            
            
        return list(result.values())