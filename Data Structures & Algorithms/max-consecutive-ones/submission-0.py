class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        num_counter = 0
        maximum = 0
        for index, num in enumerate(nums):
            if num == 1:
                num_counter += 1
            else: 
                maximum = max(num_counter, maximum)
                num_counter = 0
            maximum = max(num_counter, maximum)
        return maximum
