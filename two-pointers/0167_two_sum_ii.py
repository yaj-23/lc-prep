# Time: O(n) | Space: O(1)
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        x=0
        z = len(numbers)-1
        while(x<z):
            summ = numbers[x] + numbers[z]
            if summ == target:
                return [x+1, z+1]
            elif summ > target:
                z-=1
            elif summ < target:
                x+=1
