class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        stack = []
        res = [-1]*n
        for i in range (2*n):
            idx = i%n
            while stack and nums[stack[-1]] < nums[idx]:
                res[stack.pop()] = nums[idx]

            if i < n:
                stack.append(idx)

        return res
        
        