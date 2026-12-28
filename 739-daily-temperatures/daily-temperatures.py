class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        stack = []
        res = [0]*n
        for i in range (n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()

                res[prev] = i - prev

            stack.append(i)

        return res

        