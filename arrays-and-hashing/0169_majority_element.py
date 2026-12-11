# Time/space: O(n) average | Space: O(n)
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        storage = {}
        for i in range(len(nums)):
            if nums[i] in storage:
                storage[nums[i]] = storage[nums[i]]+1
            else:
                storage[nums[i]] = 1
        return max(storage, key=storage.get)
