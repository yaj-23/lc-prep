# Time/space: O(n) average | Space: O(n)
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        x = {}
        for i in range(len(nums)):
            if nums[i] in x:
                if abs(x.get(nums[i]) - i) <= k:
                    return True
            x[nums[i]] = i
        return False
