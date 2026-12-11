# Time: O(n) | Space: O(1)
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        write = 0
        dupe = None
        for i in range(len(nums)):
            if(nums[i]!=dupe):
                dupe = nums[i]
                nums[write] = nums[i]
                write+=1
        return write
