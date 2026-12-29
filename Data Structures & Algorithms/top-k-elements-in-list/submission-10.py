class Solution:
    def topKFrequent(self, nums: int, k: int):
        count = {}
        
        for num in nums:
            count[num] = count.get(num, 0) + 1
        # return count
        
        sorted_count = dict(sorted(count.items(), key = lambda x: x[1] ,reverse = True))
        result = list(sorted_count)
        return result[:k]