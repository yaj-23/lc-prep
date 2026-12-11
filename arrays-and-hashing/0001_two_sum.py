# Time/space: O(n) average | Space: O(n)
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        x = {}
        for i in range(len(nums)):
            y = target - nums[i]
            if y in x:
                return [i, x.get(y)]
            else:
                x[nums[i]] = i
