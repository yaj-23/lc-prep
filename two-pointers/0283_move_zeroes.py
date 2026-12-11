# Time: O(n) | Space: O(1)
# Post-break reattempt: 15 minutes.
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero = 0
        write =0
        for i in range(len(nums)):
            if (nums[i] != 0):
                nums[write] = nums[i]
                write+=1
            else:
                nums[i] = None
                zero+=1

        for i in range(write, len(nums)):
            nums[i] = 0
