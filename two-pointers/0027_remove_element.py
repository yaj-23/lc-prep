# Time: O(n) | Space: O(1)
# Original passing implementation; trailing values are ignored by the judge.
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        unique = 0
        last = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[last] = nums[i]
                unique+=1
                last+=1
            else:
                nums[i] = None
        return unique
