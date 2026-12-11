# Time/space: O(n + u log u), u = distinct values | Space: O(u)
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        history = {}
        for i in range(len(nums)):
            c_num = nums[i]
            if c_num in history:
                history[c_num] = history.get(c_num, 0) + 1
            else:
                history[c_num] = 1
        frequent_list = sorted(history.items(), key=lambda item: item[1], reverse=True)
        return_list = []
        for i, (item, count) in enumerate(frequent_list[:k]):
            return_list.append(item)
        return return_list
