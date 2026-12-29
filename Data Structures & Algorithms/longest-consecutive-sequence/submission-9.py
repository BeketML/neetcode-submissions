class Solution:
    def longestConsecutive(self, nums):
        if not nums:
            return 0
        
        sorted_nums = sorted(nums)
        best = curr = 1

        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i-1]:
                continue
            if sorted_nums[i] == (sorted_nums[i-1] + 1):
                curr += 1
                best = max(best, curr) 
            else:
                curr = 1
        return best