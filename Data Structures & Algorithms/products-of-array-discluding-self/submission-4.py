class Solution:
    def productExceptSelf(self, nums):
        right = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            right[i] = prefix
            prefix *= nums[i]

        
        left = [1] * len(nums)
        postfix = 1
        for i in range(len(nums) -1, -1, -1):
            left[i] = postfix
            postfix *= nums[i]
        
        
        res = []
        for i in range(len(nums)):
            res.append(right[i] * left[i])
        
        return res


        