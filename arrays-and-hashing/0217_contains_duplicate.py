# Time: O(n) average | Space: O(n)
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        x = {}
        for i in range(len(nums)):
            if nums[i] in x:
                return True
            x[nums[i]] = i
        return False
