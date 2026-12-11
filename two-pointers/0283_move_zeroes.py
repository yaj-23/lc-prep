# Time: O(n) | Space: O(1)
# Reconstructed from the user's submitted code and the agreed range() correction.
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0
        zero = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[write] = nums[i]
                write+=1
            else:
                zero+=1
        for b in range(write, len(nums)):
            nums[b] = 0
