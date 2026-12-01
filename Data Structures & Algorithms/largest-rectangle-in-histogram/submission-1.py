class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        #sets up variable to track largest area found
        maxArea = 0
        stack = []

        #iterates through every  bar h at index i. if the current bar is shorter than the bar on top of the stack, it pops the taller bar, calculates the max possible area using the index i as its right boundary, and updates the start so the new bar can stretch all the way back. 
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start, h))

        #process any bars left in the stack that never hit a shorter bar, assuming they stretch all the way to the end of the histrogram (len(heights))
        for i, h in stack:
                maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea
