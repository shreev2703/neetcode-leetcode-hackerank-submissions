class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #creates a array res of len(temperatures) all defaulted to 0, if a day never encounters future temperature it stays as zero
        res = [0] * len(temperatures)
        stack = []

        #loops through the list while keeping track of temp and index
        for index, temp in enumerate(temperatures):
        #makes sure stack isnt empty and checks for the top element if todays temp is hotter than the temp sitting at the top. it moves forward day by day and checks all values backward days that are still unsolved. 
            while stack and temp > stack[-1][0]:
                stackTemp, stackIndex = stack.pop()
                res[stackIndex] = index - stackIndex
            stack.append((temp, index))
        return res