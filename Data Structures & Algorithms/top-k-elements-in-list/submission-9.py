class Solution:
    def topKFrequent(self, nums, k: int):
        res = {}
        for i in range(len(nums)):
            if nums[i] not in res:
                res[nums[i]] = 0
            res[nums[i]] += 1
        
        result = sorted(res.items(),key = lambda x: x[1], reverse = True)
        return [num for num, _ in result][:k]