# Time: O(n) | Space: O(1)
class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        length = 0
        front = 0
        end = len(height) -1
        while(front < end):
            length = end-front
            area = length * min(height[front], height[end])
            if area>max_area:
                max_area = area
            if (height[front]>height[end]):
                end-=1
            else:
                front+=1
        return(max_area)
