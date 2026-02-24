class Solution(object):
    def twoSum(self, nums, target):
        index = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in index:
                return [index[need], i]
            index[num] = i
