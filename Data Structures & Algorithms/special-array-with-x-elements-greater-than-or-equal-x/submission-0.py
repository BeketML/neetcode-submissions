class Solution:
    def specialArray(self, nums: List[int]) -> int:
        # x can only be in range [0, len(nums)]
        for x in range(len(nums) + 1):
            count = 0
            # Count how many numbers are >= x
            for num in nums:
                if num >= x:
                    count += 1
            
            # If exactly x numbers are >= x, we found it
            if count == x:
                return x
        
        return -1