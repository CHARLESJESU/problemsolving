class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxresult = 0
        stack = []

        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                height = heights[stack.pop()]

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i

                maxresult = max(maxresult, height * width)

            stack.append(i)

        while stack:
            height = heights[stack.pop()]

            if stack:
                width = len(heights) - stack[-1] - 1
            else:
                width = len(heights)

            maxresult = max(maxresult, height * width)

        return maxresult